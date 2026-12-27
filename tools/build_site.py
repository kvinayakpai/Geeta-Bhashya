#!/usr/bin/env python3
"""Build site/data.json for the web page.

Usage: build_site.py PATH_TO_BHAGAVADGITA_REPO
Takes each verse's Kannada text (shloka and meaning, Bannanje Govindacharya)
from bannanje_kn.js in the Bhagavadgita repo, and the bhashya passages done so
far from data/volN/bhashya.json. Only chapters that have bhashya work are
included for now.
"""
import json, os, re, subprocess, sys

repo = sys.argv[1]
js = subprocess.run(['node', '-e', '''
global.window={};require(process.argv[1]);
process.stdout.write(JSON.stringify(window.BANNANJE_VERSE_MEANINGS));
''', os.path.join(repo, 'bannanje_kn.js')], capture_output=True, text=True, check=True).stdout
base = json.loads(js)

passages = []
for v in (1, 2, 3, 4):
    p = f'data/vol{v}/bhashya.json'
    if os.path.exists(p):
        passages += json.load(open(p, encoding='utf-8'))

def key(ref):
    a, b = ref.split('.')
    return (int(a), int(re.split(r'[-,]', b)[0]))


def first(ref):
    a, b = ref.split('.')
    return f'{a}.{re.split(r"[-,]", b)[0]}'

last_ch = max(key(p['ref'])[0] for p in passages if not p['ref'].startswith('intro'))
chapters_done = list(range(1, last_ch + 1))
# Gaps in the scanned book, shown on the page where they fall.
gaps = {
    '2.72': 'ಪುಸ್ತಕದ ಪ್ರತಿಯಲ್ಲಿ ೨೨೮, ೨೨೯ನೇ ಪುಟಗಳು ಇಲ್ಲ. ಈ ಶ್ಲೋಕದ ಭಾಷ್ಯದ ಆರಂಭ ಅಲ್ಲಿತ್ತು.',
    '8.10': 'ಪುಸ್ತಕದ ಪ್ರತಿಯಲ್ಲಿ ೫೮೨, ೫೮೩ನೇ ಪುಟಗಳು ಇಲ್ಲ.',
    '9.2': 'ಪುಸ್ತಕದ ಪ್ರತಿಯಲ್ಲಿ ೧೪, ೧೫ನೇ ಪುಟಗಳು ಇಲ್ಲ. ಅಲ್ಲಿ ಈ ಶ್ಲೋಕದ ವ್ಯಾಖ್ಯಾನಗಳ ಭಾಗವಿತ್ತು; ಭಾಷ್ಯ ಪೂರ್ಣವಾಗಿದೆ.',
}
# Commentaries, each piece tied to a bhashya passage or to a verse.
COMMS = [('bhavapradipika', 'ಭಾವಪ್ರದೀಪಿಕಾ · ಶ್ರೀಪದ್ಮನಾಭತೀರ್ಥರು'), ('bhavaprakashika', 'ಭಾವಪ್ರಕಾಶಿಕಾ · ಶ್ರೀನರಹರಿತೀರ್ಥರು'), ('prameyadipika', 'ಪ್ರಮೇಯದೀಪಿಕಾ · ಶ್ರೀಜಯತೀರ್ಥರು'),
         ('bhavabodha', 'ಭಾವಬೋಧ · ಶ್ರೀರಘೂತ್ತಮತೀರ್ಥರು (ಪ್ರಮೇಯದೀಪಿಕೆಯ ಟಿಪ್ಪಣಿ)'),
         ('bhavadipa', 'ಭಾವದೀಪ · ಶ್ರೀರಾಘವೇಂದ್ರತೀರ್ಥರು (ಪ್ರಮೇಯದೀಪಿಕೆಯ ಟಿಪ್ಪಣಿ)'),
         ('vakyarthapradipa', 'ವಾಕ್ಯಾರ್ಥಪ್ರದೀಪ · ಶ್ರೀಪಾಂಡುರಂಗಿ ಕೇಶವಾಚಾರ್ಯರು (ಪ್ರಮೇಯದೀಪಿಕೆಯ ಟಿಪ್ಪಣಿ)'),
         ('ratnakosha', 'ಭಾವರತ್ನಕೋಶ · ಶ್ರೀಸುಮತೀಂದ್ರತೀರ್ಥರು (ಪ್ರಮೇಯದೀಪಿಕೆಯ ಟಿಪ್ಪಣಿ)'),
         ('bhavadipika', 'ಭಾವದೀಪಿಕಾ · ಶ್ರೀನಿವಾಸರು (ಪ್ರಮೇಯದೀಪಿಕೆಯ ಟಿಪ್ಪಣಿ)')]
comm_by_passage, comm_by_verse = {}, {}
for name, label in COMMS:
    for v in (1, 2, 3, 4):
        p = f'data/vol{v}/{name}.json'
        if not os.path.exists(p):
            continue
        for c in json.load(open(p, encoding='utf-8')):
            item = {'name': name, 'label': label, 'kn': c['kn'], 'dev': c['dev'],
                    'meaning': c.get('kn_meaning'), 'pages': c['book_pages'], 'vol': c['volume']}
            if 'verse' in c:
                comm_by_verse.setdefault(c['verse'], []).append(item)
            else:
                comm_by_passage.setdefault(c['passage'], []).append(item)
by_ref = {}
intro = []
for p in passages:
    item = {'id': p['id'], 'kn': p['kn'], 'dev': p['dev'], 'meaning': p.get('kn_meaning'),
            'pages': p['book_pages'], 'vol': p['volume'],
            'covers': p['ref'] if p['ref'] != first(p['ref']) else None,
            'comm': comm_by_passage.get(p['id'], [])}
    if p['ref'].startswith('intro'):
        intro.append(item)
    else:
        by_ref.setdefault(first(p['ref']), []).append(item)

chapters = []
for ch in chapters_done:
    verses = []
    pre = by_ref.get(f'{ch}.0', [])
    n = max(key(r)[1] for r in base if key(r)[0] == ch)
    for vno in range(1, n + 1):
        ref = f'{ch}.{vno}'
        verses.append({'ref': ref, 'base': base.get(ref, ''), 'bhashya': by_ref.get(ref, []),
                       'gap': gaps.get(ref), 'comm': comm_by_verse.get(ref, [])})
    chapters.append({'ch': ch, 'pre': pre, 'verses': verses})

out = {'intro': intro, 'chapters': chapters, 'chapters_done': chapters_done}
os.makedirs('site', exist_ok=True)
json.dump(out, open('site/data.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('commentary pieces', sum(len(v) for v in comm_by_passage.values()) + sum(len(v) for v in comm_by_verse.values()))
print('chapters', chapters_done, 'verses', sum(len(c['verses']) for c in chapters),
      'passages', len(passages))
