"""Seven Lily Pads — original miniature pond chorus in 7/8, GPT Studio."""
from pathlib import Path
from studio import Project
import json,wave,array,hashlib,subprocess
D=Path(__file__).resolve().parent
BPM=126
RATE=24000
BAR=3.5
BARS=12
LENGTH=42
# D Dorian, with each bar articulated as 3+2+2, 2+2+3, or a reprise.
GROUPS=[(3,2,2)]*4+[(2,2,3)]*4+[(3,2,2),(2,2,3),(3,2,2),(2,2,3)]
HARMONY=[
 ("D3","A3","F4","C5"),("G2","D3","B3","A4"),("A2","E3","G4","C5"),("D3","A3","F4","D5"),
 ("C3","G3","E4","B4"),("G2","D3","B3","D5"),("A2","E3","C4","G4"),("D3","A3","F4","A4"),
 ("D3","A3","F4","C5"),("G2","D3","B3","A4"),("A2","E3","G4","C5"),("D3","A3","F4","D5")]
# (eighth-note onset, pitch, duration in eighth notes)
TUNES=[
 [(0,"D4",1),(1,"F4",1),(2,"G4",1),(3,"A4",2),(5,"C5",1),(6,"A4",1)],
 [(0,"B4",2),(2,"G4",1),(3,"A4",1),(4,"G4",1),(5,"D4",2)],
 [(0,"E4",1),(1,"G4",1),(2,"A4",1),(3,"C5",2),(5,"B4",1),(6,"G4",1)],
 [(0,"F4",2),(2,"E4",1),(3,"D4",2),(5,"A3",1),(6,"D4",1)],
 [(0,"E4",2),(2,"G4",2),(4,"B4",1),(5,"C5",1),(6,"G4",1)],
 [(0,"D5",1),(1,"B4",1),(2,"A4",2),(4,"G4",2),(6,"E4",1)],
 [(0,"C5",2),(2,"B4",1),(3,"A4",1),(4,"G4",1),(5,"E4",2)],
 [(0,"F4",1),(1,"A4",1),(2,"G4",2),(4,"F4",1),(5,"E4",1),(6,"D4",1)],
 [(0,"D5",1),(1,"F5",1),(2,"E5",1),(3,"D5",2),(5,"C5",1),(6,"A4",1)],
 [(0,"B4",2),(2,"D5",2),(4,"G4",1),(5,"A4",1),(6,"B4",1)],
 [(0,"C5",1),(1,"G4",1),(2,"A4",1),(3,"E5",2),(5,"D5",1),(6,"C5",1)],
 [(0,"A4",2),(2,"F4",2),(4,"E4",1),(5,"D4",2)]]
TRACKS=[
 ("Pond croak","Croak",.24,-.12),
 ("Reed whistle","Whistle",.31,.25),
 ("Bubble bells","Bubbles",.24,-.55),
 ("Lily skin","Skin",.20,.45),
 ("Marsh glow","Glow",.17,0)]
def starts(groups):return [0,groups[0],groups[0]+groups[1]]
def make():
    p=Project(BPM,RATE,6412,"Seven Lily Pads")
    expected={t:[] for t,_,_,_ in TRACKS}
    with p.transaction():
        p.settings(metadata={"composer":"Dotty","description":"An original five-voice miniature in D Dorian and 7/8, shifting accents under the melody."})
        p.meter(0,7,8)
        p.section("First bank",0,14);p.section("Backwater",14,28);p.section("Return",28,42)
        p.instrument("Croak","bass",oscillators=[{"wave":"sine","gain":1,"fm":1.8,"fm_ratio":1.5},{"wave":"triangle","gain":.3,"ratio":.5}],adsr=[.015,.19,.28,.06],cutoff=900)
        p.instrument("Whistle","flute",oscillators=[{"wave":"sine","gain":1},{"wave":"sine","gain":.08,"ratio":2},{"wave":"noise","gain":.012}],adsr=[.025,.07,.65,.08],vibrato=.07)
        p.instrument("Bubbles","bell",oscillators=[{"wave":"sine","gain":1},{"wave":"sine","gain":.23,"ratio":2.71},{"wave":"sine","gain":.07,"ratio":4.1}],adsr=[.002,.12,.04,.09])
        p.instrument("Skin","tom",adsr=[.001,.10,.0,.035],sweep=4)
        p.instrument("Glow","pad",oscillators=[{"wave":"triangle","gain":1},{"wave":"sine","gain":.16,"ratio":2}],adsr=[.09,.17,.55,.06],cutoff=1500,unison=1)
        for name,patch,gain,pan in TRACKS:
            p.track(name,patch);p.mix(name,volume=gain*2.5,pan=pan)
        for b,(groups,chord,tune) in enumerate(zip(GROUPS,HARMONY,TUNES)):
            base=b*BAR;accents=starts(groups);p.marker(f"Pad {b+1} / "+ "+".join(map(str,groups)),base)
            for tr,_,_,_ in TRACKS:p.pattern(f"{tr} {b+1}",BAR)
            def note(track,pitch,tick,dur,velocity):
                assert tick>=0 and tick+dur<=7
                p.note(f"{track} {b+1}",pitch,tick*.5,dur*.5,velocity)
                expected[track].append((base+tick*.5,pitch,dur*.5))
            for i,tick in enumerate(accents):
                note("Pond croak",chord[i%2],tick,groups[i]*.66,.74 if i==0 else .60)
                note("Lily skin","D3" if i==0 else "A3",tick,.32,.77 if i==0 else .57)
            # One tiny reply on the last weak eighth; ears should hear grouping shifts.
            if b%2==0:note("Lily skin","D4",6,.25,.36)
            for i,(tick,pitch,dur) in enumerate(tune):
                note("Reed whistle",pitch,tick,dur*.86,.79 if tick in accents else .63)
            for i,tick in enumerate(range(1,7,2)):
                note("Bubble bells",chord[2+i%2],tick,.60,.49 if b<8 else .63)
            # Long soft dyad, releases before the next bar.
            for pitch in chord[2:]:note("Marsh glow",pitch,0,6.4,.42 if b<4 else .51)
            for tr,_,_,_ in TRACKS:p.place(tr,f"{tr} {b+1}",base)
        p.loop(0,LENGTH)
    return p,expected
