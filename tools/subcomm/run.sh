#!/bin/sh
# sb/run.sh VOL KIND KEY PREFIX : anchors, crops, filter, recrop, montages
set -e
V=$1; K=$2; KEY=$3; P=$4
python3 sb/anchor.py $V $K > sb/v${V}_${K}_anchor.txt
python3 mkcrops2.py $V $K $KEY > sb/v${V}_${K}_c.txt 2> sb/v${V}_${K}_c.err
python3 sb/filt.py sb/v${V}_${K}_c.txt > sb/v${V}_${K}_cf.txt 2> sb/v${V}_${K}_drop.txt
python3 sb/recrop.py sb/v${V}_${K}_cf.txt
mkdir -p mbb; rm -f mbb/${P}${V}-*
python3 montage.py sb/v${V}_${K}_cf.txt mbb/${P}${V}-
wc -l sb/v${V}_${K}_anchor.txt sb/v${V}_${K}_cf.txt sb/v${V}_${K}_drop.txt
