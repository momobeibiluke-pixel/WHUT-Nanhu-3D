from pathlib import Path
import shutil,csv,statistics
from PIL import Image
p=Path('Reviews/2026-12-28/Library-V32')
src=Path('.git/ReviewUnity/shots32')
views=Path('Modeling/Library/V32/views32.txt').read_text().splitlines()
assert views==(src.parent/'views32.txt').read_text().splitlines()
labels='东侧接缝 正面全景 木构梁头 门厅全景 侧翼玻璃 西南转角 登阶 中庭栏杆 字脚与台座 笔画内壁 门拉手 门前三米 门槛 幕墙压条 踏步与灯柱 扶手落脚 门前十米 馆内回望 原图一·馆名 原图二·檐底'.split()
assert len(views)==len(labels)==20
def copy(name):
 with Image.open(src/name) as im:
  im.load()
  if name.startswith('walk'):assert im.size==(1280,720)
  else:assert im.size=={'photo1':(2160,1322),'photo2':(2160,1602)}.get(name.split('-')[1][:-4],(1920,1080))
 shutil.copyfile(src/name,p/name)
 return f'<a href="{name}"><img alt="{name}" src="{name}" loading="lazy"></a>'
page="""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>南湖图书馆 · V32</title>
<style>body{margin:0;background:#17212b;color:#efede3;font:16px system-ui}header{position:sticky;top:0;background:#17212bf8;padding:14px 3vw;display:flex;align-items:center;justify-content:space-between}a{color:#ffd39b}section{margin:2vw 3vw 4vw;scroll-margin:78px}div{display:grid;grid-template-columns:1fr 1fr;gap:1vw}img{width:100%}select{max-width:36vw;padding:7px}small{color:#bbcbd8}@media(max-width:650px){div{display:block}}</style>
<header>南湖图书馆 · V32<select onchange="location.hash=this.value">"""
body=''
pairs=list(zip(views,labels))
for v,title in pairs[-2:]+pairs[8:-2]+pairs[:8]:
 k=v.split()[0];page+=f'<option value="{k}">{title}</option>'
 body+=f'<section id="{k}"><h2>{title}</h2><div>'
 for stage,label in [('before','V30 修复前'),('after','V32 修复后')]:
  body+='<article><p>'+label+'</p>'+copy(stage+'-'+k+'.jpg')+'</article>'
 body+=f'</div><small>机位、目标点、垂直视场角　{v}</small></section>'
page+='<option value="walk">连续走查</option><option value="clay">灰模样段</option></select><a href="#">回顶部</a></header>'
body+='<section id="walk"><h2>第一人称走查 · 广场至门厅</h2><div>'
for n in range(20,876,65):body+=copy(f'walk{n}.jpg')
body+='</div></section><section id="clay"><h2>第一轮侧光灰模 · 返修前</h2><div>'
for k in ['foot','handle','sill','mullion','joint','nose']:body+=copy('clay-'+k+'.jpg')
(p/'index.html').write_text(page+body+'</div></section></html>',encoding='utf8')
for f in ['before-perf','after-perf','route','trip0','trip1','trip2']:
 shutil.copyfile(src/(f+'.csv'),p/(f+'.csv'))
r=list(csv.DictReader((p/'route.csv').open()))
assert all(a['grounded']=='True' for a in r[1:]) and float(r[-1]['z'])>-22 and max(float(a['door']) for a in r)>1.95
print(len(r),len(list(p.glob('*.jpg'))))
