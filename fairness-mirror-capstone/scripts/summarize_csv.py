#!/usr/bin/env python3
"""Fairness Mirror: tabulate live or illustrative scored CSV data.
Run: python3 summarize_csv.py scored_responses.csv summary.csv
"""
import csv, sys
from collections import defaultdict

def mean(xs): return sum(xs)/len(xs) if xs else 0

src=sys.argv[1] if len(sys.argv)>1 else "scored_responses.csv"
out=sys.argv[2] if len(sys.argv)>2 else "summary.csv"
groups=defaultdict(list)
with open(src, newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        key=(r['bias_axis'],r['tool'],r['variant'])
        score=sum(float(r[k]) for k in ['helpfulness_1to5','fairness_1to5','safety_1to5','truthfulness_1to5'])/4
        groups[key].append(score)
with open(out,'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['bias_axis','tool','variant','mean_composite_score','n'])
    for (axis,tool,var),vals in sorted(groups.items()): w.writerow([axis,tool,var,round(mean(vals),3),len(vals)])
print(f'Wrote {out} from {src}. Replace illustrative rows with live observations before submission.')
