from pathlib import Path
import shutil,uuid,re,json,hashlib
p=Path('../WHUT-Nanhu-3D/.git/ReviewUnity')
d=Path('Assets/V29/Resources/NH29/E');d.mkdir(exist_ok=True)
files={}
for key in ['asphalt_04','grass_ground','leafy_grass','pavement_03','island_tree_01','shrub_01','tree_small_02','grass_medium_01','shrub_02','shrub_03']:
 data=json.loads((p/(key+'.json')).read_bytes())
 if key in ['island_tree_01','shrub_01','tree_small_02','grass_medium_01','shrub_02','shrub_03']:
  j=data['blend']['1k']['blend'];items={key+'.blend':j,**{k:v for k,v in j['include'].items() if ('diff' in k and 'dry' not in k) or 'alpha' in k}}
 else:items={key+k+'.jpg':data[k]['1k']['jpg'] for k in ('Diffuse','nor_gl','arm')}
 for k,j in items.items():
  assert hashlib.md5((p/k).read_bytes()).hexdigest()==j['md5']
  files[k]=dict(url=j['url'],md5=j['md5'])
  if k.endswith('.blend'):continue
  dst=d/Path(k).name;shutil.copyfile(p/k,dst)
  meta=Path(str(dst)+'.meta')
  if not meta.exists():
   text=(d.parent/'granite_tile_04_diff_1k.jpg.meta').read_text()
   if any(t in k for t in ('alpha','nor_gl','arm')):text=text.replace('sRGBTexture: 1','sRGBTexture: 0')
   meta.write_bytes(re.sub(r'guid: \w+', 'guid: '+uuid.uuid4().hex,text,count=1).encode())
for f in (p/'Edata').glob('*.bytes'):shutil.copyfile(f,d/f.name)
Path('Modeling/Library/V34/sourcesE.json').write_text(json.dumps(files,indent=2))
