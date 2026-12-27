#!/bin/bash
# K=kind V=vol push2.sh "commit msg" "typed-through text" "next text" "table status cell"
set -e
cd /home/claude/work
K=${K:?}; V=${V:?}
OFF1='53'; OFF2='1-76:17,77-246:19,247-:17'; OFF3='1-376:17,377-600:19,601-:17'; OFF4='1-41:28,42-:26'; eval OFF=\$OFF$V
mkdir -p /mnt/project-files/geeta-bhashya/sb
cp sb/v${V}_${K}.tsv sb/REASSIGN.txt /mnt/project-files/geeta-bhashya/sb/
cd /home/claude/geeta-bhashya
cp /home/claude/work/sb/v${V}_${K}.tsv /home/claude/work/sb/v${V}_${K}_anchor.txt /home/claude/work/sb/REASSIGN.txt tools/subcomm/lists/
sort -t$'\t' -k1,1n /home/claude/work/sb/v${V}_${K}.tsv > data/vol${V}/${K}_dev.tsv
python3 tools/build_comm.py $V $K data/vol${V}/${K}_dev.tsv "$OFF" >/tmp/bc.log
python3 tools/build_site.py /home/claude/kvinayakpai/bhagavadgita >/tmp/bs.log
python3 - "$2" "$3" "$4" <<'PY'
import sys,re,datetime
p='PLAN.md'; s=open(p).read()
s=re.sub(r'Last updated: .*', 'Last updated: '+datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')+', after commit "'+open('/tmp/msg').read().strip()+'".', s,1)
s=re.sub(r'- Bhavadipika is typed through: .*', '- Bhavadipika is typed through: '+sys.argv[1], s,1)
s=re.sub(r'- Bhavadipika next block: .*', '- Bhavadipika next block: '+sys.argv[2], s,1)
s=re.sub(r'(\| Bhavadipika \(Srinivasa, श्री.टि.\) \| )[^|]*(\|)', lambda m: m.group(1)+sys.argv[3]+' '+m.group(2), s,1)
open(p,'w').write(s)
PY
git add -A
git -c user.name="kvinayakpai" -c user.email="kvinayakpai@users.noreply.github.com" commit -q -m "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
for i in 1 2 3 4; do git push -q origin main && break || sleep $((i*3)); done
git log --oneline -1
