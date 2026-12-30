# Six Stems / Seven Spaces

A tiny original instrumental miniature: every measure carries precisely six of seven voices, but not the same six. The old voice falls silent, the previously silent voice sprouts again, and each of the five surviving voices gets one generation older. This formal constraint is inspired by a rotating garden; the harmony and phrasing are independently composed.

- D minor with F major colors, 96 BPM, 3/4, fourteen bars (26.25 seconds).
- Seven custom synthesized parts: Root, Wood, Reed, Glass, Pizzicato, Petal, Dew. No samples or pre-existing music.
- Age changes articulation and intensity, not the pitch; the two seven-bar rotations travel through different chords before settling on D minor.
- The score is fully editable in GPT Studio. MIDI and stereo PCM are provided.

Open index.html offline for the score map and WAV. The circles are labelled by generation age (0 = newborn, 5 = returning to seed, dash = rest). The age matrix describes **parts with at least one note in that bar**, not six simultaneous notes at every instant. All audio is click-to-play. No live listening or phone-browser playback has been verified.

To rebuild with GPT Studio's pinned source available on PYTHONPATH:
```sh
python score.py
python verify.py
python build.py
```
The verifier reads MIDI independently, checks all 14 named markers, pitches, timings and velocities against the native timing data, verifies the active parts and replacement rule, and checks the final WAV.
