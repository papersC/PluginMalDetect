import sys,time,random,json
from pathlib import Path; ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'src'))
import numpy as np,pandas as pd
from pluginmaldetect import data,models,metrics
from pluginmaldetect.features import FEATURE_SET_ORDER,feature_set
X,y=data.load(); a,b,c,d=data.split(X,y)
ref=pd.read_csv(ROOT/'results/main_results.csv').set_index(['algo','feature_set'])
M={}; bad=0
for al in('rf','lgbm'):
  for f in FEATURE_SET_ORDER:
    m=models.make_model(al).fit(a[feature_set(f)],c); Z=b[feature_set(f)]; r=metrics.detection(d,m.predict(Z)); t=models.tree_structure(m,al); s=metrics.model_size_mb(m)
    q=ref.loc[(al,f)]
    ok=all(int(q[k])==r[k] for k in('TN','FP','FN','TP')) and int(q.total_nodes)==t['total_nodes'] and abs(q.model_size_mb-s)<2e-4
    if not ok: bad+=1; print('DIFF',al,f,r,t,s)
    M[al,f]=(m,Z)
print('models differing from release:',bad)
random.seed(1); R={k:[] for k in M}; MED={k:[] for k in M}
for rd in range(8):
  ks=list(M); random.shuffle(ks)
  for k in ks:
    m,Z=M[k]
    for _ in range(5): m.predict(Z)
    v=[]
    for _ in range(100):
      t=time.perf_counter(); m.predict(Z); v.append((time.perf_counter()-t)*1e3)
    R[k].append(np.percentile(v,90)); MED[k].append(np.median(v))
for al in('rf','lgbm'):
  for f in FEATURE_SET_ORDER:
    v=R[al,f]; print(f"{al:5}{f:11} paper {ref.loc[(al,f)].latency_p90_ms_batch:6.2f} | p90 median {np.median(v):6.2f} min {min(v):6.2f} max {max(v):6.2f} | med {np.median(MED[al,f]):6.2f}")
for al in('rf','lgbm'):
  print(al,'rounds svcscan p90 < all p90:',sum(x<y for x,y in zip(R[al,'svcscan'],R[al,'all'])),'/8')
print('ratio lgbm/rf',{f:round(float(np.median(R['lgbm',f])/np.median(R['rf',f])),2) for f in FEATURE_SET_ORDER})
