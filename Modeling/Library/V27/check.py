from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
s=Path('../../../Assets/NanhuBlender27.unity').read_text(encoding='utf8')
def uses(p):return s.count(next(l.split()[1] for l in p.read_text().splitlines() if l.startswith('guid:')))
files=list(Path('../../../Assets').glob('BL27C_*.asset.meta'))
print(len(files),[uses(p) for p in files],uses(Path('../../../Assets/Nanhu24SharedGlass.mat.meta')))
assert all(uses(p) for p in files) and len(files)==16
assert all(uses(p) for p in Path('../../../Assets/Boxue02D').glob('*.asset.meta'))
im=Image.new('RGB',(1680,1375),'#172431');d=ImageDraw.Draw(im);f=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',25)
for j,(p,l) in enumerate([('old4','广场正视   /   修改前'),('C4','广场正视   /   第二十七版'),('old6','玻璃门   /   修改前'),('C6','玻璃门   /   第二十七版')]):
 a=Image.open(p+'.jpg');a.thumbnail((817,597));x=j%2*838+12;y=j//2*679
 im.paste(a,(x,y+61));d.text((x,y+13),l,font=f,fill='white')
im.save('comparison.jpg',quality=96)
im.thumbnail((1000,830));im.save('check.jpg',quality=92)
