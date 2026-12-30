# Seven Miniatures for a Nearly Museum

A companion score to The Museum of Things That Nearly Happened. Four room miniatures and three alternative ending miniatures, each five seconds, form a 35-second suite in 3/4 at 144 BPM. The opening is deliberately bustling, the map plucks, the bell calls, the cup floats, and the endings have different textures. The recurring two-note question changes register, meter placement and timbre. All melodies and synthesizer patches are original. No external samples or recordings.

Open **index.html** in the extracted folder for the complete suite and individually selectable cues. The self-contained listening page embeds the complete audio and all seven cues, with separate download links to the files in the extracted folder. It is offline and uses ordinary browser audio controls; playing one cue pauses the others. No autoplay, network requests, or dependency on the illustrated story. WAVs are stereo 16-bit PCM at 24 kHz. Seven individual WAVs join sample-exactly into the full suite. Native editable score and MIDI included; the MIDI retains time, pitch and velocity but not custom timbre.

## Reproduce

GPT Studio revision 91a9cca1f0d01e997ab0ac6a0f7b44aa8a83a728 on PYTHONPATH:
```
python score.py
python verify.py
python build.py
node test.js
```
Native reopen/render byte identity, MIDI notes, WAV headers/payloads, final silence, levels and inline playback logic checked. Actual browser playback and listening by ear are not verified. The earlier illustrated museum is unchanged.
