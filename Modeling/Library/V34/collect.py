import sys,shutil,statistics,csv,json,re
from pathlib import Path
from PIL import Image
root=Path(sys.argv[1]);p=root/'shots33';d=Path('Reviews/2026-12-29/Library-V34/A')
poses=[r.split()[0] for r in Path('Modeling/Library/V34/poses.txt').read_text().splitlines() if r.strip()]
assert len(poses)==27
for f in ['Library34A.asset','Library34A.asset.meta','NanhuBlender27.unity','NanhuWalk.unity']:shutil.copyfile(root/'Assets'/f,Path('Assets')/f)
for scene in ['NanhuWalk','NanhuBlender27']:
 yaml=Path('Assets/'+scene+'.unity').read_text()
 pairs=[v.split('\t') for v in (p/(scene+'.tsv')).read_text(encoding='utf-8-sig').splitlines()]
 assert len(pairs)==8 and all(yaml.count('m_Mesh: '+a[1])>0 for a in pairs)
 shutil.copyfile(p/(scene+'.tsv'),d/(scene+'.tsv'))
guid=re.search('guid: (.+)',Path('Assets/Library34A.asset.meta').read_text())[1]
for scene in ['NanhuWalk','NanhuBlender27']:print(scene,Path('Assets/'+scene+'.unity').read_text().count(guid))
for k in poses:
 for tag in ['pre','post','preClay','postClay']:
  f=tag+'-'+k+'.jpg'
  with Image.open(p/f) as im:im.verify()
  if 'Clay' not in tag or k in 'fit public03 public05 lowR stair bay bracket seal socket landing'.split():shutil.copyfile(p/f,d/f)
for k in ['base','bay']:shutil.copyfile(p/('trial-'+k+'.jpg'),d/('trial-'+k+'.jpg'))
for k in ['shoe','flank','bracket','seal','rim34','threshold','landing','socket','nose','bay']:
 out=Image.new('RGB',(1536,512))
 for i,tag in enumerate(['pre','post']):
  im=Image.open(d/(tag+'-'+k+'.jpg'))
  out.paste(im.crop((576,284,1344,796)),(i*768,0))
 out.save(d/('detail-'+k+'.png'))
for k in ['sides','trip0','trip1','trip2','route']:shutil.copyfile(p/(k+'.csv'),d/(k+'.csv'))
stats={}
for tag in ['pre','post']:
 f=root/'Bench34'/(tag+'.csv');shutil.copyfile(f,d/f.name)
 rows=list(csv.DictReader(f.open()))
 assert len(rows)==987 and all(r['hit']=='False' and r['grounded']=='True' for r in rows)
 assert abs(float(rows[-1]['x'])-9)<.1 and abs(float(rows[-1]['z'])+28.41)<.1
 ts=sorted(float(r['ms']) for r in rows)
 stats[tag]=dict(median=ts[493],p95=ts[937],max=max(ts),door=max(float(r['door']) for r in rows))
 for n in (150,615,778,915,1000):
  im=Image.open(root/'Bench34'/(tag+str(n)+'.png'));assert im.size==(1280,720)
  im.save(d/(tag+str(n)+'.jpg'),quality=94)
for f in ['Walk33','Import33']:
 stats[f]=[l for l in (root/(f+'.log')).read_text(errors='replace').splitlines() if l.startswith(('V33 walk','V33 entered','ROUTE33 ','IMPORT33 '))]
print(stats['pre'],stats['post'])
(d/'results.json').write_text(json.dumps(stats,indent=2))
with (d/'pairs.md').open('w',encoding='utf8') as f:
 print('# 主场景晴天及独立客户端\n\n|机位|V33 D|V34 A|\n|---|---|---|',file=f)
 for k in poses+['150','615','778','915','1000']:
  v=k if k.isdigit() else '-'+k
  print(f'|{k}|![前](pre{v}.jpg)|![后](post{v}.jpg)|',file=f)
 print('\n## 局部原像素，左前右后\n',file=f)
 for pth in sorted(d.glob('detail-*.png')):print(f'### {pth.stem}\n![对照]({pth.name})\n',file=f)
(d/'index.html').write_text("""<!doctype html><html lang=zh><meta charset=utf-8><title>南入口 · V34 A</title>
<style>body{background:#101a23;color:#f1ede6;font:16px system-ui;margin:3vw}select,button{font:inherit;padding:7px;background:#244353;color:white;border:none}section{position:relative}section img{width:100%;display:block}#fg{position:absolute;top:0;clip-path:inset(0 0 0 50%)}input{width:100%}a{color:#85d6c6}div{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}div img{width:100%}</style>
<h2>南入口　/　V34 A 样段</h2><select id=sel></select> <button onclick="next(-1)">上一处</button> <button onclick="next(1)">下一处</button>　左 V33 D　右 V34 A　·　拖动滑块
<section><img id=bg><img id=fg></section><input type=range id=bar value=50>
<h3>实景　/　原灰模　/　成品</h3><p>原图只引用项目已有缩略图。建筑摄影存在透视及裁切差异。</p>
<div>"""+''.join(f'<img src="../../../../References/Nanhu/refs/{k}.jpg"><img src="preClay-public{k}.jpg"><img src="post-public{k}.jpg">' for k in ['03','05'])+"""</div>
<script>const names="""+json.dumps(poses)+""";for(let k of names)sel.add(new Option(k,k));function load(){bg.src='pre-'+sel.value+'.jpg';fg.src='post-'+sel.value+'.jpg'}function next(i){sel.selectedIndex=(sel.selectedIndex+i+names.length)%names.length;load()}sel.onchange=load;bar.oninput=()=>fg.style.clipPath='inset(0 0 0 '+bar.value+'%)';load()</script></html>""",encoding='utf8')
