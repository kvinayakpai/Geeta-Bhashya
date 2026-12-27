# keep a block's later-page crops only while the previous crop ran to the page bottom
import sys
from PIL import Image
prev = {}; Hs = {}
for l in open(sys.argv[1]):
    f = l.split()
    if not f: continue
    b, p, fn, top, bot = f[0], int(f[1]), f[2], int(f[3]), int(f[4])
    vol = fn.split('c-b')[0][-1]
    if b in prev and (prev[b] is None or prev[b] < prev[b + 'H'] - 60):
        prev[b] = None; print('DROP', l.strip(), file=sys.stderr); continue
    prev[b] = bot; prev[b + 'H'] = Image.open(f'pg{vol}/p{p:03d}.png').height
    print(l.strip())
