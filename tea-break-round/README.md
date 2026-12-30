# Tea Break Round

An original twelve-second miniature in D major, at 120 BPM in 4/4. A dry, pitched paper stamp introduces an eighteen-note phrase. The cup repeats exactly the same timing and relative pitches two seconds later, one octave below; the stamp waits while the cup finishes, and both arrive at the final cadence. This is newly composed, using no borrowed melodies or samples.

Open `listen.html` offline for three native audio players (both, stamp, cup), a timed note-lane diagram, four cue buttons and editable score/MIDI/WAV links. Each independent take has a complete timeline including rests; only one plays at a time, and pausing the other takes does not rewind them. The illustrated panel is from Bench Seven; the editable GPT Paint document is in that companion project.

Build with GPT Studio v1 on PYTHONPATH:
```
python score.py
python build.py
node test.js
```

Both isolated takes and the mix reopen and render byte-exact from GPT Studio, with 288,000 stereo sample frames each. The isolated PCM tracks sum to the full mix within one quantization step. Tests verify all 18 consecutive note onsets, durations, relative pitches and velocities in the delayed subject, silent sections, no clipping, the timeline controls and exact embedding of four assets. Actual desktop Chrome, mobile and listening-by-ear checks remain pending.
