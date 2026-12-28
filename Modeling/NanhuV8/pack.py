from pathlib import Path
import shutil,zipfile,csv
from PIL import Image
o=Path(__file__).parent;u=Path(__file__).resolve().parents[2]
scene=(u/'Assets/NanhuDistrict.unity').read_text(encoding='utf8')
ms=list((u/'Assets/District8').glob('*.asset.meta'))
assert len(ms)==385 and all(p.read_text().split('guid: ')[1].splitlines()[0] in scene for p in ms)
pics=['Site','Plan','Dorm','Rear','Cafe','Lab','Park','South']
labels=['全校','正俯视','智园正面','智园背面','智苑食堂','理学院楼群','大创园','南区']
for n in pics:
 p=u/('D8'+n+'.png')
 with Image.open(p) as im:im.verify()
 shutil.copy(p,o)
html="""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>南湖 · 建筑轮廓核查</title><style>body{margin:2vw auto;width:95%;background:#16262d;color:#edf0ed;font:16px/1.6 system-ui}button{font:inherit;background:#223c44;color:inherit;border:1px solid #536975;border-radius:6px;margin:3px;padding:8px 12px;cursor:pointer}button.on{background:#edc481;color:#152832}img{width:min(95vw,91vh);display:block;margin:1em auto}small,a{color:#fac777}main{display:flex;align-items:center;gap:2vw}aside{max-width:420px} @media(max-width:900px){main{display:block}}</style><main><a id=full target=_blank><img></a><aside><small>WHUT　/　NANHU　08</small><h2>南湖 · 建筑外轮廓检查</h2><nav></nav><p>橙色平面为高度待核。层带、遮阳构件和林木为示意。点图查看原尺寸，方向键切换。</p><a href="Audit.csv">占地核对表</a>　<a href="Details.csv">43 栋分级记录</a><p>© OpenStreetMap contributors · ODbL / Wanben Wu · CNBH / Contains modified Copernicus Sentinel data 2026</p></aside></main><script>let v=PICS,i=0;function go(n){i=(n+8)%8;document.querySelector('img').src=document.querySelector('#full').href='D8'+v[i]+'.png';document.querySelectorAll('button').forEach((b,k)=>b.classList.toggle('on',k==i))}LABELS.forEach((s,k)=>{let b=document.createElement('button');b.textContent=s;b.onclick=()=>go(k);document.querySelector('nav').append(b)});go(0);onkeydown=e=>{if(e.key=='ArrowRight')go(i+1);if(e.key=='ArrowLeft')go(i-1)}</script>""".replace('PICS',str(pics)).replace('LABELS',str(labels))
(o/'Inspect.html').write_text(html,encoding='utf8')
(o/'Notes.txt').write_text("""南湖校区 V8 · 外轮廓核查版
Unity 6000.3.31f1。打开 Assets/NanhuDistrict.unity，Nanhu → District 可切换校区和分区机位。本检查场景采用固定正交相机，关闭了原观察相机脚本。原图书馆版本 NanhuLibraryV7.unity 保留。本轮无内部施工。
Audit.csv 比较 95 处 GIS 原始占地与 Unity 场景零标高基础网格的平面边界。图书馆使用退台和首层楼板，体育馆和南门100、101用保留的底图轮廓，非其可见外观。误差仅代表格式转换，不能视作实地精度或现状完整性。44个高度未知对象继续以橙色平面和描边呈现。
Details.csv 的43栋仅更新外观表达。14 栋按未复核 OSM 层数显示等分层带，不主张实物层高或窗位。25 栋只显示屋面、墙面与边缘。大创园四栋咖啡色遮阳构件根据组团报道及照片近似，栋号对应、构件间距未核实。智苑食堂的2个出入口和1个外卖点依据 Entrances.geojson 定位，雨篷尺寸为显示示意。屋顶参考色取轮廓内缩3米后不少于3个卫星像元的中位数并与灰色混合，含树影和混合像元，不是装修原色。林木仅在森林多边形中示意分布，球场标线为符号，无现场尺寸依据。
资料 © OpenStreetMap contributors ODbL 1.0 https://www.openstreetmap.org/copyright ，CNBH 2020 Wanben Wu https://zenodo.org/records/7824061 ，Contains modified Copernicus Sentinel data 2026。项目其他资料见 Assets/Evidence.txt。大创园 https://news.hubeidaily.net/pc/632794.html 。智园1舍维修 https://www.hbbidcloud.cn/hubei/jyxx/004001/004001001/20260420/87404972-06dd-4674-8991-d9e6c29ae26c.html 。仅作事实参考，不附原始照片。""",encoding='utf8')
with zipfile.ZipFile(o/'NanhuDistrictV8.zip','w',8) as z:
 for k in ['Assets','Packages','ProjectSettings']:
  for p in (u/k).rglob('*'):
   if not p.is_file():continue
   n=p.relative_to(u).as_posix()
   if n.startswith(('Assets/LibraryInteriorV6','Assets/NanhuInterior.unity','Assets/FinishV7','Assets/NanhuFinish.unity','Assets/Detail7.bytes')):continue
   z.write(p,n)
 for p in o.iterdir():
  if p.suffix in ['.html','.txt','.csv','.png'] or p.name in ['campus8.py','validate.py']:z.write(p,'References/'+p.name)
 for p in [Path('BuildingDatabase.json'),*Path('Assets/Source/GIS').glob('*.geojson'),Path('Assets/Source/Satellite/WHUT_S2_20261007.tif'),Path('Assets/Source/Satellite/scene.json')]:z.write(p,'References/'+str(p))
with zipfile.ZipFile(o/'NanhuDistrictV8.zip') as z:
 assert z.testzip() is None
 print(len(z.namelist()),(o/'NanhuDistrictV8.zip').stat().st_size)

