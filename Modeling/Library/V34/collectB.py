from pathlib import Path
import sys,json,csv,shutil
from PIL import Image
root=Path(sys.argv[1]);d=Path('Reviews/2026-12-29/Library-V34/B');s=root/'shots33'
for name in ('Library34B.asset','Library34B.asset.meta','NanhuWalk.unity','NanhuBlender27.unity'):
 shutil.copyfile(root/'Assets'/name,Path('Assets')/name)
for scene in ['NanhuWalk','NanhuBlender27']:
 t=Path('Assets/'+scene+'.unity').read_text()
 x=(s/(scene+'.tsv')).read_text(encoding='utf-8-sig').splitlines()
 assert len(x)==3 and all(t.count('m_Mesh: '+l.split('\t')[1])==(2 if scene=='NanhuWalk' else 1) for l in x)
 shutil.copyfile(s/(scene+'.tsv'),d/(scene+'.tsv'))
keys=[l.split()[0] for l in Path('Modeling/Library/V34/posesB.txt').read_text().splitlines() if l.strip()]
assert len(keys)==30
stats={}
for version,bench in [('A34','post'),('B34','b34')]:
 f=root/'Bench34'/(bench+'.csv')
 a=list(csv.DictReader(f.open()))
 assert len(a)==987 and all(r['hit']=='False' and r['grounded']=='True' for r in a)
 assert abs(float(a[-1]['x'])-9.03)<.05
 shutil.copyfile(f,d/(version+'.csv'))
 ts=sorted(float(r['ms']) for r in a)
 stats[version]=dict(median=ts[493],p95=ts[937],max=max(ts),door=max(float(r['door']) for r in a))
 for n in (150,615,778,915,1000):
  im=Image.open(root/'Bench34'/(bench+str(n)+'.png'));assert im.size==(1280,720)
  im.save(d/(version+'-'+str(n)+'.jpg'),quality=94)
 for k in keys:
  for t in ['', 'Clay'] if k in 'bracket flank public05 plinth fit beam stair'.split() else ['']:
   n=version+t+'-'+k+'.jpg'
   with Image.open(s/n) as im:im.verify()
   shutil.copyfile(s/n,d/n)
for k in 'flank base oak plinth oblique'.split():shutil.copyfile(s/('trialB-'+k+'.jpg'),d/('trialB-'+k+'.jpg'))
for k in 'trip0 trip1 trip2 sides route'.split():shutil.copyfile(s/(k+'.csv'),d/(k+'.csv'))
for f in ['Walk33','Import33']:
 stats[f]=[l for l in (root/(f+'.log')).read_text(errors='replace').splitlines() if l.startswith(('V33 walk','V33 entered','ROUTE33 ','IMPORT33 '))]
assert sum('leave=True' in l for l in stats['Walk33'])==3
(d/'results.json').write_text(json.dumps(stats,indent=2))
print(stats['A34'],stats['B34'])
with (d/'pairs.md').open('w',encoding='utf8') as f:
 print('# 南入口　晴天与独立客户端\n\n|机位|A|B|\n|---|---|---|',file=f)
 for k in keys+['150','615','778','915','1000']:
  print(f'|{k}|![A](A34-{k}.jpg)|![B](B34-{k}.jpg)|',file=f)
 for k in 'flank bracket oak beam plinth base bay oblique'.split():
  result=Image.new('RGB',(1536,512))
  for j,v in enumerate(['A34','B34']):
   result.paste(Image.open(d/(v+'-'+k+'.jpg')).crop((576,284,1344,796)),(768*j,0))
  result.save(d/('crop-'+k+'.png'))
  print(f'\n### {k}　原像素对照\n![近景](crop-{k}.png)',file=f)
html=(d.parent/'A/index.html').read_text().split('<h3>灰模叠图')[0]
html=html[:html.index('const names=')]+ 'const names='+json.dumps(keys)+';for(let k'+html.split(';for(let k')[1]
html=html.replace('preClay-','A34Clay-').replace('pre-','A34-').replace('post-','B34-').replace('V33 D','V34 A').replace('V34 A 样段','V34 B 样段').replace('右 V34 A','右 V34 B')
html=html.replace('A34Clay-public03','A34-public03').replace('原灰模','A 版')
(d/'index.html').write_text(html,encoding='utf8')
