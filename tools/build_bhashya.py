#!/usr/bin/env python3
"""Build data/volN/bhashya.json and bhashya_kn.md from the verified TSV.

TSV columns: ref, pdf pages (comma list), Devanagari text with \\n for line breaks.
Usage: build_bhashya.py VOL TSV BOOK_PAGE_OFFSET [MEANINGS_JSON]
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from dev2kn import dev2kn

vol, tsv, off = sys.argv[1], sys.argv[2], int(sys.argv[3])
meanings = json.load(open(sys.argv[4], encoding='utf-8')) if len(sys.argv) > 4 and os.path.exists(sys.argv[4]) else {}
out, md = [], []
counts = {}
for line in open(tsv, encoding='utf-8'):
    line = line.rstrip('\n')
    if not line.strip():
        continue
    ref, pages, dev = line.split('\t')
    dev = dev.replace('\\n', '\n')
    counts[ref] = counts.get(ref, 0) + 1
    pid = f'{ref}.{counts[ref]}' if not ref.startswith('intro') else ref
    pdf = [int(p) for p in pages.split(',')]
    item = {
        'id': pid, 'ref': ref, 'volume': int(vol),
        'pdf_pages': pdf, 'book_pages': [p - off for p in pdf],
        'dev': dev, 'kn': dev2kn(dev),
        'kn_meaning': meanings.get(pid),
    }
    out.append(item)
os.makedirs(f'data/vol{vol}', exist_ok=True)
json.dump(out, open(f'data/vol{vol}/bhashya.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
md.append(f'# ಗೀತಾಭಾಷ್ಯ · ಸಂಪುಟ {dev2kn(str(vol).translate(str.maketrans("0123456789", "०१२३४५६७८९")))}\n')
md.append('ಶ್ರೀಮದಾನಂದತೀರ್ಥಭಗವತ್ಪಾದಾಚಾರ್ಯರ ಗೀತಾಭಾಷ್ಯ, ಕನ್ನಡ ಲಿಪಿಯಲ್ಲಿ. ಅರ್ಥ: ಯಂತ್ರ ಅನುವಾದ.\n')
last = None
for it in out:
    if it['ref'] != last:
        head = 'ಉಪೋದ್ಘಾತ' if it['ref'].startswith('intro') else 'ಶ್ಲೋಕ ' + dev2kn(it['ref'].translate(str.maketrans('0123456789', '०१२३४५६७८९')))
        if not (it['ref'].startswith('intro') and last and last.startswith('intro')):
            md.append(f'\n## {head}\n')
        last = it['ref']
    pg = ', '.join(dev2kn(str(p).translate(str.maketrans('0123456789', '०१२३४५६७८९'))) for p in it['book_pages'])
    md.append(f'**ಭಾಷ್ಯ** (ಪುಟ {pg})\n')
    md.append(it['kn'].replace('\n', '  \n') + '\n')
    if it['kn_meaning']:
        md.append(f'*ಅರ್ಥ (ಯಂತ್ರ ಅನುವಾದ):* {it["kn_meaning"]}\n')
open(f'data/vol{vol}/bhashya_kn.md', 'w', encoding='utf-8').write('\n'.join(md))
print(len(out), 'passages;', sum(1 for i in out if i['kn_meaning']), 'with meaning')
