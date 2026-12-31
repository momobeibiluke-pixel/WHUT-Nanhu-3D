"""Replace ONLY the existing scripted input provider on an isolated validation copy.
Restore the release controller afterwards. No player move, camera or door function is replaced."""
from pathlib import Path
import re,sys
V=Path('Modeling/Library/V35A')
src=Path('Assets/NanhuWalk.cs')
base=src.read_bytes()
stage=Path(sys.argv[1]).resolve()
copy=stage/'Assets/NanhuWalk.cs'
assert copy.resolve()!=src.resolve() and (stage/'v35/orig/NanhuWalk.unity').is_file()
text=base.decode('utf-8-sig')
script=(V/'Walk35.cs.txt').read_text(encoding='utf-8-sig')
a=script.index('foreach(int sx in new[]{1,-1})')
b=script.index('for(int k=0;k<=10;k++)',a)
c=script.index('foreach(int s in new[]{1,-1})',b)
d=script.index('for(int k=0;k<3;k++){\n     var x0=',c)
route=script[a:b]+'}\n'+script[c:d]+'}\n'
drive=(V/'Replay.cs.txt').read_text(encoding='utf-8-sig').replace('// SAME_ROUTE_DEFINITIONS',route)
qa=text[:text.index(' void Test(ref Vector3 move')]+drive+'\n}\n'
if sys.argv[-1]=='restore':
 assert copy.read_bytes()==qa.encode()
 copy.write_bytes(base)
 assert copy.read_bytes()==src.read_bytes()
else:
 assert copy.read_bytes()==base
 copy.write_bytes(qa.encode())
 (stage/'Assets/Editor/PlayerProof35.cs').write_text((V/'Player35.cs.txt').read_text().replace('Player35','PlayerProof35').replace('"D:/WHUT-Nanhu-Check/WalkPlayer-V35A/NanhuWalk.exe"','System.IO.Path.GetFullPath("../v35-replay/WalkCheck.exe")'))
 print('only test input changed:',copy)
