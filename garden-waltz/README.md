# One Garden, Three Windows

A twelve-second, 120 BPM, 3/4 original waltz in D minor, with small-reed, seed-shell and bass voices. Eight short bars, with the second phrase answering the first. The three audio windows use lossless crops of the same stereo PCM recording at 0–6, 3–9 and 6–12 seconds. Each neighboring pair has exactly 72,000 identical overlapping sample frames; recomposing without repeating the shared time produces the original 288,000 frames byte-for-byte.

Open `listen.html` offline. Each native audio player has its own position, and playing one pauses the others without rewinding them. Text below each player maps its local playhead to time in the complete garden. Four original picture assets from The Snail in Two Postcards accompany the clips. The original native GPT Studio score, MIDI and lossless WAV are editable or downloadable alongside the listener.

Build with the same GPT Studio v1 sources on PYTHONPATH:
```
python score.py
python build.py
node mock.js
```
The native score reopens and renders exactly, all eight embedded assets match, and 3,046 actual inline-script mock assertions check playback exclusivity, offset calculations and progress. No external samples or existing melody used. Exact desktop Chrome, mobile and by-ear playback verification pending.
