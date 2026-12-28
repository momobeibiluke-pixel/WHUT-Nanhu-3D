from pathlib import Path
import csv,shutil,zipfile,json
u=Path(__file__).resolve().parents[2];o=Path('../NanhuV3')
ref='https://www.sohu.com/a/877004183_121123529'
sport='https://www.huixiaoer.com/view/hotel-86197463/tupian'
osm='https://www.openstreetmap.org/way/240494784'
items=[
('Cluster','博学楼群','新1至新4教学楼的方位依照 OSM，楼名按学校 GIS 交叉核对。',ref),
('Boxue','博学主楼','沿测绘底图曲线布置柱廊、玻璃窗和中间屏幕。主体遥感估高约18米，端塔按照片比例推算。',ref),
('East','博学东楼','入口架空造型和宽窄窗带按照片示意。主体估高约22米。',ref),
('West','博学西楼','分段立面、连续竖框和上部玻璃分格。主体估高约18米。',ref),
('North','博学北楼','中央玻璃竖带和门厅挑檐。主体估高约20米。近裁剪避开主楼，仅用于核查。',ref),
('SouthGate','文治街南门','100、101 号为两侧门楼的候选轮廓，结合双向道路和门楼实景推断。挑檐、玻璃、校名石为比例示意。',ref),
('Gate','雄楚北门','以 OSM 门点和校界方向定位。校名墙、岗亭参考实景及用户视频截图，文字用本机字体示意。',ref),
('Arena','南湖体育馆','卫星亮区估算圆形屋盖，外圈和柱廊依据实景简化。沿用约12米遥感估高，屋顶最高点未核实。',sport),
('Site','校园总览','95 处候选轮廓，橙色平面剩余44处。两座门楼另以估算模型显示。地面仍为平面。',osm)]
html="""<!doctype html><html lang=zh-CN><meta charset=utf-8><title>南湖 · 形体核查 03</title><style>body{background:#192630;color:#e9ede8;font:16px/1.65 system-ui;margin:4vw auto;width:92vw;max-width:1340px}h1{letter-spacing:.04em}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(360px,100%),1fr));gap:24px}article{background:#253746;border-radius:12px;overflow:hidden}section{padding:0 22px 24px}img{width:100%;display:block}a{color:#efc78c}p{color:#c0d1da}small{color:#e8b66e}</style><small>WHUT　/　NANHU　　03</small><h1>南湖校区 · 建筑核查</h1><p>点击图片查看 Unity 原尺寸渲染。照片只用于比对。尺寸及分格均待复核，灰色场外背景仅作展示。</p><main>"""
for n,t,d,a in items:
 shutil.copy(u/(n+'.png'),o)
 html+=f'<article><a href="{n}.png"><img src="{n}.png" alt="{t}"></a><section><h2>{t}</h2><p>{d}</p><a href="{a}">查看参考来源 ↗</a></section></article>'
(o/'Inspect.html').write_text(html+'</main><p>© OpenStreetMap contributors · ODbL 1.0　/　CNBH Wanben Wu · CC BY 4.0　/　Contains modified Copernicus Sentinel data 2026</p></html>',encoding='utf8')
notes="""南湖校区 | Unity V3
打开 Assets/NanhuCampus.unity。编辑器 Nanhu → Views 可切换五组视角。旧场景保留。未增加第一人称、未更新碰撞体，继续沿用观察相机。本次只做室外核查。外部地面展示板只在渲染期间使用。北楼预览以近裁剪避开主楼。
坐标与授权沿用 Assets/Evidence.txt、StudyNotes.txt 和 TerrainAttribution.txt。© OpenStreetMap contributors https://www.openstreetmap.org/copyright 。CNBH 2020 估算高度不可作实测，https://zenodo.org/records/7824061 。Contains modified Copernicus Sentinel data 2026。实景无再发布授权，未嵌入模型或交付包。校名文字通过本机字体显示，不是校名字标原稿。
建筑详情与实景入口
"""+'\n'.join(t+'　'+d+' '+a for n,t,d,a in items)+"""
中南建筑设计院项目页 https://csadi.com.cn/fwly/jzsj/ty/201502/t20150204_51717.html
体育中心报道 https://m.app.dawuhanapp.com/p/1520.html
四栋教学楼主体仍依照 OSM，翻转建筑朝向前必须复查。主楼曲线依底图，其他三栋按朝广场侧的工作假设布置主要立面，精确面向待实地核对。窗列、柱距、出挑、材料、门楼高、岗亭位置及屋盖剖面全为图像比例估算。侧背立面保留白模。未以照片猜测内部布局或层高。
南门两侧的轮廓宽约17米，假定为屋檐外轮廓，照片高宽比约0.78，仅用于视觉。南北门附属物未实测，北门点为 NH-GATE-XC，不另计建筑。体育馆以局部坐标逆转13.5度后在 Sentinel-2 2026-10-07 校园裁片中筛选均值大于200的亮区，等面积半径约46米，中心(-148,-389)仅为旋转后的估计。原体育馆外轮廓与门楼原平面均禁用渲染而保留网格。外圈连廊以照片可见段做近似，未还原全线。体育馆总高估算误差可能很大。
"""
(o/'Notes.txt').write_text(notes,encoding='utf8');shutil.copy(o/'Notes.txt',u/'Assets/CampusNotes.txt')
rr=list(csv.reader(open('../NanhuV2/BuildingsV2.csv',encoding='utf-8-sig')))
for r in rr:
 if r[0] in ('100','101'):r[2]='南门'+('西' if r[0]=='100' else '东')+'侧候选';r[9:11]=['PhotoEstimate','假定轮廓为屋盖，按实景比例示意，未核实']
with open(o/'BuildingsV3.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rr)
assert len(rr)==96
sc=(u/'Assets/NanhuCampus.unity').read_text(encoding='utf8')
for p in (u/'Assets/V3').glob('*.asset.meta'):
 assert p.read_text().split('guid: ')[1].splitlines()[0] in sc
with zipfile.ZipFile(o/'NanhuV3.zip','w',8) as z:
 for k in ['Assets','Packages','ProjectSettings']:
  for p in (u/k).rglob('*'):
   if p.is_file():z.write(p,p.relative_to(u))
 for p in list(o.glob('*.png'))+[o/'Inspect.html',o/'Notes.txt',o/'BuildingsV3.csv',o/'campus.py',Path('BuildingDatabase.json'),Path('Assets/Source/Satellite/WHUT_S2_20261007.tif'),Path('Assets/Source/Satellite/scene.json'),Path('../NanhuWhite/CNBH_Nanhu.tif')]:z.write(p,'References/'+p.name)
with zipfile.ZipFile(o/'NanhuV3.zip') as z:
 assert z.testzip() is None
 print(len(z.namelist()),(o/'NanhuV3.zip').stat().st_size,len(list((u/'Assets/V3').glob('*.asset.meta'))))

