#!/usr/bin/env python3
"""Split OCR'd pages of a Gita Bhashya volume into ordered blocks.

Usage: segment.py OCR_DIR PDF_PAGE_FROM PDF_PAGE_TO BODY_FROM > blocks.json
(BODY_FROM: first PDF page of the verse-by-verse part; shlokas are only looked for from there)

Each block is one of:
  shloka      a verse line group ending in ॥ n ॥
  speaker     धृतराष्ट्र उवाच– and the like
  bhashya     Madhva's text, from the label भाष्यम्– to the next heading
  <layer>     a commentary (pradipika, prakashika, prameyadipika, bhavabodha,
              bhavadipa, vakyarthapradipa, ratnakosha, bhavadipika, bhavaprakasha)
  mula        text with no label before the first heading of a section
              (the introduction's own verses and prose)
  chapter     a chapter title line
Every block records the PDF pages it came from. The text is the raw OCR and
still has to be checked against the page images.
"""
import json, os, re, sys

LAYERS = [
    # (key, Devanagari name, regex on a normalised heading line)
    ('pradipika', 'भावप्रदीपिका', r'^(श्री.*कृता.*)?भावप्रदीपिका$|प्रदीपिका$'),
    ('prakashika', 'भावप्रकाशिका', r'प्रका.िका$|भावप्रका.ि?का$'),
    ('prameyadipika', 'प्रमेयदीपिका', r'प्रमेयदीपिका$'),
    ('bhavabodha', 'भावबोधः', r'भावबोध[ःः]?$|भाववोध[ःः]?$|बोधाभिधा टिप्पणी$'),
    ('bhavadipa', 'भावदीपः', r'भावदीप[ःः]?$'),
    ('vakyarthapradipa', 'वाक्यार्थप्रदीपः', r'वाक्यार्थप्रदीप[ःः]?$|ार्थप्रदीप[ःः]?$'),
    ('ratnakosha', 'भावरत्नकोशः', r'भावर.?.?.?कोश?.?.?[ःः]?$|रत्नकोश[ःः]?$|र.्रकोश'),
    ('bhavadipika', 'भावदीपिका', r'भावदीपिका$'),
    ('bhavaprakasha', 'भावप्रकाशः', r'भावप्रका.[ाः]?[ःः]?$'),
]

RUNNING_HEAD = re.compile(r'(श्री|भ्री|अी|श्ी).{0,4}(म|म्).{0,3}(भ|ध|ग|र|क|ज्न).{0,3}ग?.{0,3}(वद|बद|मव).{0,6}(गी|री|ी|ग).{0,3}(ता|त).{0,3}भा.{0,3}(ष्य|प्य|िष्य)|उपो.{1,4}ातः|गीता.{0,2}क्ष?रा.?र्थः|अध्याये')
VERSE_END = re.compile(r'॥\s*[०-९0-9]{1,3}\s*॥\s*$')
SPEAKER = re.compile(r'^\s*(धृतराष्ट्र|धृतराष्र|सञ्जय|सञ्चय|अर्जुन|श्रीभगवान|भगवान)\S*उवाच|^\s*\S+\s+उवाच\s*[-–]?\s*$')
BHASHYA = re.compile(r'^\s*भा?[षप][्]?[यव]म्\S*\s*[-–—]?\s*')

def norm(line):
    return re.sub(r'[\s\u200c\u200d\u0951\u0952|।]', '', line)

def classify(s):
    t = re.sub(r'^श्री.*?(विरचित[ःाो]?|कृता|प्रणीता|निर्मित[ःा]?)', '', s)
    t = re.sub(r'^(गीताभाष्य(टीका)?)', '', t)
    if t.startswith('भावप्रदी') or t.startswith('भाव्रप्रदी'):
        return 'pradipika'
    if t.startswith('भावप्रका') or t.startswith('भावप्रकः'):
        return 'prakashika' if 'ि' in t[7:] else 'bhavaprakasha'
    if t.startswith('प्रमेय') or t.startswith('परमेय'):
        return 'prameyadipika'
    if t.startswith('भावबो') or t.startswith('भाववो') or 'बोधाभिधा' in t:
        return 'bhavabodha'
    if t.startswith('भावदीपि'):
        return 'bhavadipika'
    if t.startswith('भावदीप') or t.startswith('भाबदीप'):
        return 'bhavadipa'
    if t.startswith('वाक्यार्थ') or 'वाक्यार्थप्रदीप' in t:
        return 'vakyarthapradipa'
    if t.startswith('भावर') or 'कोश' in t[:12]:
        return 'ratnakosha'
    return None

