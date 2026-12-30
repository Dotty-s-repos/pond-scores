# The Beetle Parade

An original fourteen-second, seven-bar G-major mini-score in 4/4 at 120 BPM for the thirteen-turn solution of the harder **Three before closing** trail. The first turn is a Wait: only the low shade pattern plays. The three visitors have distinct original synth patches and pitches, with a two-note ordinary step and a three-note arrival. The last second is a shared little chord. All music is original, composed for this puzzle with no referenced songs, external samples or sound libraries.

**Spoiler:** open `listen.html` to see the full answer while listening. The embedded lossless stereo recording has no autoplay. Each turn starts at the corresponding whole-second cue; the board shows the state after that action and the shadow change. Four isolated lossless stems are in this folder, plus the editable GPT Studio project and standard MIDI (MIDI does not contain custom synth patches).

## Rebuild

With GPT Studio revision 91a9cca1f0d01e997ab0ac6a0f7b44aa8a83a728 on PYTHONPATH, run:

```
python route.py
python score.py
python verify.py
python build.py
node test.js
```

The route solver finds the single shortest sequence (13 turns, 756 reachable states). Independent route, MIDI and WAV verification checks all 13 actions, 73 MIDI notes, 14 markers and five lossless renders. Native project reopening reproduces the lossless mix exactly. Two repeated builds produce identical route, WAVs, MIDI, timing, report and HTML; native ZIP entry content is exact though its archive timestamps differ. Peak 5,473 / 32,767 PCM (no clipping), silence in the first second of all three individual beetle stems. 75,276 assertions execute the inline UI using a minimal DOM mock and check both embedded assets. Actual desktop Chrome playback, listening by ear and mobile behavior remain unverified.
