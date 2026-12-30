"""Independent, deliberately small SMF reader for this project's emitted subset."""
import struct,json,wave,array
from pathlib import Path
d=Path(__file__).resolve().parent
data=json.loads((d/'timing.json').read_text())
def parse(raw):
 assert raw[:4]==b'MThd' and struct.unpack_from('>IHHH',raw,4)==(6,1,6,960)
 pos=14; notes=[]; meta=[]
 def var():
  nonlocal pos
  x=0
  while True:
   b=raw[pos];pos+=1;x=x*128+(b&127)
   if b<128:return x
 for i in range(6):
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

notes,meta=parse((d/'museum.mid').read_bytes())
expected=sorted((v['track'],round(v['at']*960),round((v['at']+v['duration'])*960),round(v['pitch']),round(v['velocity']*127)) for v in data['notes'])
assert notes==expected
assert (0,81,round(60e6/144).to_bytes(3,'big')) in meta
assert (0,88,bytes([3,2,24,8])) in meta
cue_data=json.loads((d/'cues.json').read_text())
assert [(t,p.decode()) for t,typ,p in meta if typ==6]==[(i*12*960,c['title']) for i,c in enumerate(cue_data['cues'])]
with wave.open(str(d/'museum.wav')) as w: raw=w.readframes(w.getnframes())
chunks=[]
for c in cue_data['cues']:
 with wave.open(str(d/c['file'])) as w:
  assert (w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes())==(2,2,24000,120000)
  chunks.append(w.readframes(w.getnframes()))
assert b''.join(chunks)==raw
print(len(notes),'MIDI notes match exact track/ticks/pitches/velocities; 7 correct markers; WAV cue payloads reconstruct whole suite')
