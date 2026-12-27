# sb/add.py VOL KIND : stdin lines "block|pages|text" (text uses literal \n), "=REF:block" forces anchor
import sys
vol, kind = sys.argv[1], sys.argv[2]
anc = {}
for l in open(f'sb/v{vol}_{kind}_anchor.txt'):
    f = l.split()
    anc[f[0]] = f[-2]
out = open(f'sb/v{vol}_{kind}.tsv', 'a'); n = 0
for l in sys.stdin:
    l = l.rstrip('\n')
    if not l.strip(): continue
    b, pages, t = l.split('|', 2); b = b.strip(); a = anc.get(b, '?')
    if b.startswith('='): a, b = b[1:].split(':')
    out.write(f"{b}\t{a}\t{pages.strip()}\t{t.strip()}\n"); n += 1
print('added', n)
