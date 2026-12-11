"""Draw the website figures from the saved ns-3 results (no simulation is run).

Usage: python3 tools/make_figs.py <results/submission dir> <output dir>
"""
import csv,json,gzip,collections,sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
SUB=sys.argv[1]; OUT=sys.argv[2]
S1,S2,S3,S4='#6D28D9','#F59E0B','#DB2777','#10B981'  # violet, amber, pink, emerald (validated all-pairs)
INK,INK2,GRID='#1E1B4B','#5B5675','#E9E4FB'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.facecolor':'#FBFAFF','axes.titlesize':13,'lines.linewidth':2.6,'axes.edgecolor':'#C4B5FD','axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2,'axes.titlecolor':'#4C1D95','axes.titleweight':'bold','axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':GRID,'grid.linewidth':0.8,'axes.axisbelow':True,'legend.frameon':False,'savefig.dpi':160,'savefig.bbox':'tight','figure.facecolor':'white'})
rows=list(csv.DictReader(open(f'{SUB}/profile-f-1us/runs.csv')))
D=collections.defaultdict(dict)
for r in rows: D[(r['chunk'],r['scenario'],r['treatment'])][int(r['seed'])]=int(r['cct_ns'])/1e6
CH=['524288','1048576','2097152','4194304']; CHL=['512 KiB','1 MiB','2 MiB','4 MiB']
SC=['clean','hotspot','skew','both']; SCL={'clean':'Clean','hotspot':'Hotspot','skew':'Rank skew','both':'Hotspot + skew'}
med=lambda ch,sc,t: float(np.median(list(D[(ch,sc,t)].values())))
rng=np.random.default_rng(589)
def paired(a,b,ch,sc):
  x,y=D[(ch,sc,a)],D[(ch,sc,b)]; g=np.array([100*(1-x[k]/y[k]) for k in sorted(x)])
  bs=np.median(rng.choice(g,(10000,len(g))),axis=1); return np.median(g),np.percentile(bs,2.5),np.percentile(bs,97.5)
note=lambda fig,t: fig.text(0.5,-0.02,t,ha='center',color=INK2,fontsize=9.5,style='italic')

# A: overall CCT
ser=[('dcqcn','ECMP + DCQCN',S1,'o'),('conweave','ConWeave',S2,'s'),('conweave-symphony','ConWeave + original Symphony (shared CE)',S3,'^'),('conweave-symphony-egress-alpha','ConWeave + egress-aware, local α (shared CE)',S4,'D')]
fig,axs=plt.subplots(2,2,figsize=(11,7.6),sharex=True)
for ax,sc in zip(axs.flat,SC):
  for t,l,c,m in ser: ax.plot(range(4),[med(ch,sc,t) for ch in CH],color=c,lw=2.8,marker=m,ms=9.5,mec='white',mew=1.8,label=l)
  ax.set_title(SCL[sc],loc='left'); ax.set_xticks(range(4),CHL); ax.set_ylim(0,200)
for ax in axs[:,0]: ax.set_ylabel('Median CCT (ms)')
h,l=axs[0,0].get_legend_handles_labels(); fig.legend(h,l,loc='upper center',ncol=2,bbox_to_anchor=(0.5,1.06))
note(fig,'Collective chunk size · median of 10 seeds per point · Profile F, 1 µs DCQCN matrix'); fig.tight_layout(); fig.savefig(f'{OUT}/overall-cct.png'); plt.close(fig)

# B: feedback separation
fig,axs=plt.subplots(2,2,figsize=(11,7.6),sharex=True,sharey=True)
pairs=[('conweave-symphony-separated','conweave-symphony','Original Symphony',S1,'o',-0.08),('conweave-symphony-egress-alpha-separated','conweave-symphony-egress-alpha','Egress-aware, local α',S4,'s',0.08)]
for ax,sc in zip(axs.flat,SC):
  ax.axhline(0,color='#9e9e9e',lw=1)
  for a,b,l,c,m,off in pairs:
    v=[paired(a,b,ch,sc) for ch in CH]; xs=np.arange(4)+off
    ax.errorbar(xs,[x[0] for x in v],yerr=[[x[0]-x[1] for x in v],[x[2]-x[0] for x in v]],color=c,lw=2.8,marker=m,ms=9.5,mec='white',mew=1.8,capsize=0,elinewidth=3,alpha=.95,label=l)
  ax.set_title(SCL[sc],loc='left'); ax.set_xticks(range(4),CHL)
for ax in axs[:,0]: ax.set_ylabel('CCT gain of separated vs shared CE (%)')
h,l=axs[0,0].get_legend_handles_labels(); fig.legend(h,l,loc='upper center',ncol=2,bbox_to_anchor=(0.5,1.04))
note(fig,'Median paired gain and 95% bootstrap interval (10,000 resamples) · 10 matched seeds · positive = separated faster'); fig.tight_layout(); fig.savefig(f'{OUT}/feedback-separation.png'); plt.close(fig)

