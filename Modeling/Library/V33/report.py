from pathlib import Path
import csv,json,re
from PIL import Image
R=Path('Reviews/2026-12-28/Library-V33')
rows=list(csv.DictReader((R/'checklist.csv').open(encoding='utf-8-sig')))
assert len(rows)==80 and all(r['状态']!='待执行' and (R/r['本轮证据']).exists() for r in rows)
shots={}
delta=0
for s in 'ABCD':
 d=R/s
 a=json.loads((d/'results.json').read_text())
 m,n=map(int,re.search(r'(\d+) => (\d+)',a['Import33'][0]).groups())
 delta+=n-m
 shots[s]=[]
 for p in sorted(d.glob('after-*.jpg')):
  k=p.stem[6:];shots[s].append(k)
  with Image.open(p) as x,Image.open(d/('before-'+k+'.jpg')) as y:
   assert x.size==y.size
   x.verify();y.verify()
 for f in d.glob('*.md'):
  for link in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf8')):
   assert (d/link).exists(),link
assert delta==42970 and sum(map(len,shots.values()))==60
print('80 rows, 60 pairs, triangles',delta)
(R/'index.html').write_text("""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>南湖图书馆 · V33</title><style>
body{background:#101b25;color:#f6f1e7;font:16px system-ui;margin:3vw auto;width:min(94%,1640px)}button,select,a{background:#243744;color:white;border:0;padding:10px;margin:3px;font:inherit;border-radius:5px}a{color:#95ead8}section{position:relative;margin:18px 0}img{display:block;width:100%}#top{position:absolute;inset:0;clip-path:inset(0 0 0 50%)}input{width:100%;accent-color:#7dd8c7}small{float:right}p{color:#c6d8df}#line{position:absolute;top:0;bottom:0;width:2px;background:white;left:50%}</style>
<h2>南湖图书馆　V33 / 60 组同机位核查</h2>
<select id="stage"><option>A 东西首层</option><option>B 南入口</option><option>C 北台基</option><option>D 室内及庭院</option></select>
<button onclick="step(-1)">上一组</button><select id="pose"></select><button onclick="step(1)">下一组</button> <a href="checklist.csv">80 条核查记录</a>
<p>左侧为上一阶段，右侧为本阶段。拖动滑块比对，点击画面切换整张。<small id="counter"></small></p>
<section id="pair"><img id="old" alt="前"><img id="top" alt="后"><div id="line"></div></section>
<input type="range" id="bar" aria-label="对照分界" value="50"><script>
const data="""+json.dumps(shots)+""",get=id=>document.getElementById(id),st=get('stage'),po=get('pose'),bar=get('bar');
function reset(){po.replaceChildren(...data[st.value[0]].map(k=>new Option(k,k)));show()}
function show(){let s=st.value[0],k=po.value;get('old').src=s+'/before-'+k+'.jpg';get('top').src=s+'/after-'+k+'.jpg';get('counter').textContent=(po.selectedIndex+1)+' / '+po.length}
function step(i){po.selectedIndex=(po.selectedIndex+i+po.length)%po.length;show()}
function move(){get('top').style.clipPath='inset(0 0 0 '+bar.value+'%)';get('line').style.left=bar.value+'%'}
bar.oninput=move;get('pair').onclick=()=>{bar.value=bar.value==0?100:0;move()};st.onchange=reset;po.onchange=show;reset()
</script></html>""",encoding='utf8')
