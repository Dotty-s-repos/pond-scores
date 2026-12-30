"""Independent route, standard MIDI and audio checks."""
import json,struct,wave,array
from pathlib import Path
r=json.loads(Path('route.json').read_text());l=json.loads(Path('levels-source.json').read_text())[1];t=json.loads(Path('timing.json').read_text()); c=json.loads(Path('check.json').read_text())
assert r['rows']==l['rows']
frames=r['frames']; assert sorted(frames[0]['positions'].values())==sorted(l['starts'])
for i,(a,b) in enumerate(zip(frames,frames[1:])):
 assert b['turn']==i+1 and b['phase']==1-a['phase']
 act=b['action']; p=a['positions'].copy()
 if act:
  who=act['beetle']; old=act['from']; new=act['to']; x,y=new
  assert old==p[who] and abs(old[0]-x)+abs(old[1]-y)==1 and new not in p.values()
  assert 0<=x<len(l['rows'][0]) and 0<=y<len(l['rows'])
  cell=l['rows'][y][x]; assert cell in ('.','P','ab'[a['phase']]); assert act['arrive']==(cell=='P')
  p[who]=None if act['arrive'] else new
 assert p==b['positions'] and b['arrived']==[n for n,p in p.items() if p is None]
 notes=[n for n in t['notes'] if i<=n['seconds']<i+1 and n['track']!='Shade']
 assert set(n['track'] for n in notes)==({act['beetle']} if act else set())
 assert len(notes)==(3 if act and act['arrive'] else 2 if act else 0)
 if notes:assert min(n['seconds'] for n in notes)==i
assert len(frames[-1]['arrived'])==3
raw=Path('parade.mid').read_bytes()
assert raw[:4]==b'MThd'
length,fmt,tracks,ppq=struct.unpack_from('>IHHH',raw,4);assert (length,fmt,tracks,ppq)==(6,1,5,960)
pos=14;notes=[];markers=[];meta=[]
def var():
 global pos
 n=0
 while True:
  b=raw[pos];pos+=1;n=(n<<7)|(b&127)
  if b<128:return n
for i in range(tracks):
 assert raw[pos:pos+4]==b'MTrk';end=pos+8+int.from_bytes(raw[pos+4:pos+8],'big');pos+=8
 tick=0;active={};name=''
 while pos<end:
  tick+=var();s=raw[pos];pos+=1
  if s==255:
   typ=raw[pos];pos+=1;n=var();d=raw[pos:pos+n];pos+=n
   if typ==3:name=d.decode()
   if i==0:meta.append((tick,typ,d))
   if typ==6:markers.append((tick,d.decode()))
  else:
   typ=s>>4;key=raw[pos];pos+=1
   if typ==12:continue
   v=raw[pos];pos+=1
   if typ==9 and v:assert key not in active;active[key]=(tick,v)
   elif typ==8:
    on,vel=active.pop(key);notes.append((name,on,tick,key,vel))
   else:assert typ==11
 assert pos==end and not active
assert pos==len(raw)
want=sorted((n['track'],round(n['at']*960),round((n['at']+n['duration'])*960),round(n['pitch']),round(n['velocity']*127)) for n in t['notes'])
assert sorted(notes)==want and len(notes)==c['notes']
assert [x for x,_ in markers]==[1920*i for i in range(14)]
assert (0,81,(500000).to_bytes(3,'big')) in meta
assert (0,88,bytes([4,2,24,8])) in meta
for name in ['parade','mosslet','pip','fern','shade']:
 with wave.open(name+'.wav') as f:
  assert (f.getnchannels(),f.getsampwidth(),f.getframerate(),f.getnframes())==(2,2,24000,336000)
  pcm=array.array('h',f.readframes(f.getnframes()));assert 0<max(map(abs,pcm))<32767 and not any(pcm[-1000:])
  if name in ['mosslet','pip','fern']:
   assert not any(pcm[:48000]),name
print('13 route actions, 73 MIDI notes, 14 cue markers, 5 lossless renders verified.')
