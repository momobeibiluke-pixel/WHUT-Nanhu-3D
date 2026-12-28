from pathlib import Path
import shutil,zipfile,json
from PIL import Image
u=Path(__file__).resolve().parents[2]
o=Path(__file__).resolve().parent
src='https://www.gooood.cn/library-of-south-lake-campus-of-wuhan-university-of-technology-china-by-architectural-design-and-research-institute-of-scut.htm'
items=[('Corner','东南转角','从斜角检查窗洞深度、退台和两面交接。'),('South','南立面','以南立面图及主入口照片为依据，南侧连续柱列保留独立进深。'),('North','北立面','依据北立面图分别布置门厅、馆名字墙和高窗。'),('East','东立面','木色金属屏与白色外框分开建模，镂空纹样是抽象示意。'),('West','西立面','东西侧参考同类构造，局部开窗差异待复核。'),('Entry','南门近景','入口梁架、灯柱、阶梯与立字。字体以本机楷体示意。'),('Roof','屋顶','屋顶绿化带、核心筒与中庭，植物为示意。'),('Court','内庭','庭院内壁、采光顶网格。下部阅览空间未建。')]
for n,t,d in items:
 p=u/('V4'+n+'.png')
 with Image.open(p) as im:assert im.size==(2800,2200);im.verify()
 shutil.copy(p,o)
html="""<!doctype html><html lang=zh-CN><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>心至楼 · 八面核查</title><style>body{margin:2vh auto;width:94vw;background:#15232e;color:#eef4f3;font:16px/1.6 system-ui}main{display:flex;gap:3vw;align-items:center}aside{flex:1}img{display:block;width:min(65vw,109vh);height:auto;border-radius:10px}button{border:1px solid #58707e;background:transparent;color:inherit;border-radius:7px;padding:10px;margin:4px;cursor:pointer;font-size:15px}button.on{background:#ede0c0;color:#213342}small,a{color:#dabe89}p{color:#c4d2dd}h1{font-size:26px} @media(max-width:850px){main{display:block}img{width:100%}}</style><main><a id=full target=_blank><img id=photo></a><aside><small>WHUT / NANHU　　04</small><h1>南湖图书馆 · 心至楼</h1><nav id=nav></nav><h2 id=title></h2><p id=desc></p><p>按 ← → 切换，点击图像查看原图。<br>Unity 形体核查版，部分尺寸为估算。</p><a href="SOURCE">设计图及实景出处 ↗</a></aside></main><script>const items=DATA,el=id=>document.getElementById(id);let i=0;function go(j){i=(j+8)%8;let [n,t,d]=items[i];el('photo').src=el('full').href='V4'+n+'.png';el('title').textContent='0'+(i+1)+' / '+t;el('desc').textContent=d;[...el('nav').children].forEach((b,k)=>b.className=k==i?'on':'')}items.forEach(([n,t],k)=>{let b=document.createElement('button');b.textContent=t;b.onclick=()=>go(k);el('nav').append(b)});window.onkeydown=e=>{if(e.key=='ArrowLeft')go(i-1);if(e.key=='ArrowRight')go(i+1)};go(0)</script></html>""".replace('SOURCE',src).replace('DATA',json.dumps(items,ensure_ascii=False))
(o/'Inspect.html').write_text(html,encoding='utf8')
s="""NH-R20963987 南湖图书馆 · 心至楼 | V4
Unity 6000.3.31f1。打开 Assets/NanhuLibrary.unity，编辑器 Nanhu → Library 里有南、北、东、西和中庭视角。旧场景 NanhuCampus.unity 保留。新增构件按 Reported → 图书馆 → Library V4 管理，老退台沿用，旧版楼体子节点关闭。
外观依据华南理工大学建筑设计研究院公开项目，南北立面图42/43、剖面44、上层平面36–41及实景。仅查阅，未将原图作为贴图或收入压缩包。"""+src+"""
平面由 OSM 主体矩形简化，中心 X44.43 Z92.47，旋转13.5度，约84.76×72.43米。© OpenStreetMap contributors, ODbL 1.0 https://www.openstreetmap.org/relation/20963987 。设计相对标高 0、6、11.4 至 54.6 每4.8米、顶端59.4米。高度与旧资料分歧见 StudyNotes.txt。图形水平进深、窗列位置、构件厚度、核心筒和玻璃顶范围、台阶分段、植物位置均为建模估算，不能用于测绘。东西立面共用相似构造，镂空网格未复刻校史篆字。南侧立字用系统字体近似。屋面、内庭和退台以外观为主，室内和地下室未建。无第一人称或新版碰撞验收，未做 Web 构建。
"""+'\n'.join(t+'　'+d for n,t,d in items)
(o/'Notes.txt').write_text(s,encoding='utf8')
shutil.copy(o/'Notes.txt',u/'Assets/LibraryNotes.txt')
scene=(u/'Assets/NanhuLibrary.unity').read_text(encoding='utf8')
ms=list((u/'Assets/LibraryV4').glob('*.asset.meta'))
for p in ms:assert p.read_text().split('guid: ')[1].splitlines()[0] in scene
with zipfile.ZipFile(o/'NanhuLibraryV4.zip','w',8) as z:
 for k in ['Assets','Packages','ProjectSettings']:
  for p in (u/k).rglob('*'):
   if p.is_file():z.write(p,p.relative_to(u))
 for p in list(o.glob('V4*.png'))+[o/'Notes.txt',o/'Inspect.html',o/'library.py',o/'garden.py',Path('BuildingDatabase.json')]:z.write(p,'References/'+p.name)
with zipfile.ZipFile(o/'NanhuLibraryV4.zip') as z:
 assert z.testzip()==None
 print(len(ms),len(z.namelist()),(o/'NanhuLibraryV4.zip').stat().st_size)

