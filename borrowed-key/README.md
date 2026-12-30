# The Bell and the Borrowed Key

Original 16-second, eight-bar duet in D minor, 120 BPM, 4/4. Two ticket-office musicians meet at closing. A little wooden bell plays an ascending-and-turning melody, a soft reed answers lower, and warm bass marks the floor. In the second take, the bell and reed trade musical roles in bars 5–8. The original tune, reply, bass, tempos, and note velocities do not change; only the assignment to the two instruments changes. Their stereo positions stay with the instruments.

Open `listen.html` offline; it embeds both lossless stereo takes, exposes native audio controls without autoplay, and shows the two pitch/time diagrams. A shared bar jump moves both playheads, so comparing the moment of exchange is easy. Downloadable native GPT Studio files, MIDI, WAVs and isolated shared bass are included. No external music or samples; all compositions are original. MIDI retains pitch/timing/velocity but does not retain custom synth patches.

## Reproduce

GPT Studio revision 91a9cca1f0d01e997ab0ac6a0f7b44aa8a83a728, on PYTHONPATH:

```
python score.py
python verify_midi.py
python build.py
node test.js
```

Both native files reopen and re-render byte-identically. Mixes share the first 192,000 stereo frames (eight seconds), and their complete bass-only render matches byte-for-byte. The multiset of 80 note events is identical in each. Independent MIDI parsing checks every note and bar marker. Both full mixes are unclipped, with silent tails. All 22,516 inline mock/structure checks pass, including synchronized seeks and delayed seek events. Desktop Chrome playback, perceived timbre, and listening by ear are not verified; no phone or screen-reader certification.
