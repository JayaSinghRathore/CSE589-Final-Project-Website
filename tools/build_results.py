"""Build website/assets/data/results-data.js from ns3/results/submission/profile-f-1us.

Computes median and quartile CCT, mechanism-counter medians, and seed-paired gains
(median, wins, 95% percentile bootstrap interval, 10,000 resamples) for the Results page.
Usage: python3 tools/build_results.py <profile-f-1us dir> <output .js> [csv output dir]
"""
import csv,json,collections,sys
import numpy as np
src=sys.argv[1]; out=sys.argv[2]; csvdir=sys.argv[3] if len(sys.argv)>3 else None
rows=list(csv.DictReader(open(src+'/runs.csv')))
mech={ (r['chunk'],r['scenario'],r['treatment'],r['seed']):r for r in csv.DictReader(open(src+'/mechanism-metrics.csv'))}
CH=['524288','1048576','2097152','4194304']; SC=['clean','hotspot','skew','both']
D=collections.defaultdict(dict); G=collections.defaultdict(list)
for r in rows:
  D[(r['chunk'],r['scenario'],r['treatment'])][int(r['seed'])]=int(r['cct_ns'])/1e6
  G[(r['chunk'],r['scenario'],r['treatment'])].append(r)
T=sorted(set(r['treatment'] for r in rows))
cct={};ctr={}
keys=['queue_marks','symphony_marks','both_marks','notify','exclusions','forwarded_reroutes','reply_timeouts','voq_packets','voq_max_ns','hot_queue_peak_bytes','hot_to_alternate','mean_steps']
for ch in CH:
  cct[ch]={};ctr[ch]={}
  for sc in SC:
    cct[ch][sc]={};ctr[ch][sc]={}
    for t in T:
      v=np.array(list(D[(ch,sc,t)].values()))
      cct[ch][sc][t]=[round(float(np.median(v)),2),round(float(np.percentile(v,25)),2),round(float(np.percentile(v,75)),2)]
      ctr[ch][sc][t]={k:round(float(np.median([float(x[k] or 0) for x in G[(ch,sc,t)]])),2) for k in keys}
rng=np.random.default_rng(589)
comps=[('conweave-symphony','dcqcn'),('conweave-symphony','symphony'),('conweave-symphony-separated','dcqcn'),('conweave-symphony','conweave'),('conweave-symphony-separated','conweave'),('conweave-symphony-separated','conweave-symphony'),('conweave-symphony-egress-alpha','conweave'),('conweave-symphony-egress-alpha-separated','conweave'),('conweave-symphony-egress-alpha-separated','conweave-symphony-egress-alpha'),('conweave-symphony-egress-alpha','conweave-symphony-egress'),('conweave-symphony-egress-alpha','conweave-symphony'),('symphony-egress-alpha','symphony'),('symphony','dcqcn')]
pair={}
for a,b in comps:
  for ch in CH:
    for sc in SC:
      x,y=D[(ch,sc,a)],D[(ch,sc,b)]; s=sorted(x)
      g=np.array([100*(1-x[k]/y[k]) for k in s])
      bs=np.median(rng.choice(g,(10000,len(g)),replace=True),axis=1)
      pair[f'{a}|{b}|{ch}|{sc}']=[round(float(np.median(g)),2),int((g>0).sum()),len(g),round(float(np.percentile(bs,2.5)),2),round(float(np.percentile(bs,97.5)),2)]
res={'source':'OwenSchillaci/Conweave-Symphony (submission-cleanup) results/submission/profile-f-1us: 1,600 runs, 10 treatments, seeds 1-10, DCQCN alpha interval 1 us','cct':cct,'counters':ctr,'paired':pair}
open(out,'w').write('// Generated from the canonical 1 us Profile F matrix. Do not edit by hand.\nwindow.PROJECT_RESULTS = '+json.dumps(res,separators=(',',':'))+';\n')
# summary prints
def tot(a,b): return sum(pair[f'{a}|{b}|{ch}|{sc}'][1] for ch in CH for sc in SC)
for a,b in comps: 
  meds=[pair[f'{a}|{b}|{ch}|{sc}'][0] for ch in CH for sc in SC]
  print(f'{a} vs {b}: wins {tot(a,b)}/160 median range {min(meds)}..{max(meds)}')

# Human-readable CSV tables
if csvdir:
  import os
  os.makedirs(csvdir,exist_ok=True)
  CHL={'524288':'512KiB','1048576':'1MiB','2097152':'2MiB','4194304':'4MiB'}
  with open(os.path.join(csvdir,'median-cct.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['chunk','scenario','treatment','median_cct_ms','q1_cct_ms','q3_cct_ms','seeds'])
    for ch in CH:
      for sc in SC:
        for t in T: w.writerow([CHL[ch],sc,t]+cct[ch][sc][t]+[10])
  with open(os.path.join(csvdir,'paired-comparisons.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['variant','reference','chunk','scenario','median_gain_pct','wins','pairs','ci95_low_pct','ci95_high_pct'])
    for k,v in pair.items():
      a,b,ch,sc=k.split('|'); w.writerow([a,b,CHL[ch],sc]+v)
  with open(os.path.join(csvdir,'mechanism-counters.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['chunk','scenario','treatment']+keys)
    for ch in CH:
      for sc in SC:
        for t in T: w.writerow([CHL[ch],sc,t]+[ctr[ch][sc][t][k] for k in keys])
