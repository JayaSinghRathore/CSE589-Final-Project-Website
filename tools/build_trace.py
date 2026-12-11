"""Build simulators/game-simulator/trace-data.js from the ns-3 feedback-provenance replays.

Keeps CE marks, CE arrivals, NOTIFYs, path exclusions, blocked decisions and path changes
for the eight 512 KiB seed-1 replays, encoded compactly for the game's Switch Log Console.
Usage: python3 tools/build_trace.py <profile-f-feedback-1us dir> <output .js>
"""
import gzip,json,sys,os
base=sys.argv[1]; out=sys.argv[2]
TYPES=['ECN_PROV_MARK','CW_PROV_RX','CW_PROV_NOTIFY','CW_PROV_EXCLUDE','CW_PROV_CANDIDATES','CW_PROV_PATH']
FIELDS={}
res={'types':TYPES,'source':'OwenSchillaci/Conweave-Symphony@submission-cleanup results/submission/profile-f-feedback-1us (512 KiB, seed 1, DCQCN alpha interval 1 us)','runs':{}}
for sc in ['clean','hotspot','skew','both']:
  for tr in ['conweave-symphony','conweave-symphony-separated']:
    d=f'{base}/{sc}/{tr}/'
    s=json.load(open(d+'summary.json'))
    ev=[]
    for l in gzip.open(d+'provenance.log.gz','rt'):
      p=l.split(); t=p[0]
      if t not in TYPES: continue
      kv=dict(x.split('=',1) for x in p[1:])
      if t=='CW_PROV_RX' and kv.get('causes','0')=='0': continue
      if t=='CW_PROV_CANDIDATES' and kv.get('found')=='1': continue
      if t=='CW_PROV_PATH' and kv.get('initial')=='1': continue
      tn=int(kv.pop('time_ns'))
      keys=list(kv.keys()); FIELDS.setdefault(t,keys)
      if FIELDS[t]!=keys: raise SystemExit('field order differs '+t)
      ev.append([tn-int(s['start_ns']),TYPES.index(t)]+[int(v) if v.isdigit() and len(v)<16 else v for v in kv.values()])
    ev.sort(key=lambda e:e[0])
    res['runs'][f'{sc}|{tr}']={'cct_ns':s['cct_ns'],'start_ns':s['start_ns'],'counts':{k:s[k] for k in ['queue_marks','symphony_marks','both_marks','notify','exclusions','forwarded_reroutes','voq_packets','reply_timeouts']},'events':ev}
res['fields']=[FIELDS.get(t,[]) for t in TYPES]
js='// Real ns-3 switch trace events (Profile F feedback provenance replays). Generated; do not edit.\nwindow.PROFILE_F_TRACE = '+json.dumps(res,separators=(',',':'))+';\n'
open(out,'w').write(js); print(len(js), {k:len(v['events']) for k,v in res['runs'].items()})
