"""Patch only MeshFilter references on a staging copy of the two V32 scenes."""
import re,sys
from pathlib import Path
t=Path(sys.argv[1])
for scene in ['NanhuBlender27','NanhuWalk']:
 p=t/'Assets'/(scene+'.unity')
 pairs=[l.split('\t') for l in (t/'shots33'/(scene+'.tsv')).read_text(encoding='utf-8-sig').splitlines()]
 refs={k:ref for k,ref,i,n in pairs}
 expected=set(map(int,__import__('json').loads((Path('Reviews/2026-12-29/Library-V34')/sys.argv[2]/'geometry.json').read_text())))
 assert set(int(l[2]) for l in pairs)==expected and len(refs)==len(expected)
 src=p.read_bytes().decode()
 links={}
 for m in re.finditer(r'(?m)^--- !u!33 &(\d+)\n[\s\S]*?(?=^--- !u!|\Z)',src):
  if m[1] in refs:
   links[re.search(r'm_GameObject: \{fileID: (\d+)',m[0])[1]]=refs[m[1]]
 def sub(m):
  if m[2] not in refs:return m[0]
  assert 'm_Mesh:' in m[0]
  return re.sub('  m_Mesh: .*','  m_Mesh: '+refs.pop(m[2]),m[0])
 data=re.sub(r'(?m)^--- !u!(33) &(\d+)\n[\s\S]*?(?=^--- !u!|\Z)',sub,p.read_bytes().decode())
 assert not refs
 def collider(m):
  key=re.search(r'm_GameObject: \{fileID: (\d+)',m[0])[1]
  if key in links:return re.sub('  m_Mesh: .*','  m_Mesh: '+links[key],m[0])
  return m[0]
 data=re.sub(r'(?m)^--- !u!64 &\d+\n[\s\S]*?(?=^--- !u!|\Z)',collider,data)
 print(scene,len(refs),len(links),sum(i!=j for i,j in zip(src.splitlines(),data.splitlines())))
 if sys.argv[2]=='C':
  data,n=re.subn(r'(?m)(^--- !u!1 &291052965\nGameObject:[^&]*?m_Name: Library inscription[^&]*?m_IsActive: )0',r'\g<1>1',data)
  assert n==1
 p.write_bytes(data.encode())


