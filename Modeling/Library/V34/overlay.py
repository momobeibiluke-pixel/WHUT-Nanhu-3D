from pathlib import Path
import csv
d=Path('Reviews/2026-12-29/Library-V34/A')
rows=list(csv.DictReader((d.parents[2]/'2026-12-28/Library-V33/B/controls.csv').open(encoding='utf-8-sig')))
svg=''
for r in rows:
 x,y,u,v=[float(r[k]) for k in ['photo u','photo v','after u','after v']]
 svg+=f'<path stroke="#ffd841" stroke-width="3" d="M{x} {y}L{u} {v}"/><circle cx="{x}" cy="{y}" r="9" stroke="#ff866c" stroke-width="4" fill="none"/><circle cx="{u}" cy="{v}" r="5" fill="#26ffe6"/>'
p=d/'index.html'
p.write_text(p.read_text(encoding='utf8')+"""<h3>灰模叠图　/　实景透明度</h3><input id=alpha type=range value=45 oninput="document.querySelectorAll('.photo').forEach(x=>x.style.opacity=this.value/100)">
<div style="grid-template-columns:1fr 1fr">"""+''.join(f'<section><img src="preClay-public{k}.jpg"><img class="photo" style="position:absolute;inset:0;opacity:.45" src="../../../../References/Nanhu/refs/{k}.jpg"></section>' for k in ['03','05'])+f"""</div><h3>010 正面控制点　/　橙色实景，青色模型</h3><svg viewBox="0 0 1700 1211" width="100%"><image href="postClay-fit.jpg" width="1700" height="1211"/>{svg}</svg>""",encoding='utf8')
