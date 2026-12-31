from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
im=Image.new('RGB',(1350,620),'#192531');d=ImageDraw.Draw(im);font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',23)
for j,(src,title) in enumerate([('before.jpg','修改前 · 误建的门厅'),('D2.jpg','修改后 · 透过主楼看北楼'),('D8.jpg','同机位核对 · 临时隐藏北楼')]):
 a=Image.open(src).crop((570,0,1350,1024)).resize((428,562),Image.Resampling.LANCZOS)
 im.paste(a,(11+450*j,49));d.text((16+450*j,9),title,font=font,fill='white')
im.save('passage.jpg',quality=96)
s=Path('../../Assets/NanhuBlender27.unity').read_text(encoding='utf8')
for f in Path('../../Assets/Boxue02D').glob('*.asset.meta'):
 g=next(l.split()[1] for l in f.read_text().splitlines() if l.startswith('guid:'))
 assert s.count(g)==(2 if f.name.startswith(('Ivory','Quartz')) else 1),f
print('verified')

