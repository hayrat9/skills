# -*- coding: utf-8 -*-
import sys
from check import split_chunks, proofread, score_of
lines=[l.strip() for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
for ln in lines:
    ch=split_chunks(ln); bad=[]
    for tab in ("red","blue"):
        r=proofread(ch,tab)
        for i,frs in enumerate(r["fragments"]):
            for f in frs:
                h=r["hints"][f["hint"]]
                bad.append(f'{ch[i][f["start"]:f["end"]]} → {h["name"]}')
    print(("OK   " if not bad else "БЯКА ")+ln)
    for b in bad: print("        -",b)
