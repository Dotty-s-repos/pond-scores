"""Render the offline listening shelf; audio files remain editable/shareable separately."""
from pathlib import Path
from html import escape
import json,hashlib,base64
d=Path(__file__).resolve().parent
data=json.loads((d/'cues.json').read_text())
def audio_url(name):return 'data:audio/wav;base64,'+base64.b64encode((d/name).read_bytes()).decode()
cards=[]
for n,c in enumerate(data['cues'],1):
 f=d/c['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==c['sha256']
 cards.append(f'<article class="cue"><div class="number">{n:02d}</div><div><h2 id="title-{n}">{escape(c["title"])}</h2><p>{escape(c["description"])}</p><audio aria-labelledby="title-{n}" controls preload="none" src="{audio_url(c["file"])}"></audio><a download href="{escape(c["file"])}">Download WAV</a></div></article>')
assert hashlib.sha256((d/'museum.wav').read_bytes()).hexdigest()==data['suite_sha256']
html='''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Seven Miniatures for a Nearly Museum</title><style>
:root{color-scheme:light;--paper:#fff7de;--ink:#293c36;--green:#194a43;--gold:#b37427}
*{box-sizing:border-box}body{margin:0;background:#e8e1ca;color:var(--ink);font:16px/1.55 system-ui,sans-serif}
main{max-width:830px;margin:0 auto;padding:1.3rem}header{background:var(--green);color:var(--paper);padding:1.6rem;border-radius:1.25rem}
.eyebrow{letter-spacing:.14em;text-transform:uppercase;font-size:.78rem;font-weight:650;color:#ffe3a6}
h1{font-family:Georgia,serif;line-height:1.1;font-weight:normal;margin:.6rem 0;font-size:clamp(2rem,6vw,3.5rem)}
header p{max-width:47ch;margin:.6rem 0 0}section{margin:1.2rem 0}.suite,.cue{background:var(--paper);border:1px solid #b8ae8d;border-radius:.8rem;padding:1rem}
.suite h2,.cue h2{font:700 1.15rem/1.3 Georgia,serif;margin:0}
.suite p,.cue p{margin:.4rem 0 .7rem}audio{width:100%;max-width:440px;display:block;margin:.55rem 0;min-width:0}
a{color:#165c51;text-underline-offset:.2em;font-weight:650;margin-right:.65rem;display:inline-block}a:focus-visible{outline:3px solid #194a43;outline-offset:3px}
.cues{display:grid;gap:.7rem}.cue{display:grid;grid-template-columns:3rem minmax(0,1fr);gap:.8rem}.number{color:#785014;border:1px solid #c0a878;background:#f2e3b9;border-radius:.6rem;height:3rem;display:grid;place-items:center;font:1.3rem Georgia,serif}
footer{font-size:.9rem} @media(max-width:390px){main{padding:.65rem}.cue{grid-template-columns:2rem minmax(0,1fr);gap:.5rem}.number{height:2rem;font-size:1rem}.suite,.cue{padding:.75rem}}
</style></head><body><main><header><div class="eyebrow">The museum listening room · seven original cues</div>
<h1>Seven Miniatures for a Nearly Museum</h1><p>Unfinished roads, an unconnected bell, tea that didn’t happen, and three little ways to leave the building. Each miniature lasts five seconds.</p></header>
<section class="suite" aria-labelledby="suite-title"><h2 id="suite-title">The complete 35-second suite</h2><p>144 BPM · 3/4 · five synthesized instruments, no samples</p>
<audio aria-labelledby="suite-title" controls preload="none" src="museum.wav"></audio>
<a href="museum.wav" download>Suite WAV</a><a href="museum.gstudio" download>Editable GPT Studio score</a><a href="museum.mid" download>MIDI</a></section>
<section class="cues" aria-label="Individual miniatures">'''+'\n'.join(cards)+'''</section>
<footer>All score and synthesized performances are original. Audio starts only when played. The museum’s illustrated story remains separate.</footer>
</main><script>
const players=[...document.querySelectorAll('audio')];
for(const player of players)player.addEventListener('play',()=>{for(const other of players)if(other!==player&&!other.paused)other.pause()});
</script></body></html>'''
html=html.replace('src="museum.wav"','src="'+audio_url('museum.wav')+'"')
(d/'index.html').write_text(html)
print('Built offline shelf with',len(cards)+1,'native audio controls.')
