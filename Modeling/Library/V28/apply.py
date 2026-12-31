"""Apply only renderer + mesh filter references recorded by Library28.Build in a disposable V27 copy."""
from pathlib import Path
import re,sys
root=Path(sys.argv[1])
for scene in ['NanhuBlender27','NanhuWalk']:
 path=root/'Assets'/(scene+'.unity')
 refs={}
 for row in (root/'v28'/(scene+'.tsv')).read_text(encoding='utf-8-sig').splitlines():
  f,r,mesh,*mats=row.split('\t')
  if f!='-':refs['33',f]=('  m_Mesh: .*','  m_Mesh: '+mesh)
  refs['23',r]=(r'  m_Materials:\n  - [^\n]+','  m_Materials:\n'+'\n'.join('  - '+m for m in mats))
 assert len(refs)==156
 def patch(m):
  key=m.group(1,2)
  if key not in refs:return m[0]
  a,b=refs.pop(key)
  x,n=re.subn(a,b,m[0])
  assert n==1 and 'Library28' not in m[0]
  return x
 raw=path.read_bytes()
 s=re.sub(r'(?m)^--- !u!(\d+) &(\d+)\n[\s\S]*?(?=^--- !u!|\Z)',patch,raw.decode())
 assert not refs,refs.keys()
 path.write_bytes(s.encode())
