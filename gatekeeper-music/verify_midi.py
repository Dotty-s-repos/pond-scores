"""Independent, deliberately small SMF reader for this project's emitted subset."""
import struct,json,wave,array
from pathlib import Path
d=Path(__file__).resolve().parent
data=json.loads((d/'timing.json').read_text())
def parse(raw):
 assert raw[:4]==b'MThd' and struct.unpack_from('>IHHH',raw,4)==(6,1,4,960)
 pos=14; notes=[]; meta=[]
 def var():
  nonlocal pos
  x=0
  while True:
   b=raw[pos];pos+=1;x=x*128+(b&127)
   if b<128:return x
 for i in range(4):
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
for n in ['dusk','night']:
 notes,meta=parse((d/(n+'.mid')).read_bytes())
 expected=sorted((v['track'],round(v['at']*960),round((v['at']+v['duration'])*960),round(v['pitch']),round(v['velocity']*127)) for v in data[n]['notes'])
 assert notes==expected
 assert (0,81,(625000).to_bytes(3,'big')) in meta
 assert (0,88,bytes([3,2,24,8])) in meta
 assert [t for t,typ,p in meta if typ==6]==[i*2880 for i in range(8)]
 print(n,len(notes),'MIDI notes match all onset, end, pitch, velocity ticks; eight bar markers')
 for f in [n+'.wav']:
  with wave.open(str(d/f)) as w:
   pcm=array.array('h',w.readframes(w.getnframes()))
   assert max(map(abs,pcm))<32767 and not any(pcm[-1000:])
print('Independent MIDI verification passed')
