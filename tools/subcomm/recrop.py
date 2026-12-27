# sb/recrop.py LIST : for each block's continuation pages, re-crop from just under the running title (y=88) to the old bottom
import sys, collections
from PIL import Image
seen = collections.Counter(); out = []
for l in open(sys.argv[1]):
    f = l.split()
    if not f: continue
    seen[f[0]] += 1
    if seen[f[0]] > 1 and int(f[3]) > 88:
        vol = f[2].split('c-b')[0][-1]
        im = Image.open(f'pg{vol}/p{int(f[1]):03d}.png'); bot = int(f[4])
        c = im.crop((0, 88, im.width, bot)); c = c.resize((int(c.width * 1.4), int(c.height * 1.4))); c.save(f[2])
        f[3] = '88'
    out.append(' '.join(f))
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
