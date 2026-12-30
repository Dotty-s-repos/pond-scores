"""Solve the harder trail independently, then identify successive beetle moves."""
from collections import deque
from pathlib import Path
import json
l=json.loads(Path('levels-source.json').read_text())[1]
rows=l['rows'];w=len(rows[0]);flat=''.join(rows);pond=flat.index('P')
idx=lambda p:p[1]*w+p[0];coord=lambda i:[i%w,i//w]
initial=0,tuple(sorted(map(idx,l['starts'])))
queue=deque([initial]);parent={initial:None};distance={initial:0};count={initial:1}
while queue:
 s=queue.popleft();phase,bugs=s
 if not bugs:continue
 actions=[(None,None,bugs)]
 for u in bugs:
  x,y=u%w,u//w
  for xx,yy in ((x,y-1),(x+1,y),(x,y+1),(x-1,y)):
   if 0<=xx<w and 0<=yy<len(rows):
    v=yy*w+xx
    if v not in bugs and flat[v] in ('.','P','ab'[phase]):
     actions.append((u,v,tuple(sorted([i for i in bugs if i!=u]+([v] if v!=pond else [])))))
 for u,v,new in actions:
  t=(1-phase,new)
  if t not in parent:parent[t]=(s,u,v);distance[t]=distance[s]+1;count[t]=0;queue.append(t)
  if distance[t]==distance[s]+1:count[t]+=count[s]
ends=[s for s in distance if not s[1]];best=min(distance[s] for s in ends);ends=[s for s in ends if distance[s]==best]
assert best==13 and sum(count[s] for s in ends)==1
s=ends[0];route=[]
while parent[s] is not None:
 s,u,v=parent[s];route.append(None if u is None else [coord(u),coord(v)])
route.reverse()
positions={'Fern':l['starts'][0],'Pip':l['starts'][1],'Mosslet':l['starts'][2]};frames=[{'turn':0,'phase':0,'positions':positions.copy(),'action':None,'arrived':[]}]
for i,act in enumerate(route):
 p=positions.copy();who=next((n for n,loc in p.items() if act and loc==act[0]),None);a=None
 if act:
  dest=act[1];ispond=idx(dest)==pond;p[who]=None if ispond else dest;a={'beetle':who,'from':act[0],'to':dest,'arrive':ispond}
 positions=p;frames.append({'turn':i+1,'phase':(i+1)%2,'positions':p.copy(),'action':a,'arrived':[n for n,loc in p.items() if loc is None]})
Path('route.json').write_text(json.dumps({'rows':rows,'frames':frames},indent=2)+'\n')
print('Unique shortest: 13, reachable states:',len(parent))
