from extract import *
from html import escape
def path(g):
 if g.geom_type=='Polygon':return ''.join(path(l)+'Z' for l in [g.exterior,*g.interiors])
 if g.geom_type in ('LinearRing','LineString'):return 'M'+' '.join(f'{x:.2f},{-y:.2f}' for x,y in g.coords)
 if hasattr(g,'geoms'):return ''.join(path(a) for a in g.geoms)
 return ''
out=['''<!DOCTYPE html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>南湖校区 · 数据核查</title><style>
*{box-sizing:border-box}body{margin:0;background:#edf2f3;color:#14354a;font:15px/1.6 "Microsoft YaHei",sans-serif}header{display:flex;justify-content:space-between;align-items:center;background:#11374b;color:white;padding:16px 3%}strong{font-size:20px}main{display:grid;grid-template-columns:1fr 380px;height:calc(100vh - 66px)}aside{background:white;padding:22px;overflow:auto}svg{width:100%;height:100%;display:block}section{min-height:0;display:grid;grid-template-rows:1fr auto}footer{padding:10px;text-align:center;font-size:13px}a{color:#007872}input,button{font:inherit;padding:8px;border-radius:6px;border:1px solid #bdd1db;color:inherit;background:white;cursor:pointer}input{width:100%;margin:8px 0}.list{max-height:33vh;overflow:auto}.list button{display:block;width:100%;text-align:left;border:0}button:hover,.pick{background:#deefec!important}.building{cursor:pointer;stroke:#12374a;stroke-width:1}.building:hover,.sel{stroke:#ce264e;stroke-width:4;fill:#ffb7bd}h2{margin:12px 0 0}p{margin:6px 0}small{color:#557380}#detail{border-top:1px solid #cbdde2;padding-top:8px;margin-top:12px}@media(max-width:780px){main{display:block}svg{height:65vh}header{display:block}}</style>
<header><strong>武汉理工大学　/　南湖校区</strong><span>地理数据核查　·　95 个界内候选</span></header><main><section><svg viewBox="-790 -820 1580 1670" fill-rule="evenodd"><g>''']
for k,c,s,w in [('Boundary','white','#14354a',3),('Green','#c7dfc9','#91b498',1),('Water','#76c8e6','#3489ab',2),('Plazas','#f7e5b4','#dfc893',1),('Sports','#e9dfcd','#ccad8e',1),('Roads','none','#c2cdd1',5),('Paths','none','#b39571',2)]:
 for f in layers[k]:out.append(f'<path d="{path(local(shape(f["geometry"])))}" fill="{c}" stroke="{s}" stroke-width="{w}"/>')
for r in db:
 c='#a9a4bb' if r['Scope']!='界内候选' else '#cc712a' if not r['OriginalName'] else '#008477' if 'GIS' in r['ReferenceSources'] else '#254663'
 n=r['MapNo'];g=path(shape(r['FootprintXZ_m']))
 out.append(f'<path class="building" id="f{n}" onclick="show({n})" d="{g}" fill="{c}"><title>{n} {escape(r["BuildingName"])}</title></path>')
out.append('''</g></svg><footer>绿蓝 · 名称交叉核对　深蓝 · OSM 有名　橙 · 待核名　灰紫 · 非主体或贴边<br>© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>　ODbL 1.0　/　内部检查，边界未确权</footer></section>
<aside><strong>建筑索引</strong><input type="search" placeholder="名称、旧称、编号或 ID"><div><button onclick="filter(0)">全部 101</button> <button onclick="filter(1)">界内 95</button> <button onclick="filter(2)">缺名 36</button> <button onclick="filter(3)">优先 7</button></div><div class="list"></div><div id="detail"></div><button onclick="zoom()">查看局部</button> <button onclick="full()">全图</button></aside></main>
<script>const rows='''+json.dumps(rows,ensure_ascii=False).replace('<','\\u003c')+''';
const q=s=>document.querySelector(s),svg=q("svg");let start=svg.getAttribute('viewBox');let mode=0,id=43;
function full(){svg.setAttribute("viewBox",start)}
function zoom(){let b=q("#f"+id).getBBox(),r=Math.max(135,b.width,b.height);svg.setAttribute("viewBox",[b.x+b.width/2-r,b.y+b.height/2-r,r*2,r*2].join(" "))}
function show(n){id=n;let r=rows[n-1];q('.sel')?.classList.remove('sel');q("#f"+n).classList.add('sel');q('.pick')?.classList.remove('pick');q('#b'+n)?.classList.add('pick');let d=q('#detail');d.replaceChildren();for(let [tag,text] of [['h2',n+'  '+r.BuildingName],['small',r.BuildingID+' · '+r.Scope+' · '+r.Priority],['p','原名　'+(r.OriginalName||'无名称记录')],['p',r.BuildingType+'　轮廓 '+r.Area_m2+' m²'],['p','层数 '+(r.FloorCount||'未知')+' '+r.FloorSource+'　高度未知'],['p','X '+r.Position.x+'　Z '+r.Position.z+' m'],['p',r.AccuracyLevel]]){let e=document.createElement(tag);e.textContent=text;d.append(e)}let a=document.createElement('a');a.href=r.ReferenceSources[0];a.textContent='查看 OSM 原始对象 ↗';a.target='_blank';d.append(a);if(svg.getAttribute('viewBox')!==start)zoom()}
function filter(m){mode=m;let l=q('.list');l.replaceChildren();let t=q('input').value.trim().toLowerCase();for(let r of rows){if(![true,r.Scope=='界内候选',r.Scope=='界内候选'&&!r.OriginalName,r.Priority=='P1'][mode]||![r.BuildingName,r.BuildingID,r.OriginalName,String(r.MapNo)].some(x=>x.toLowerCase().includes(t)))continue;let b=document.createElement('button');b.textContent=r.MapNo+'　'+r.BuildingName;b.id='b'+r.MapNo;b.onclick=()=>show(r.MapNo);l.append(b)}if(l.firstChild)l.firstChild.click()}
q('input').oninput=()=>filter(mode);filter(0);show(43);let bounds=q('svg g').getBBox();startView();function startView(){let v=[bounds.x-40,bounds.y-40,bounds.width+80,bounds.height+80].join(' ');start=v;full()}
</script></html>''')
Path('Inspect.html').write_text(''.join(out),encoding='utf8')
