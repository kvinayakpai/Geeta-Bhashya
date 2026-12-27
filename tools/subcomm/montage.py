import sys
from PIL import Image, ImageDraw
lst, prefix = sys.argv[1], sys.argv[2]
items = [l.split() for l in open(lst) if l.strip()]
groups, cur, h = [], [], 0
for it in items:
    im = Image.open(it[2]); ih = im.height
    if cur and h + ih + 40 > 1900:
        groups.append(cur); cur, h = [], 0
    cur.append((it, im)); h += ih + 40
if cur: groups.append(cur)
for gi, g in enumerate(groups):
    W = max(im.width for _, im in g); H = sum(im.height + 40 for _, im in g)
    out = Image.new('L', (W, H), 255); d = ImageDraw.Draw(out); y = 0
    for it, im in g:
        d.rectangle([0, y, W, y + 36], fill=200); d.text((10, y + 10), f'BLOCK {it[0]}  PDF PAGE {it[1]}', fill=0)
        out.paste(im.convert('L'), (0, y + 40)); y += im.height + 40
    out.save(f'{prefix}{gi:03d}.png')
print(len(groups))
