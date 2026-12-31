"""Collect existing captures and measure integrity. No rerender, no scene changes.
Run from project root, providing paths to ReviewUnity, diagnostic player and shipped player.
"""
from pathlib import Path
import csv, sys, json, hashlib, re, shutil, gzip, io, statistics
from collections import Counter, defaultdict
from PIL import Image,ImageStat
R=Path('Reviews/2026-12-30/Library-V35A')
W=R/'Walk'
V=Path('Modeling/Library/V35A')
def rows(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def table(p,header,records):
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header);w.writerows(records)
def checksum(p):
 with open(p,'rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
def cp(p,q):
 if q.exists():
  if checksum(p)!=checksum(q):raise RuntimeError(f'Conflicting capture {q}')
  return
 q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
def check(p):
 with Image.open(p) as src:
  w,h=src.size;src.thumbnail((160,90));s=ImageStat.Stat(src.convert('L'))
  if s.stddev[0]<1:raise RuntimeError(str(p)+' blank')
  return w,h,round(s.stddev[0],3)
def collect(p,proof,client):
 shots=p/'shots33';st=p/'v35';game=proof/'FreeChecks';public=client/'FreeChecks'
 W.mkdir(exist_ok=True)
 for literal in ['routes','barriers','stops','trace']:
  src=st/'Proof08'/(literal+'.csv')
  if literal=='trace':(R/'after-trace.csv.gz').write_bytes(gzip.compress(src.read_bytes(),mtime=0))
  else:cp(src,R/f'after-{literal}.csv')
 for file in ['sides','route','trip0','trip1','trip2']:cp(shots/(file+'.csv'),W/(file+'.csv'))
 cp(game/'markers.csv',W/'markers.csv')
 (W/'live.csv.gz').write_bytes(gzip.compress((game/'live.csv').read_bytes(),mtime=0))
 cp(public/'test.txt',W/'Client'/'test.txt')
 for folder,dest,num in [(game,'FirstPerson',86),(public,'Client',11)]:
  imgs=sorted(folder.glob('*.jpg'));assert len(imgs)==num
  for img in imgs:check(img);cp(img,W/dest/img.name)
 info=[]
 for name,pattern in [('Proof08','MOTOR35 |ROUTES35 '),('Passage35','ROUTE35 side='),('Door35','PASSAGE35 resuming|V35 entered|V35 walk'),('Release35',r' *[\d.]+ mb.+Assets/Library35A.asset|Build Finished, Result:'),('Client35','FREEWALK '),('replay35','REPLAY35 round trip|REPLAY35 COMPLETE')]:
  lines=[line for line in (st/(name+'.log')).read_text(errors='replace').splitlines() if re.match(pattern,line)]
  assert lines,name
  info+=['['+name+']',*lines,'']
 (W/'checks.txt').write_text('\n'.join(info),encoding='utf-8')
 assert sum(1 for l in info if l.startswith('V35 walk') and l.count('True')==4)==3
 assert sum(1 for l in info if l.startswith('ROUTE35 side=') and 'grounded=True' in l)==8
 assert 'REPLAY35 COMPLETE 10' in info and 'ROUTES35 passed 80/80' in info and 'Build Finished, Result: Success.' in info
 artifacts=[]
 for fn in ['NanhuWalk.exe','UnityPlayer.dll','NanhuWalk_Data/Managed/Assembly-CSharp.dll','NanhuWalk_Data/globalgamemanagers','NanhuWalk_Data/level0']:
  path=client/fn
  if path.is_file():artifacts.append(['Release',fn,path.stat().st_size,checksum(path)])
 for fn in ['Assets/Library35A.asset','Assets/Library35A.asset.meta','Assets/NanhuBlender27.unity','Assets/NanhuWalk.unity','Assets/NanhuWalk.cs','Modeling/Library/V35A/NanhuLibrary.blend','Modeling/Library/V35A/mesh.bin']:
  q=Path(fn)
  if fn.startswith('Assets/'):assert checksum(q)==checksum(p/fn),fn
  artifacts.append(['Project',fn,q.stat().st_size,checksum(q)])
 table(R/'delivery.csv',['group','file','bytes','sha256'],artifacts)
 poses=[s.split()for s in (V/'views.txt').read_text(encoding='utf-8-sig').splitlines() if s.strip()]
 assert len(poses)==95
 cam=[]
 for n,line in enumerate(poses):
  key=line[0];sizes=set();res=[]
  for tag,out in [('V35before','Before'),('V35after','After'),('V35baseClay','ClayBefore'),('V35finalClay','ClayAfter')]:
   if n>=32 and 'Clay'in out:continue
   src=shots/(tag+'-'+key+'.jpg');dest=R/'Views'/out/(key+'.jpg')
   w,h,contrast=check(src);sizes.add((w,h));res.append(contrast);cp(src,dest)
  assert len(sizes)==1,key
  off={'fit':(1-829/850,1054/605.5-1),'ref003':(0,575/358.5-1),'ref029':(0,1.53)}.get(key,(0,0))
  cam.append([*line,*off,w,h,n<32,*res,*([] if n<32 else ['',''])])
 table(R/'cameras.csv','id eyeX eyeY eyeZ aimX aimY aimZ verticalFoV m02 m12 width height clay stdBefore stdAfter stdClayBefore stdClayAfter'.split(),cam)
 print('pairs',len(cam),'min contrast', min(min(i for i in r[13:] if i!='')for r in cam))
 selected=rows(W/'markers.csv');groups=defaultdict(list)
 for row in selected:groups[row['route']].append(row)
 result=[]
 for k,records in groups.items():
  frames=list((W/'FirstPerson').glob(k+'-*.jpg'))
  assert all(t['pass']=='True' for t in records)
  result.append([k,len(records),min(float(t['targetY']) for t in records),max(float(t['targetY']) for t in records),records[-1]['Y'],sum(t['grounded']=='True' for t in records),len(frames)])
 table(W/'summary.csv','route checkpoints low high endY groundedChecks frames'.split(),result)
 assert len(selected)==802 and len(result)==10 and sum(r[-1]for r in result)==86
 assert all(t['pass']=='True' and int(t['headHits'])==0 for t in rows(R/'after-routes.csv'))
 assert all(t['passed']=='True' for t in rows(R/'after-barriers.csv'))
 print('walk proof',len(selected),'summary',result)
if __name__=='__main__':collect(*(Path(a) for a in sys.argv[1:]))
