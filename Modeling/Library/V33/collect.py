"""Collect only original Unity captures and measurements from a staged project."""
from pathlib import Path
import sys,shutil,csv,statistics,json,re
from PIL import Image
s=sys.argv[1];root=Path(sys.argv[2]);p=root/'shots33'
base='base' if s=='A' else chr(ord(s)-1)
R=Path('Reviews/2026-12-28/Library-V33');d=R/s
names=dict(A='westBase westN westS eastN eastS westIn eastIn core corner westOrtho eastOrtho wZoomOrtho eZoomOrtho',B='fit match endL endR lowL lowR soffit fromHall joint doors gate stair photo1 photo2 southOrtho',C='northOrtho northWord northOver northDoor northSide nEast nWest nLink nHall nRoom lower core hall',D='southOrtho northOrtho steps middle spiral read court patio roof sky atrium terrace westIn eastIn handrail rail front sample eSample')
for name in names[s].split():
 for tag,phase in [('before',base),('after',s)]:
  src=p/(phase+'-'+name+'.jpg')
  with Image.open(src) as im:
   im.load()
   if tag=='before':size=im.size
   assert size==im.size
  shutil.copyfile(src,d/(tag+'-'+name+'.jpg'))
for name in ['sides','route','trip0','trip1','trip2']:
 rows=list(csv.DictReader((p/(name+'.csv')).open()))
 if name=='sides':assert len(rows)==(210 if s=='D' else 154 if s=='C' else 120) and all(r['blocked']=='False' for r in rows[1:])
 if name=='route':assert float(rows[-1]['z'])>-22
 if name.startswith('trip'):assert float(rows[-1]['z'])<-31 and float(rows[-1]['right'])==0
 shutil.copyfile(p/(name+'.csv'),d/(name+'.csv'))
def perf(phase):
 a=list(csv.DictReader((p/(phase+'-perf.csv')).open()));assert len(a)==320
 shutil.copyfile(p/(phase+'-perf.csv'),d/(phase+'-perf.csv'))
 return [round(statistics.median(float(v[k]) for v in a),3) for k in ['ms','triangles','draws']]+[round(sorted(float(v['ms']) for v in a)[303],3)]
stats={k:perf(k) for k in [base,s]}
for filename,token in [('Import33','IMPORT33 '),('Walk33','V33 walk'),('Review33','RESULT33 ')]:
 lines=[l for l in (root/(filename+'.log')).read_text(encoding='utf8',errors='ignore').splitlines() if l.startswith((token,'ROUTE33 ','V33 entered'))]
 assert lines,filename
 stats[filename]=lines
(d/'results.json').write_text(json.dumps(stats,indent=2))
print(stats)
for f in ['Library33'+s+'.asset.meta','Library33'+s+'.asset','NanhuBlender27.unity','NanhuWalk.unity']:
 shutil.copyfile(root/'Assets'/f,Path('Assets')/f)
def overlay(k,lines):
 file='after-'+k+'.jpg'
 segments=''.join(f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}"/>' for x,y,X,Y in lines)
 (d/(k+'.html')).write_text(f"""<!doctype html><meta charset="utf-8"><body style="background:#18232c;color:white;font:18px system-ui">V33 {s} · 图纸控制线（青色）与 Unity 正交 · {k}　<button onclick="var g=document.querySelector('g');g.style.display=g.style.display?'':'none'">开关叠线</button><svg viewBox="0 0 1920 1080" style="width:100%"><image width="1920" height="1080" href="{file}"/><g stroke="#34ffed" stroke-width="2" fill="none">{segments}</g></svg>""",encoding='utf8')
if s=='A':
 for face,sign in [('w',-1),('e',1)]:
  overlay(face+'ZoomOrtho',[(960+sign*27*(32.25-(j-314)*64.5/797),425,960+sign*27*(32.25-(j-314)*64.5/797),616) for j in [314,406,499,610,721,832,925,1018,1111]])
if s in 'BCD':
 scale=1080/68
 def line(x,z,X,Z):return (960+x*scale,540+(30-z)*scale,960+X*scale,540+(30-Z)*scale)
 if s=='B':overlay('southOrtho',[line(x,6,x,25.5) for x in [-13,13]]+[line(-13,z,13,z) for z in [15.5,20.45,25.5]])
 if s=='C':overlay('northOrtho',[line(-22.5,6,22.5,6)]+[line(x,0,x,3.2) for x in [-31.5,-22.5,22.5,31.5]])
 if s=='D':overlay('southOrtho',[line(-42.4,59.4-i*4.8,42.4,59.4-i*4.8) for i in range(11)])
with (d/'pairs.md').open('w',encoding='utf8') as f:
 print(f'# {s} · 同机位晴天对照\n\n|机位|前 · {base}|后 · {s}|\n|---|---|---|',file=f)
 for name in names[s].split():print(f'|{name}|![前](before-{name}.jpg)|![后](after-{name}.jpg)|',file=f)


