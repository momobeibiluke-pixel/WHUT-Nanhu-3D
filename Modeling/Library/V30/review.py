from pathlib import Path
from PIL import Image
import shutil
p=Path('Reviews/2026-12-28/Library-V30')
src=Path('.git/ReviewUnity/shots30')
views=Path('Modeling/Library/V30/views30.txt').read_text().splitlines()
assert views==Path('.git/ReviewUnity/views30.txt').read_text().splitlines()
names='馆名正视 东门洞仰视 东门洞侧视 西门洞仰视 木构顶端 南立面 入口立柱 顶棚底面 玻璃门 东侧转角 柱顶 柱脚与窗角 东南角 东立面 东北角 北立面 北入口 西北角 西立面 西南角 西南幕墙 楼板边 檐口 南台阶 屋顶廊道 庭院 中庭 北入口顶端 东侧幕墙 西侧幕墙 东侧铜屏 西侧铜屏 北台基 南台基 栏杆 楼层护栏 高窗 侧墙宽幅 截图一·馆名字面 截图二·东侧接缝'.split()
assert len(names)==len(views)==40
pairs=list(zip(views,names))
page="""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>南湖图书馆 · V30</title>
<style>body{margin:0;background:#13212b;color:#f4efe8;font:16px system-ui}header{position:sticky;top:0;background:#13212bf5;padding:14px 3vw;display:flex;align-items:center;justify-content:space-between}a{color:#ffc691}section{margin:2vw 3vw 4vw;scroll-margin:80px}div{display:grid;grid-template-columns:1fr 1fr;gap:1vw}img{width:100%;margin-top:8px}select{max-width:40vw;padding:7px}small{color:#bbcbd8}@media(max-width:650px){div{display:block}}</style>
<header>南湖图书馆 · V30 <select onchange="location.hash=this.value">"""
body=''
for v,title in pairs[-2:]+pairs[:-2]:
 k=v.split()[0]
 page+=f'<option value="{k}">{title}</option>'
 body+=f'<section id="{k}"><h2>{title}</h2><div>'
 for stage,label in [('before','V29 修复前'),('after','V30 修复后')]:
  f=stage+'-'+k+'.jpg'
  with Image.open(src/f) as im:
   im.load()
   assert im.size==dict(photo1=(2160,1322),photo2=(2160,1602)).get(k,(1920,1080))
  shutil.copyfile(src/f,p/f)
  body+=f'<a href="{f}">{label}<img loading="lazy" src="{f}" alt="{title} {label}"></a>'
 body+=f'</div><small>机位、目标点、垂直视场角　{v}</small></section>'
(p/'index.html').write_text(page+'</select><a href="#">回顶部</a></header>'+body+'</html>',encoding='utf8')
for f in src.glob('trip?.csv'):
 assert 'True,True' not in f.read_text()
 shutil.copyfile(f,p/f.name)
print(len(list(p.glob('*.jpg'))))
