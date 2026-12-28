from pathlib import Path
import json,sys,hashlib
from PIL import Image,ImageStat
root=Path(__file__).resolve().parents[1]/'Reviews'/sys.argv[1]
rows=json.loads((root/'buildings.json').read_text(encoding='utf8'))
views=['01-front','02-back','03-west','04-east','05-oblique','06-aerial']
names=['正面','背面','左侧','右侧','斜视','鸟瞰']
text=['# 南湖校区建筑核对图 · '+sys.argv[1],'','[全校鸟瞰](Campus/01-campus.jpg) · [正投影总图](Campus/02-plan.jpg) · [项目进度](../../PROGRESS.md)','',
'![全校鸟瞰](Campus/01-campus.jpg)','',
'以建筑正面为观察起点。图书馆和博学主楼以南入口为正面，其他对象按校园局部坐标统一取景，雄楚门按门楼方向取景。未逐栋确认实际入口朝向。单体独立显示，便于排查遮挡。图中比例、颜色、透明度和亮度仅用于建模核对。','',
'## 已有立体模型','','| 场景对象 | '+' | '.join(names)+' |','|---|'+'---|'*6]
files=[root/'Campus'/n for n in ['01-campus.jpg','02-plan.jpg']]
for key,folder,h in sorted(rows,key=lambda r:(r[1] not in ('Library','Boxue'),r[0])):
 if not folder:continue
 if folder=='Boxue':key='NH-W240370956 博学主楼（原场景名称中的高度已过时）'
 text.append('| '+key+' | '+' | '.join(f'[{name}]({folder}/{v}.jpg)' for v,name in zip(views,names))+' |')
 files.extend(root/folder/(v+'.jpg') for v in views)
text+=['','## 仅平面轮廓','','下列对象未建立可核实的三维体量，保留在总图中，不以立面图表示。','']+['- '+key for key,folder,h in rows if not folder]
assert set(files)==set(root.glob('*/*.jpg'))
checks=[]
for p in files:
 with Image.open(p) as im:
  im.load();assert im.size==((3600,3600) if p.parent.name=='Campus' else (3200,1800) if p.parent.name in ('Boxue','Library') else (1920,1080)),p
  im.thumbnail((180,180))
  assert max(ImageStat.Stat(im).stddev)>1.5,p
 checks.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix())
(root/'README.md').write_text('\n'.join(text)+'\n',encoding='utf8')
(root/'SHA256SUMS').write_text('\n'.join(checks)+'\n',encoding='utf8')
print(len(files),'images checked',len(set(x[:64] for x in checks)),'unique')
