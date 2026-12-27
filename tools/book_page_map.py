import sys,os,re,json
d=sys.argv[1]; n=len(os.listdir(d))
dev=str.maketrans('०१२३४५६७८९','0123456789')
m={}
for i in range(1,n+1):
    lines=[l for l in open(f'{d}/p{i:03d}.txt').read().splitlines() if l.strip()][:2]
    for l in lines:
        nums=re.findall(r'\b(\d{1,3})\b',l.translate(dev))
        if nums and re.search(r'ध्याय|भाष्य|गीता',l):
            m[i]=int(nums[0]);break
# report offset changes
prev=None
for i in sorted(m):
    off=i-m[i]
    if off!=prev: print(i,m[i],off); prev=off
json.dump(m,open(sys.argv[2],'w'))
