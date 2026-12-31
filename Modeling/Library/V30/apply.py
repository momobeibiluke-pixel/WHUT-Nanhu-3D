"""Patch only MeshFilter references on a staging copy of the two V29 scenes."""
import re,sys
from pathlib import Path
t=Path(sys.argv[1])
for scene in ['NanhuBlender27','NanhuWalk']:
 p=t/'Assets'/(scene+'.unity')
 pairs=[l.split('\t') for l in (t/'shots30'/(scene+'.tsv')).read_text(encoding='utf-8-sig').splitlines()]
 refs={k:ref for k,ref,i,n in pairs}
 assert len(refs)==len(pairs)==86
 def sub(m):
  if m[2] not in refs:return m[0]
  assert 'm_Mesh:' in m[0]
  return re.sub('  m_Mesh: .*','  m_Mesh: '+refs.pop(m[2]),m[0])
 data=re.sub(r'(?m)^--- !u!(33) &(\d+)\n[\s\S]*?(?=^--- !u!|\Z)',sub,p.read_bytes().decode())
 assert not refs
 p.write_bytes(data.encode())
(t/'after30').touch()