def inspect(path):
    with wave.open(str(path)) as w:
        n=w.getnframes();assert (w.getnchannels(),w.getsampwidth(),w.getframerate())==(2,2,RATE)
        assert n==480000,n
        pcm=array.array("h",w.readframes(n))
    assert 100<max(map(abs,pcm))<32767
    return {"frames":n,"peak":max(map(abs,pcm)),"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
def flac_and_check(src):
    dst=src.with_suffix(".flac")
    subprocess.run(["ffmpeg","-y","-v","error","-i",str(src),"-c:a","flac",str(dst)],check=True)
    raw=subprocess.check_output(["ffmpeg","-v","error","-i",str(dst),"-f","s16le","-acodec","pcm_s16le","-"])
    with wave.open(str(src)) as w: assert raw==w.readframes(w.getnframes())
    return hashlib.sha256(dst.read_bytes()).hexdigest()
def main():
    p,expected=make();p.save(D/"seven-lily-pads.gstudio");p.midi(D/"seven-lily-pads.mid")
    p.wav(D/"seven-lily-pads.wav",loop=True)
    q=Project.load(D/"seven-lily-pads.gstudio")
    q.wav(D/"repeat.wav",loop=True)
    assert (D/"repeat.wav").read_bytes()==(D/"seven-lily-pads.wav").read_bytes()
    (D/"repeat.wav").unlink()
    t=q.timing()
    (D/"timing.json").write_text(json.dumps(t,indent=2)+"\n")
    assert [x["beat"] for x in t["bars"]]==[i*BAR for i in range(BARS)]
    assert all(x["meter"]==[7,8] for x in t["bars"])
    import re
    def midi(name):
        m=re.fullmatch(r"([A-G])([#b]?)([0-9]+)",name)
        return 12*(int(m[3])+1)+dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[m[1]]+{"":0,"#":1,"b":-1}[m[2]]
    for track,notes in expected.items():
        wanted=sorted((round(at,8),midi(pitch),round(dur,8)) for at,pitch,dur in notes)
        got=sorted((round(n["at"],8),n["pitch"],round(n["duration"],8)) for n in t["notes"] if n["track"]==track)
        assert wanted==got,(track,wanted,got)
    assert len(t["notes"])==sum(map(len,expected.values()))
    print("Verified all",len(t["notes"]),"note events and 12 exact bar starts.")
    stems={}
    for i,(name,_,_,_) in enumerate(TRACKS):
        path=D/f"voice-{i+1}.wav";q.wav(path,loop=True,tracks=[name]);stems[name]={**inspect(path),"flac_sha256":flac_and_check(path)}
    report={"bpm":BPM,"meter":[7,8],"bars":BARS,"groups":GROUPS,"duration_seconds":20,
            "expected_notes":{k:len(v) for k,v in expected.items()},
            "mix":{**inspect(D/"seven-lily-pads.wav"),"flac_sha256":flac_and_check(D/"seven-lily-pads.wav")},
            "stems":stems}
    (D/"report.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
if __name__=="__main__":main()
