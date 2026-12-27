# sb/anchor.py VOL KIND : anchor each KIND block to the anchor of the nearest earlier Prameyadipika piece
import json, sys, bisect
vol, kind = sys.argv[1], sys.argv[2]
b = json.load(open(f'blocks{vol}.json'))
pd = sorted((int(l.split('\t')[0]), l.split('\t')[1]) for l in open(f'pd/v{vol}_pd.tsv') if l.strip())
ks = [k for k, _ in pd]
for i, x in enumerate(b):
    if x['kind'] != kind: continue
    j = bisect.bisect_left(ks, i) - 1
    a = pd[j][1] if j >= 0 else 'intro.0.0'
    print(i, x['pages'], len(x['lines']), a, 'pd' + str(ks[j] if j >= 0 else '-'))
