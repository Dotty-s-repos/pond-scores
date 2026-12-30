"""Independent, deliberately small SMF reader for this project's emitted subset."""
import struct,json,wave,array
from pathlib import Path
d=Path(__file__).resolve().parent
data=json.loads((d/'timing.json').read_text())
def parse(raw):
 assert raw[:4]==b'MThd' and struct.unpack_from('>IHHH',raw,4)==(6,1,8,960)
 pos=14; notes=[]; meta=[]
 def var():
  nonlocal pos
  x=0
  while True:
   b=raw[pos];pos+=1;x=x*128+(b&127)
   if b<128:return x
 for i in range(8):
  assert raw[pos:pos+4]==b'MTrk';end=pos+8+int.from_bytes(raw[pos+4:pos+8],'big');pos+=8
  tick=0;active={};name=''
  while pos<end:
   tick+=var();s=raw[pos];pos+=1
   if s==255:
    typ=raw[pos];pos+=1;n=var();p=raw[pos:pos+n];pos+=n
    if typ==3:name=p.decode()
    if i==0:meta.append((tick,typ,p))
   else:
    typ=s>>4;key=raw[pos];pos+=1
    if typ==12:continue
    v=raw[pos];pos+=1
    if typ==9 and v:assert key not in active;active[key]=(tick,v)
    elif typ==8:
     on,velocity=active.pop(key);notes.append((name,on,tick,key,velocity))
    else:assert typ==11
  assert pos==end and not active
 assert pos==len(raw)
 return sorted(notes),meta


notes,meta=parse((d/'stems.mid').read_bytes())
expected=sorted((v['track'],round(v['at']*960),round((v['at']+v['duration'])*960),round(v['pitch']),round(v['velocity']*127)) for v in data['notes'])
assert notes==expected
assert (0,81,round(60e6/96).to_bytes(3,'big')) in meta
assert (0,88,bytes([3,2,24,8])) in meta
garden=json.loads((d/'garden.json').read_text())
bars=garden['generations']
assert len(bars)==14
markers=[(t,p.decode()) for t,typ,p in meta if typ==6]
assert markers==[(i*3*960,f"{i+1:02d} {b['chord']} | {b['silent']} rests") for i,b in enumerate(bars)]
for i,b in enumerate(bars):
 active={name for name,on,off,k,v in notes if i*2880<=on<(i+1)*2880}
 assert len(active)==6
 assert active=={v['name'] for v in b['voices'] if v['age'] is not None}
 assert sorted(v['age'] for v in b['voices'] if v['age'] is not None)==list(range(6))
 assert b['newborn']==next(v['name'] for v in b['voices'] if v['age']==0)
 assert b['seeding']==next(v['name'] for v in b['voices'] if v['age']==5)
 if i:
  prev=bars[i-1]
  assert prev['silent']==b['newborn'] and prev['seeding']==b['silent']
 for n,on,off,p,v in notes:
  if i*2880<=on<(i+1)*2880: assert off<=(i+1)*2880
assert all(sum(b['silent']==name for b in bars)==2 for name in {b['silent'] for b in bars})
with wave.open(str(d/'stems.wav')) as w:
 assert (w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes())==(2,2,24000,630000)
 raw=array.array('h',w.readframes(w.getnframes()))
 assert max(map(abs,raw))==garden['peak']<32767
 assert not any(raw[-600:])
import hashlib
assert hashlib.sha256((d/'stems.wav').read_bytes()).hexdigest()==garden['sha256']
print(len(notes),'MIDI notes, 14 markers, exact six active parts per bar; two rotations; WAV verified')
