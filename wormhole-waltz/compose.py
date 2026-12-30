"""Original portal waltz, edited and rendered with GPT Studio."""
from pathlib import Path
from studio import Project
import array, hashlib, json, wave
RATE=24000
BPM=96
BEATS=24
OUT=Path(__file__).resolve().parent
# 3/4; D minor - Bb - Gm - A - Dm - F - A7 - Dm.
# Cyan and violet enter on alternating parts of the bar.
MELODY=[
("D5","F5","A5","G5"),("F5","D5","Bb4","C5"),
("G5","Bb5","A5","G5"),("E5","C#5","A4","C#5"),
("D5","F5","A5","D6"),("C6","A5","F5","G5"),
("E5","G5","A5","C#6"),("D6","A5","F5","D5")]
HARMONY=[
("D3","A3","F4","A4"),("Bb2","F3","D4","F4"),
("G2","D3","Bb3","D4"),("A2","E3","C#4","E4"),
("D3","A3","F4","A4"),("F3","C4","A4","C5"),
("A2","E3","G3","C#4"),("D3","A3","F4","A4")]
def compose(swaps):
 p=Project(BPM,RATE,1026,"Wormhole Waltz — "+("Portal crossing" if swaps else "Fixed sides"))
 with p.transaction():
  p.settings(metadata={"composer":"Dotty","meter_note":"3/4, 8 bars; synthetic original score","pan_note":"Cyan and Violet swap stereo sides at beats 6, 12, 18." if swaps else "Cyan left, Violet right throughout."})
  p.meter(0,3,4)
  p.instrument("Cyan glass","bell",oscillators=[{"wave":"sine","gain":1},{"wave":"sine","gain":.18,"ratio":2.71},{"wave":"sine","gain":.08,"ratio":5.4}],adsr=[.003,.18,.06,.12])
  p.instrument("Violet reed","flute",oscillators=[{"wave":"sine","gain":.83},{"wave":"sine","gain":.13,"ratio":2},{"wave":"sine","gain":.05,"ratio":3}],adsr=[.014,.10,.25,.08])
  p.instrument("Orbit bass","marimba",adsr=[.004,.22,.08,.12])
  p.instrument("Orbit ticks","hat",oscillators=[{"wave":"noise","gain":.3},{"wave":"sine","gain":.26,"ratio":2.1}],adsr=[.001,.025,0,.02],filter="bandpass",cutoff=3800)
  for track,inst,pan,vol in [("Cyan","Cyan glass",-.77,.48),("Violet","Violet reed",.77,.42),("Bass","Orbit bass",0,.48),("Tick","Orbit ticks",0,.16)]:
   p.track(track,inst);p.mix(track,volume=vol,pan=pan)
  # Both sides fully cross during a silent/shared inter-bar gap;
  # no change to musical pitches, rhythm, voicing or source instruments.
  if swaps:
   a=[(0,-.77)]; z=-.77
   for beat in (6,12,18):
    a.extend([(beat-.2,z),(beat-.04,-z)]);z=-z
   a.append((24,z))
   p.automate("Cyan","pan",[list(x) for x in a]);p.automate("Violet","pan",[[t,-v] for t,v in a])
  for i,(m,h) in enumerate(zip(MELODY,HARMONY)):
   beat=3*i
   for tr in ("Cyan","Violet","Bass","Tick"):p.pattern(f"{tr} {i+1}",3)
   if i<7:
    # first two notes on cyan, answers on violet, clear gap before next downbeat
    a,b,c,d=m
    p.note(f"Cyan {i+1}",a,0,.30,.84);p.note(f"Cyan {i+1}",b,.5,.25,.71)
    p.note(f"Violet {i+1}",c,1,.38,.82);p.note(f"Violet {i+1}",d,1.65,.33,.66)
    p.note(f"Cyan {i+1}",b,2.15,.19,.44)
   else:
    p.note("Cyan 8","D6",0,.35,.86);p.note("Violet 8","A5",.55,.35,.74)
    p.note("Cyan 8","F5",1.1,.35,.68);p.note("Violet 8","D5",1.65,.48,.86)
   root,fifth,tone,top=h
   p.note(f"Bass {i+1}",root,0,.48,.75);p.note(f"Bass {i+1}",fifth,1,.20,.50)
   p.note(f"Bass {i+1}",tone,1,.26,.41);p.note(f"Bass {i+1}",top,2,.21,.43)
   if i!=7:p.note(f"Tick {i+1}","C4",1,.08,.55);p.note(f"Tick {i+1}","D4",2,.065,.47)
   for tr in ("Cyan","Violet","Bass","Tick"):p.place(tr,f"{tr} {i+1}",beat)
   p.marker(f"Bar {i+1}",beat)
  for beat in (6,12,18):p.marker(f"Portal crossing {beat//6}",beat)
  p.section("Approach",0,6);p.section("Across",6,12);p.section("Return",12,18);p.section("Home",18,24)
  p.loop(0,24)
 return p

def inspect(path):
 with wave.open(str(path)) as f:
  assert (f.getframerate(),f.getnchannels(),f.getsampwidth(),f.getnframes())==(RATE,2,2,360000)
  a=array.array("h",f.readframes(f.getnframes()))
  assert 1500<max(map(abs,a))<32767
  return {"frames":len(a)//2,"peakPCM":max(map(abs,a)),"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"samples":a}
def main():
 comparisons=[];maps=[]
 for title,swaps in (("fixed",False),("portal",True)):
  p=compose(swaps);score=OUT/f"{title}.gstudio";wav=OUT/f"{title}.wav"
  p.save(score);p.wav(wav,loop=True);p.midi(OUT/f"{title}.mid")
  q=Project.load(score);q.wav(OUT/"repeat.wav",loop=True)
  assert wav.read_bytes()==(OUT/"repeat.wav").read_bytes();(OUT/"repeat.wav").unlink()
  maps.append(q.timing());comparisons.append(inspect(wav))
  (OUT/f"{title}-timing.json").write_text(json.dumps(maps[-1],indent=2)+"\n")
 assert maps[0]["notes"]==maps[1]["notes"] and len(maps[0]["bars"])==8
 assert maps[0]["markers"]==maps[1]["markers"] and len(maps[0]["markers"])==11
 assert comparisons[0]["samples"]!=comparisons[1]["samples"]
 # Because the notes begin on downbeats, stable isolated cyan attack windows
 # should move to the opposite side in bars 3/4 and 7/8. Compare absolute
 # difference between L/R for the first 0.20 s of each bar (bass is centered).
 def signed(samples,i):
  offset=round(i*3*60/BPM*RATE);seg=samples[offset*2:(offset+4800)*2];return sum(abs(x) for x in seg[::2])-sum(abs(x) for x in seg[1::2])
 dirs=[[signed(c["samples"],i) for i in range(8)] for c in comparisons]
 assert all(x>0 for x in dirs[0])
 assert [x>0 for x in dirs[1]]==[True,True,False,False,True,True,False,False]
 report={"bpm":BPM,"meter":[3,4],"bars":8,"seconds":15,"notes":len(maps[0]["notes"]),"markers":maps[0]["markers"],
         "pan_balance_fixed":dirs[0],"pan_balance_portal":dirs[1],"renders":[{k:v for k,v in x.items() if k!="samples"} for x in comparisons]}
 (OUT/"check.json").write_text(json.dumps(report,indent=2)+"\n");print(json.dumps(report,indent=2))
if __name__=="__main__": main()