KEYS = [
    ('prameyadipika', r'प्रमेयदी|परमेयदी|मेयदीपिका'),
    ('pradipika', r'भा.?व?प्रदीपिका|भावप्रदी'),
    ('bhavabodha', r'भाव[बव]ोध|बोधाभिधा'),
    ('vakyarthapradipa', r'वाक्यार्थ|ाक्यार्थप्रदीप'),
    ('ratnakosha', r'र.{0,3}कोश|रत्नको|रत्रको'),
    ('bhavadipika', r'भा[वब]दीपिका'),
    ('bhavadipa', r'भा[वब]दीप'),
    ('prakashika', r'प्रका.िका|प्रका.ि'),
    ('bhavaprakasha', r'भावप्रका'),
]

def search_heading(s):
    for key, rx in KEYS:
        if re.search(rx, s):
            return key
    return None

INLINE = re.compile(r'^\s*(\S{2,25})\s*\(([^)]{1,10})\)\s*[-–—]\s*')
ABBR = [('पां', 'vakyarthapradipa'), ('रा', 'bhavadipa'), ('सु', 'ratnakosha'), ('श्री', 'bhavadipika'),
        ('भ्री', 'bhavadipika'), ('कृ', 'bhavaprakasha'), ('ज', 'prameyadipika'), ('प', 'pradipika'),
        ('न', 'prakashika'), ('र', 'bhavabodha')]

def inline_label(line):
    m = INLINE.match(line)
    if not m:
        return None, None
    key = search_heading(norm(m.group(1)))
    if not key:
        ab = norm(m.group(2))
        for a, k in ABBR:
            if ab.startswith(a):
                key = k
                break
    return (key, line[m.end():]) if key else (None, None)

def heading_of(line):
    s = norm(line)
    if not s:
        return None
    if len(s) <= 18:
        return classify(s) or search_heading(s)
    if len(s) <= 70 and re.search(r'विरचित|प्रणीत|कृता|टिप्पणी|टीका', s) and not re.search(r'इति|॥', s):
        return search_heading(s)
    return None

def main():
    d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    body = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
    blocks = []
    cur = None
    def start(kind, page, text=''):
        nonlocal cur
        cur = {'kind': kind, 'pages': [page], 'lines': [text] if text else []}
        blocks.append(cur)
    for p in range(a, b + 1):
        f = os.path.join(d, 'p%03d.txt' % p)
        if not os.path.exists(f):
            continue
        lines = open(f, encoding='utf-8').read().split('\n')
        # drop the running head on the first non-empty line
        for i, ln in enumerate(lines):
            if ln.strip():
                if RUNNING_HEAD.search(ln) and len(ln.strip()) < 70:
                    lines[i] = ''
                break
        lines = [l for l in lines if l.strip()]
        i = -1
        skip = 0
        for ln in lines:
            i += 1
            if skip:
                skip -= 1
                cur['lines'].append(ln.rstrip())
                if not skip:
                    cur['closed'] = True
                continue
            # a shloka: 2 to 4 short lines, the last ending in ॥ n ॥
            if p >= body and len(ln.strip()) < 62 and re.search(r'[।|]\s*$', ln) and (cur is None or cur['kind'] != 'shloka'):
                for k in range(1, 4):
                    if i + k >= len(lines) or len(lines[i + k].strip()) >= 62:
                        break
                    if VERSE_END.search(lines[i + k]):
                        prev_long = i > 0 and len(lines[i - 1].strip()) >= 62 and not re.search(r'॥\s*$', lines[i - 1])
                        if not prev_long:
                            start('shloka', p, ln.rstrip())
                            skip = k
                        break
                if skip:
                    continue
            h = heading_of(ln)
            if h:
                start(h, p)
                continue
            k, rest = inline_label(ln)
            if k:
                start(k, p, rest.strip())
                continue
            if re.search(r'(प्रथमो|द्वितीयो|तृतीयो)ऽध्यायः\s*$', ln) and len(ln) < 50:
                start('chapter', p, ln.strip())
                continue
            if SPEAKER.match(ln) and len(ln.strip()) < 30:
                start('speaker', p, ln.strip())
                continue
            m = BHASHYA.match(ln)
            if m:
                start('bhashya', p, ln[m.end():].strip())
                continue
            if cur is None:
                start('mula', p)
            elif cur.get('closed'):
                start('unlabeled', p)
            if p not in cur['pages']:
                cur['pages'].append(p)
            cur['lines'].append(ln.rstrip())
            if VERSE_END.search(ln) and cur['kind'] in ('speaker', 'mula', 'shloka', 'chapter'):
                pass
    # split verse lines out of speaker/mula blocks that end with ॥ n ॥ lines
    out = []
    dig = str.maketrans('०१२३४५६७८९', '0123456789')
    for blk in blocks:
        blk.pop('closed', None)
        if blk['kind'] == 'shloka':
            m = VERSE_END.search(blk['lines'][-1]) if blk['lines'] else None
            if m:
                n = re.sub(r'\D', '', m.group(0).translate(dig))
                blk['num'] = int(n) if n else None
        out.append(blk)
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
