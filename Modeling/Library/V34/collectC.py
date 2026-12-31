from pathlib import Path
import sys,csv,shutil,json,re,statistics
from PIL import Image
root=Path(sys.argv[1]);s=root/'shots33';d=Path('Reviews/2026-12-29/Library-V34/C')
keys=[l.split()[0] for name in ['heroC','posesC'] for l in Path('Modeling/Library/V34/'+name+'.txt').read_text().splitlines() if l.strip()]
assert len(set(keys))==28
for k in keys:
 sizes=[]
 for old,new in [('baseC','B'),('finalC','C')]:
  p=s/(old+'-'+k+'.jpg');im=Image.open(p);sizes.append(im.size);im.verify();shutil.copyfile(p,d/(new+'-'+k+'.jpg'))
 assert sizes[0]==sizes[1],k
for k in ['north','eastS','court','westIn','garden']:
 shutil.copyfile(s/('studyC-'+k+'.jpg'),d/('trial-'+k+'.jpg'))
for k in ['public03','westBase','walk','court']:
 shutil.copyfile(s/('baseCClay-'+k+'.jpg'),d/('clay-'+k+'.jpg'))
stats={}
for v,bench in [('B','b34'),('C','c34')]:
 f=root/'Bench34'/(bench+'.csv');rows=list(csv.DictReader(f.open()))
 assert len(rows)==987 and all(r['hit']=='False' and r['grounded']=='True' for r in rows)
 assert abs(float(rows[-1]['x'])-9.03)<.05 and max(float(r['door']) for r in rows)==1.96
 shutil.copyfile(f,d/(v+'.csv'));ts=sorted(float(r['ms']) for r in rows)
 stats[v]=dict(median=ts[493],p95=ts[937],max=max(ts))
 for n in (150,615,778,915,1000):
  im=Image.open(root/'Bench34'/(bench+str(n)+'.png'));assert im.size==(1280,720)
  im.save(d/(v+'-'+str(n)+'.jpg'),quality=96)
for name in ['sides','route','trip0','trip1','trip2']:shutil.copyfile(s/(name+'.csv'),d/(name+'.csv'))
for f in ['Walk33','finalC']:
 stats[f]=[l for l in (root/(f+'.log')).read_text(errors='replace').splitlines() if l.startswith(('V33 walk','V33 entered','ROUTE33 ','SH34 ','RESULT33 '))]
assert sum('leave=True' in l for l in stats['Walk33'])==3 and len(stats['finalC'])==5
print(stats['B'],stats['C'])
(d/'results.json').write_text(json.dumps(stats,indent=2))
keys+=['150','615','778','915','1000']
with (d/'pairs.md').open('w',encoding='utf8') as f:
 print('# 图书馆 · 全楼及第一人称\n\n|机位|V34 B|V34 C|\n|---|---|---|',file=f)
 for k in keys:print(f'|{k}|![B](B-{k}.jpg)|![C](C-{k}.jpg)|',file=f)
 for k in 'heroSW reveal eastS court bay garden'.split():
  pair=Image.new('RGB',(1440,540))
  for j,v in enumerate('BC'):
   a=Image.open(d/(v+'-'+k+'.jpg'));x,y=a.width//2,a.height//2
   pair.paste(a.crop((x-360,y-270,x+360,y+270)),(j*720,0))
  pair.save(d/('crop-'+k+'.png'));print(f'\n### {k} · 原像素近看\n![局部](crop-{k}.png)',file=f)
(d/'index.html').write_text("""<!doctype html><html lang=zh><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>南湖图书馆 · V34 C</title>
<style>body{background:#14222a;color:#eee;font:16px system-ui;max-width:1500px;margin:3vw auto;padding:0 3vw}button,select{background:#29444e;color:white;padding:10px;border:0;border-radius:4px;font:inherit}section{margin-top:12px;position:relative}img{display:block;width:100%}section img{max-height:72vh;object-fit:contain}#right{position:absolute;inset:0;clip-path:inset(0 0 0 50%)}input{width:100%;accent-color:#79dcca}div{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}small{color:#90cfc9}a{color:white}</style>
<small>WHUT　/　NANHU　　34 C</small><h2>南湖图书馆　全馆视觉评审</h2><button onclick="go(-1)">上一张</button> <select id="pose"></select> <button onclick="go(1)">下一张</button>　左 B　右 C　·　拖动滑块，点击画面切换整幅
<section id="pair"><img id="left"><img id="right"></section><input id="bar" type="range" value="50" aria-label="对比位置"><p>实景引用　/　B 版　/　C 版　　摄影机位为估配</p><div>"""+''.join(f'<img src="../../../../References/Nanhu/refs/{num}.jpg"><img src="B-{k}.jpg"><img src="C-{k}.jpg">' for num,k in [('03','public03'),('04','heroSW'),('05','public05')])+"""</div>
<script>const names="""+json.dumps(keys)+""";for(const [i,k] of names.entries())pose.add(new Option((i+1)+' / 33　'+k,k));function load(){left.src='B-'+pose.value+'.jpg';right.src='C-'+pose.value+'.jpg'}function go(n){pose.selectedIndex=(pose.selectedIndex+n+names.length)%names.length;load()}bar.oninput=()=>right.style.clipPath='inset(0 0 0 '+bar.value+'%)';pair.onclick=()=>{bar.value=bar.value==0?100:0;bar.oninput()};pose.onchange=load;load()</script></html>""",encoding='utf8')
