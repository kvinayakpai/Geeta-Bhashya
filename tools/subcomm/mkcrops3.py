import json, subprocess, sys, re
vol, KIND, key = sys.argv[1], sys.argv[2], sys.argv[3]
start_from = int(sys.argv[4]) if len(sys.argv) > 4 else 0
b = json.load(open(f'blocks{vol}.json'))
for i, x in enumerate(b):
    if x['kind'] != KIND or i < start_from: continue
    first = (x['lines'][0] if x['lines'] else '')
    s = re.sub(r'[^\u0900-\u097F]', '', first)[:7] or 'TOP'
    for j, p in enumerate(x['pages']):
        fn = f'crops/{KIND[:2]}{vol}c-b{i:04d}-p{p:03d}.png'
        r = subprocess.run(['python3', 'crop3.py', f'pg{vol}/p{p:03d}.png', fn, s if j == 0 else 'TOP', key], capture_output=True, text=True)
        o = r.stdout.strip()
        if o == 'EMPTY': continue
        print(i, p, fn, o, flush=True)
