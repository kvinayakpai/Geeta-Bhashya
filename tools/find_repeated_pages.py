import sys,difflib,os,re
d=sys.argv[1]; n=int(sys.argv[2])
txt={}
for i in range(1,n+1):
    f=f'{d}/p{i:03d}.txt'
    txt[i]=open(f).read() if os.path.exists(f) else ''
for i in range(1,n+1):
    for j in (i+1,i+2,i+3):
        if j>n: continue
        a,b=txt[i],txt[j]
        if len(a)<300 or len(b)<300: continue
        r=difflib.SequenceMatcher(None,a[:1500],b[:1500],autojunk=False).quick_ratio()
        if r>0.9:
            r2=difflib.SequenceMatcher(None,a[:1500],b[:1500],autojunk=False).ratio()
            if r2>0.8: print(i,j,round(r2,2))
