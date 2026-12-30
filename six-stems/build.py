from pathlib import Path
from html import escape
import json,base64
d=Path(__file__).resolve().parent
data=json.loads((d/'garden.json').read_text())
names=[v['name'] for v in data['generations'][0]['voices']]
rows=[]
for b in data['generations']:
 cells=[]
 for v in b['voices']:
  a=v['age']
  label='Rest' if a is None else f'Age {a}'+(' (newborn)' if a==0 else ' (seeding)' if a==5 else '')
  cells.append(f'<td class="a{a if a is not None else "rest"}"><span title="{label}" aria-label="{label}">{"—" if a is None else a}</span></td>')
 rows.append(f'<tr><th scope="row">{b["bar"]:02d}</th><td class="chord">{escape(b["chord"])}</td>'+''.join(cells)+'</tr>')
audio=base64.b64encode((d/'stems.wav').read_bytes()).decode()
html='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Six Stems / Seven Spaces</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#102a2d;color:#f5edd7;font:16px/1.55 system-ui,sans-serif}main{max-width:850px;margin:auto;padding:24px}
header{border:1px solid #829781;border-radius:24px;padding:25px;background:radial-gradient(ellipse at 95% 0,#7b613b 0,transparent 38%),#193c35}
.eyebrow{letter-spacing:.14em;text-transform:uppercase;font-size:.75rem;color:#f9c77e}h1{font:clamp(2.5rem,9vw,5rem)/.98 Georgia,serif;margin:.55rem 0}p{max-width:55ch}audio{width:100%;max-width:500px;display:block;margin:1rem 0}
a{color:#f9d693;margin-right:.7rem;font-weight:bold;display:inline-block}a:focus-visible{outline:3px solid #f9d693;outline-offset:4px}
.scroll{overflow-x:auto;max-width:100%;border:1px solid #708a7b;border-radius:14px}table{border-collapse:collapse;width:100%;min-width:620px;text-align:center}th,td{padding:7px 5px;border-bottom:1px solid #375653}thead{background:#244d45;position:sticky;top:0}td.chord{text-align:left}
td span{display:inline-grid;place-items:center;width:2.2rem;height:2.2rem;border-radius:50%;color:#0b2526;background:#99d697;font-weight:700}
.a0 span{background:#d8ef9c;border:2px solid #f8f4cb}.a1 span{background:#bce4aa}.a2 span{background:#99d6a5}.a3 span{background:#a0cfc5}.a4 span{background:#d8c287}.a5 span{background:#eead77}.arest span{background:#304546;color:#f5edd7;border:1px dashed #95a3a0}
caption{text-align:left;padding:14px;font-weight:bold}.legend{color:#dfd7b7}section{margin-top:25px}@media(max-width:500px){main{padding:12px}header{padding:17px}.scroll{font-size:.86rem}}
</style></head><body><main><header><div class="eyebrow">A rotating ensemble · 26 seconds</div><h1>Six stems<br>Seven spaces</h1><p>Six voices take their place in the garden. At the next measure, one falls quiet and another comes to life. Two slow revolutions, ending on D minor.</p>
<audio aria-label="Play complete miniature" controls preload="none" src="data:audio/wav;base64,'''+audio+'''"></audio><a download href="stems.wav">WAV</a><a download href="stems.gstudio">Editable score</a><a download href="stems.mid">MIDI</a></header>
<section aria-labelledby="map-heading"><h2 id="map-heading">The garden of sound</h2><p>Each row is one bar in 3/4. Six parts have at least one note in that bar, but they need not sound at exactly the same time.</p><p class="legend">0 = newborn · 5 = returning to seed · — = resting</p><div role="region" aria-label="Fourteen generation score map, horizontally scrollable" class="scroll" tabindex="0">
<table><caption>14 measures · 96 BPM · 7 instruments</caption><thead><tr><th scope="col">Bar</th><th scope="col">Chord</th>'''+''.join(f'<th scope="col">{escape(n)}</th>' for n in names)+'''</tr></thead><tbody>'''+''.join(rows)+'''</tbody></table></div></section><footer><p>Original synthesized instrumental composition. <a href="README.md">Source and verification notes</a></p></footer></main></body></html>'''
(d/'index.html').write_text(html)
print('Score map built.')
