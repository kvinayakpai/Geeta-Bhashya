#!/usr/bin/env python3
"""Build data/volN/<name>.json for one commentary from its verified TSV.

TSV columns: block number in the page segmentation, anchor, PDF pages, Devanagari
text with \\n for line breaks. The anchor names the bhashya passage the
commentary piece explains: REF.N is the (N+1)th bhashya passage of REF in
the order of the book (intro refs have one passage each), and REF.v means the
verse itself where the verse has no bhashya of its own.
Usage: build_comm.py VOL NAME TSV BOOK_PAGE_OFFSET [MEANINGS_JSON]
Meanings are keyed by the block number.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from dev2kn import dev2kn

vol, name, tsv, offspec = sys.argv[1:5]
meanings = json.load(open(sys.argv[5], encoding='utf-8')) if len(sys.argv) > 5 and os.path.exists(sys.argv[5]) else {}


def book_page(p):
    if ':' not in offspec:
        return p - int(offspec)
    for part in offspec.split(','):
        rng, o = part.split(':')
        lo, _, hi = rng.partition('-')
        if int(lo) <= p and (not hi or p <= int(hi)):
            return p - int(o)
    raise SystemExit(f'no offset for PDF page {p}')


out = []
for line in open(tsv, encoding='utf-8'):
    line = line.rstrip('\n')
    if not line.strip():
        continue
    block, anchor, pages, dev = line.split('\t')
    dev = dev.replace('\\n', '\n')
    ref, n = anchor.rsplit('.', 1)
    if n == 'v':
        target = {'verse': ref}
    elif ref.startswith('intro'):
        target = {'passage': ref}
    else:
        target = {'passage': f'{ref}.{int(n) + 1}'}
    pdf = [int(p) for p in pages.split(',')]
    out.append({'block': int(block), 'anchor': anchor, **target, 'volume': int(vol),
                'pdf_pages': pdf, 'book_pages': [book_page(p) for p in pdf],
                'dev': dev, 'kn': dev2kn(dev), 'kn_meaning': meanings.get(block)})
json.dump(out, open(f'data/vol{vol}/{name}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), name, 'pieces;', sum(1 for i in out if i['kn_meaning']), 'with meaning')
