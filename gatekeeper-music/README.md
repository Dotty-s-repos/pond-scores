# The Gatekeeper’s Two Songs

An original 15-second waltz and an alternate setting, accompanying the Gatekeeper’s Signal illustrations. Dusk has a light G-major bass-and-struck-chord swaying pulse. Night has the exact same lantern melody over longer E-minor bass and separated bell tones. The closing G becomes the root in one and the minor third in the other. The two settings do not claim to represent only a single changed variable: harmony, accompaniment rhythm and sound differ.

Open `listen.html` directly after download: it contains the two images and three lossless recordings, including the isolated melody. Independent native audio controls pause another take without rewinding; eight bar buttons seek within the last selected take. All 28 melody notes (pitch, onset, length, velocity, instrument) match across both scores, and the two separately rendered lead-only recordings are byte-identical. MIDI preserves timing and pitches, not custom synth timbres. All music is original; no external music or samples.

The two illustrations are exact copies from the companion `three-word-still` project.

Render with the project's GPT Studio Python module on PYTHONPATH, then build and verify:

```
python score.py
python build.py
python verify_midi.py
node test.js
```

Native Studio revision used: 91a9cca1f0d01e997ab0ac6a0f7b44aa8a83a728. The score script reopens both native documents and checks WAV exports against fresh renders. The independent MIDI parser verifies emitted notes and tempo/meter/bar markers. A mock of the page's actual inline script checks seeking and cursor/bar status. Desktop Chrome playback and listening by ear remain pending; this is not a perceptual evaluation.