# C: NOTIFY by cause (replays)
cnt={}
for sc in SC:
  for tr in ['conweave-symphony','conweave-symphony-separated']:
    c=collections.Counter()
    for line in gzip.open(f'{SUB}/profile-f-feedback-1us/{sc}/{tr}/provenance.log.gz','rt'):
      if line.startswith('CW_PROV_NOTIFY'): c[line.rsplit('causes=',1)[1].strip()]+=1
    cnt[(sc,tr)]=c
fig,ax=plt.subplots(figsize=(11,4.8))
x=[];lab=[];i=0
for sc in SC:
  for tr,tl in [('conweave-symphony','Shared'),('conweave-symphony-separated','Separated')]:
    x.append(i); lab.append(tl); i+=1
  ax.text(i-1.5,-0.16,SCL[sc],transform=ax.get_xaxis_transform(),ha='center',color=INK,fontsize=10.5,fontweight='bold')
  i+=0.6
bottom=np.zeros(len(x)); k=0
for cause,cl,col in [('1','Queue only',S1),('2','Symphony only',S3),('3','Both causes',S4)]:
  vals=np.array([cnt[(sc,tr)].get(cause,0) for sc in SC for tr in ['conweave-symphony','conweave-symphony-separated']])
  ax.bar(x,vals,bottom=bottom,width=0.78,color=col,edgecolor='white',linewidth=2,label=cl); bottom+=vals
for xi,tot in zip(x,bottom): ax.text(xi,tot+8,f'{int(tot)}',ha='center',color=INK,fontsize=10)
ax.set_xticks(x,lab,fontsize=9.5); ax.set_ylabel('NOTIFYs in one run'); ax.legend(loc='upper left',ncol=3); ax.grid(axis='x',visible=False)
note(fig,'ConWeave + original Symphony · 512 KiB · seed 1 · cause recorded at the destination ToR (feedback provenance replays)'); fig.tight_layout(); fig.savefig(f'{OUT}/notify-by-cause.png'); plt.close(fig)

# D: ablation 4 MiB
fig,axs=plt.subplots(1,2,figsize=(12,4.8),sharey=True)
ab=[('conweave','ConWeave',S1),(None,'Original Symphony',S3),(None,'Egress gate',S2),(None,'Egress gate + local α',S4)]
for ax,(mode,suf) in zip(axs,[('Shared CE',''),('Separated feedback','-separated')]):
  ts=['conweave','conweave-symphony'+suf,'conweave-symphony-egress'+suf,'conweave-symphony-egress-alpha'+suf]
  for j,(t,(_,l,c)) in enumerate(zip(ts,ab)):
    ax.bar(np.arange(4)+(j-1.5)*0.2,[med('4194304',sc,t) for sc in SC],width=0.2,color=c,edgecolor='white',linewidth=2,label=l)
  ax.set_title(mode,loc='left'); ax.set_xticks(range(4),[SCL[s] for s in SC]); ax.grid(axis='x',visible=False)
axs[0].set_ylabel('Median CCT (ms)'); h,l=axs[0].get_legend_handles_labels(); fig.legend(h,l,loc='upper center',ncol=4,bbox_to_anchor=(0.5,1.06))
note(fig,'4 MiB chunks · median of 10 seeds per bar · lower is faster'); fig.tight_layout(); fig.savefig(f'{OUT}/ablation-4mib.png'); plt.close(fig)

# E: Figure 4 egress
c=list(csv.DictReader(open(f'{SUB}/figure4-1us/dedicated-rails/bytes-8000000/seed-1/egress/comparison.csv')))
lbl={'off':'ECMP + DCQCN','on':'Original Symphony','egress':'Egress-aware Symphony'}
fig,ax=plt.subplots(figsize=(8.5,3.6))
vals=[float(r['cct_ms'])/1000 for r in c]
ax.barh(range(len(c)),vals,color=S1,height=0.58,edgecolor='white',linewidth=2)
for i,v in enumerate(vals): ax.text(v+0.05,i,f'{v:.3f} s',va='center',color=INK)
ax.set_yticks(range(len(c)),[lbl[r['mode']] for r in c]); ax.invert_yaxis(); ax.set_xlabel('Collective completion time (s)'); ax.set_xlim(0,6.2); ax.grid(axis='y',visible=False)
note(fig,'Figure 4 reconstruction · 32 hosts, 4 ToRs, 4 spines, dedicated rails · 8 MB transfers · seed 1 only'); fig.tight_layout(); fig.savefig(f'{OUT}/figure4-egress.png'); plt.close(fig)
print('ok', {k:dict(v) for k,v in cnt.items()})
