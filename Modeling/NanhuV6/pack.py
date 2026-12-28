from pathlib import Path
import re,shutil,zipfile
from PIL import Image
u=Path(__file__).resolve().parents[2];o=Path(__file__).parent
a=u/'Assets';sc=(a/'NanhuLibraryDetail.unity').read_text(encoding='utf8')
ms=list((a/'LibraryDetail').glob('*.asset.meta'))
assert len(ms)==74 and all(m.read_text().split('guid: ')[1].splitlines()[0] in sc for m in ms)
views=['Hall','Door','Stair','Spiral','Desk','Gallery','Section','Front','Upper','Whole']
labels='中庭 门扇 折返梯 旋梯 阅览区 回廊 剖面 南入口 采光顶 外观'.split()
for n in views:
 p=u/('V6'+n+'.png')
 with Image.open(p) as im:assert im.size==(2800,2200);im.verify()
 shutil.copy(p,o)
link='https://www.gooood.cn/library-of-south-lake-campus-of-wuhan-university-of-technology-china-by-architectural-design-and-research-institute-of-scut.htm'
s="""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>南湖图书馆 · 室内核查</title><style>body{background:#142728;color:#f6f2e8;max-width:1150px;margin:auto;padding:2vw;font:16px/1.6 system-ui}a{color:#cfba90}button{cursor:pointer;border:1px solid #69827b;background:transparent;border-radius:5px;color:inherit;padding:9px 13px;margin:3px}.on{background:#e6d6b1;color:#142728}img{width:min(92vw,90vh);display:block;margin:18px auto}p{color:#b4c5be}</style><small>WHUT / NANHU　06</small><h2>心至楼 · 图纸与空间核查</h2><nav></nav><a id=full target=_blank><img id=photo></a><p>方向键切换，点击图片打开原图。Unity 建模示意，楼梯尺寸、门扇数量和家具布置待核。<a href="URL">设计资料</a></p><script>let list=VIEWS,names=LABELS,i=0;function go(n){i=(n+10)%10;document.querySelector('img').src=document.querySelector('#full').href='V6'+list[i]+'.png';document.querySelectorAll('button').forEach((b,j)=>b.className=i==j?'on':'')}names.forEach((name,j)=>{let b=document.createElement('button');b.textContent=name;b.onclick=()=>go(j);document.querySelector('nav').append(b)});window.onkeydown=e=>{if(e.key=='ArrowRight')go(i+1);if(e.key=='ArrowLeft')go(i-1)};go(0)</script>""".replace('URL',link).replace('VIEWS',str(views)).replace('LABELS',str(labels))
(o/'Inspect.html').write_text(s,encoding='utf8')
note="""南湖图书馆 · 第六版
Unity 6000.3.31f1 打开 Assets/NanhuLibraryDetail.unity。第五版为 NanhuAtrium.unity。选中 Scene 视图，Nanhu → Interior 选择 01 到 04 检查门、折返梯、旋梯和中庭。Reported 下 Interior V6 可分组显隐。门为静态，未设置行走、开门或碰撞验收。
华南理工大学建筑设计研究院项目资料，谷德设计网
"""+link+"""
32–36号图核对首层、楼板开洞、四角梯间、中庭对角折返梯和两侧旋梯。41–44号核对屋面、外立面与剖面，照片和剖透视辅助解读。仅参考，不含摄影和原图。OSM 原点及授权见 Assets/Evidence.txt。© OpenStreetMap contributors，ODbL 1.0 https://www.openstreetmap.org/copyright
平面开间随 OSM 壳体拟合，保留既有平面定位。中庭下段开口约39.4×27米，六层采光顶约45×27米，为读图近似。标高依据设计剖面，平台 +1.5 / +3 / +4.5 米。中央折返梯示意连接二至六层，侧旋梯二至五层，四处核心梯首层至十一层。非所有层均有平面图，连接范围、未标出层的楼板形态、平台与踏步尺寸和数量为推定。入口玻璃门、拉手、梁头、垂幔、栏杆及家具均为外观近似；玻璃材质、灯光为展示设置。未还原所有室内隔间、地下室、五金与精确纹样。剖面为实时裁切视图。仅验证当前 Unity 编辑器下渲染，未构建 Web。
"""
(o/'Notes.txt').write_text(note,encoding='utf8')
with zipfile.ZipFile(o/'NanhuLibraryV6.zip','w',8) as z:
 for k in ['Assets','Packages','ProjectSettings']:
  for p in (u/k).rglob('*'):
   if not p.is_file():continue
   n=p.relative_to(u).as_posix()
   if n.startswith(('Assets/LibraryInteriorV6','Assets/NanhuInterior.unity')):continue
   z.write(p,n)
 for p in list(o.glob('V6*.png'))+[o/n for n in ['Inspect.html','Notes.txt','build.py','library.py','atrium.py','BuildingDatabase.json']]:z.write(p,'References/'+p.name)
with zipfile.ZipFile(o/'NanhuLibraryV6.zip') as z:
 assert not z.testzip()
 print('files',len(z.namelist()),'bytes',(o/'NanhuLibraryV6.zip').stat().st_size)

