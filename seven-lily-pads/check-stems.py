from pathlib import Path
import wave
import numpy as np
D=Path(__file__).resolve().parent
def read(f):
    with wave.open(str(f)) as w:
        assert (w.getframerate(),w.getnchannels(),w.getsampwidth(),w.getnframes())==(24000,2,2,480000)
        return np.frombuffer(w.readframes(w.getnframes()),dtype="<i2").astype(np.int32)
mix=read(D/"seven-lily-pads.wav")
stems=sum(read(D/f"voice-{i+1}.wav") for i in range(5))
diff=np.abs(mix-stems)
assert diff.size==960000 and diff.max()<=2
print("All 960000 channel samples agree within two PCM units; max",diff.max())
