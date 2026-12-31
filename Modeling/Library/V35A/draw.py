"""Vector sections of the measured solids. Same clipping bounds and metric scale in each pair."""
from pathlib import Path
from math import floor,ceil
import gzip,json,html
R=Path('Reviews/2026-12-30/Library-V35A')
S=R/'Sections';S.mkdir(exist_ok=True)
data=[json.loads(gzip.decompress((R/(t+'-sections.json.gz')).read_bytes())) for t in ['before','after']]
notes={
'A1':('东南中庭 · 去程与半层平台','原多建的梯段同时穿入两道吊饰','按 035、036、044 在五层收头，梯口吊饰整件上移'),
'A2':('东南中庭 · 回程与采光顶','顶级踏面进入采光顶实体','最高踏面 21.00 m，采光顶下方保留完整空间'),
'A3':('吊饰与两侧梯段 · 横切','原第 5 至 6 层梯段与低垂吊饰重叠','图案整体上移，保留吊饰模块和上层采光顶'),
'A4':('西北中庭 · 三层连续折返','多出通向连续采光顶的梯段','两座中庭梯同步收头，保留三组折返'),
'C0':('东北核心梯 · 全高剖切','庭院遮挡贯入梯间，侧墙在顶层板面结束','十组折返接通 11 个楼层，顶层侧墙延至屋面板下'),
'C1':('东北六层 · 楼梯井平切','深色庭院体块贯入梯段和出口','留出转身平台，楼梯间向外侧走廊连通'),
'C2':('西南八层 · 楼梯井平切','庭院墙、玻璃及楼梯占用同一范围','四处梯井按各自位置留口，外侧走廊保持贯通'),
'P1':('南入口 · 最外侧竖件','端部下口多出局部台阶，侧面凸块未到墙','顺直梁端，底饰归位。后侧构件接入白墙回折'),
'P2':('南入口东端 · 上部回折','外挑短耳到白墙仍差 382 mm','白墙向后折回承接竖件，前缘的空隙保持开放'),
'P3':('南入口东端 · 下梁交错','短耳伸至一半，离墙 362 mm','去掉无承托的短耳，前端保持错列。上部接点见 P2'),
'P4':('下梁与后横梁 · 局部放大','下梁贯穿后横梁，梁尾进入框料','上下各让出一半，后缘距幕墙框 170 mm'),
'P5':('门厅梁与板底 · 局部放大','梁顶与板底占用同一段高度','板底留出梁窝，梁上方仍有 116 mm 连续板厚'),
'P6':('南入口西端 · 上部回折','与东端对称的短耳也没有抵达墙面','同标高回折贴合，外侧不增设一排竖件'),
'S1':('东侧旋梯 · 中心柱和楼梯口','扇形平台伸入楼板，上端一侧敞开','按圆洞收边，踏板下连续承托。顶层增加临空侧防护'),
'S2':('阅览平台 · 侧梯纵切','三段台阶的外侧扶手在平台处中断','保持原标高和每段十级，平台端部接续。横向入口见现场渲染图'),
'N1':('北平台 · 临边纵切','上层平台在外沿直接终止','细框防护退后 160 mm。护栏形式为推定'),
'N2':('北平台 · 侧边横切','外角没有连续防护','转角回折至翼侧，保持下层通路开放'),
'R1':('南广场 · 室外台阶纵切','原 36 级台阶与踏步前缘','保留原始踏步节奏。灯柱底座见 R2'),
'R2':('南广场 · 最低一组灯柱脚','上下构件在柱脚和踏步中相互穿插','基座嵌入踏面，侧件落于原钢座'),
'G1':('南入口 · 玻璃与墙底','转角处框材与楼板、玻璃相叠','补齐后侧竖框，板边止于回折内壁'),
'G2':('北门 · 拉手背部','把手和门扇之间缺少回接','每根拉手补上两只短臂，接至原玻璃面'),
'D1':('采光顶 · 吊件上端','局部缺失横向龙骨，吊饰上缘悬空','恢复对应龙骨和吊件，玻璃在龙骨处收口'),
'D2':('门厅 · 吊灯固定','灯带距楼板底 130 mm','两处吊点接入板底，灯位和发光面未动'),
'E1':('东侧花格 · 背部细格','部分镂空图案缺少背部支承','增加内衬细格与局部短接片，原纹样不变')}
for s in ['NE','NW','SE','SW']:
 notes['C'+s]=({'NE':'东北','NW':'西北','SE':'东南','SW':'西南'}[s]+'核心梯 · 五至六层','25.16 m 踏面至遮挡仅 0.64 m','原坐标净高 4.532 m，最近上方为上一跑梯板')
def color(i):
 if i in (86,87,88,99):return '#b36b94'
 if i in (89,63,74,80,91,100,3,8,0,31,37,42,48,53,69):return '#78b8ce'
 if i in (34,39,45,49,65,76,112,16,17,23,24,67,113,114) or i>=201:return '#be754d'
 if i in (33,38,47,13,25,50):return '#526d84'
 if i in (27,32,43,77,85,93,102,28,26):return '#c2cccf'
 if i==72:return '#e8b352'
 return '#274451'
def render(code):
 title,pre,post=notes[code];view=data[0][code]
 axis=view['axis'];at=view['at'];x0,y0,x1,y1=view['rect']
 horizontal,vertical=['ZY','XY','XZ'][axis]
 cut=['X','Z','Y'][axis]
 svg=['<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="1250" viewBox="0 0 2000 1250">','<style>text{font-family:"Microsoft YaHei","Noto Sans CJK SC",sans-serif;fill:#172e39} .num{font-family:Consolas,monospace}</style>']
 def add(q):svg.append(q)
 def rect(x,y,w,h,c,r=0):add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
 def line(x,y,X,Y,c,sw=2,dash=''):add(f'<path d="M{x:.2f} {y:.2f}L{X:.2f} {Y:.2f}" stroke="{c}" stroke-width="{sw}" stroke-dasharray="{dash or "none"}" fill="none"/>')
 def label(x,y,t,sz=26,c='#172e39',weight=400,anchor='start',cl=''):add(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{sz}" style="fill:{c}" font-weight="{weight}" class="{cl}">{html.escape(str(t))}</text>')
 rect(0,0,2000,1250,'#f0f3f3')
 label(62,57,'南湖图书馆    /    V35-A     ·     结构专项复核',25,'#246359',600)
 label(60,124,code+'     '+title,47,'#122f38',700)
 label(1935,64,f'{cut} = {at:.3f} m',32,'#163e49',600,'end','num')
 label(1935,117,'平面剖切' if axis==2 else '竖向剖切',25,'#526b73',400,'end')
 for j,stage in enumerate(data):
  left=55+962*j;hdr='#b04e35' if not j else '#006f63'
  rect(left,160,928,950,'#ffffff',14)
  label(left+34,218,'修复前    /    V34-E' if not j else '修复后    /    V35-A',29,hdr,700)
  label(left+34,267,[pre,post][j],23)
  sc=min(797/(x1-x0),696/(y1-y0))
  def u(x):return left+489+(x-(x0+x1)/2)*sc
  def v(y):return 664-(y-(y0+y1)/2)*sc
  def ticks(a,b):
   d=next(k for k in [.05,.10,.20,.25,.5,1,2,3,4,5,10,20] if k>=max((b-a)/7.4, 50/sc))
   return [round(d*k,3) for k in range(ceil(a/d),floor(b/d)+1)]
  for x in ticks(x0,x1):
   line(u(x),v(y0),u(x),v(y1),'#e2e8ea',1.5)
   label(u(x),v(y0)+32,('%g'%x),19,'#5a747e',400,'middle','num')
  for y in ticks(y0,y1):
   line(u(x0),v(y),u(x1),v(y),'#dfe8e8',1.5)
   label(u(x0)-11,v(y)+7,('%g'%y),19,'#5a747e',400,'end','num')
  label(u(x1),v(y0)+66,horizontal+' (m)',19,'#506874',400,'end','num')
  label(u(x0),v(y1)-14,vertical+' (m)',19,'#506874',400,'start','num')
  layers=stage[code]['layers']
  for i in sorted(layers,key=lambda k:(0 if int(k) in [27,32,43,77,85,93,102,99,26] else 2 if int(k) in [39,34,87,88,90,81] else 1)):
   path=''.join('M'+'L'.join(f'{u(x):.3f} {v(y):.3f}' for x,y in pg)+'Z' for pg in layers[i])
   add(f'<path d="{path}" fill-rule="evenodd" fill="{color(int(i))}" stroke="#334e5d" stroke-width=".82" stroke-linejoin="round"/>')
  def measure(x,b,t,st):
   X=u(x);Y=v(b);T=v(t)
   line(X,Y,X,T,hdr,4,'6 3')
   for a in [Y,T]:
    line(X-12,a,X+12,a,hdr,4)
    add(f'<circle cx="{X}" cy="{a}" r="5" fill="{hdr}"/>')
   mx=max(left+30,min(X+17,left+720));my=(Y+T)/2
   rect(mx,my-21,156,42,hdr,6);label(mx+78,my+8,st,22,'white',600,'middle','num')
  if code in ['CNE','CSE','CNW','CSW']:measure(25.2 if code[-1]=='E' else -28.8,25.16,29.69206 if j else 25.8,'4.532 m' if j else '0.640 m')
  if code in ['A1','A2']:
   for x,b,t in ([(-11.98,17,23.38),(-7.60,18.6,21.64)] if code=='A1' else [(-13.369,21,25.77)]):
    if j:measure(x,b,t,f'{t-b:.2f} m')
    else:
     a=21.80 if x==-11.98 else 23.40 if x==-7.6 else 25.8
     add(f'<circle cx="{u(x)}" cy="{v(a)}" r="19" stroke="{hdr}" stroke-width="5" fill="none"/>')
  if code in ['P2','P6'] and j==0:
   d=1 if code=='P2' else -1
   a,b=sorted([12.54*d,12.922*d]);Y=v(-33.47)
   line(u(a),Y,u(b),Y,hdr,5)
   mx=(u(a)+u(b))/2;rect(mx-61,Y-59,122,42,hdr,5)
   label(mx,Y-30,'382 mm',24,'white',700,'middle','num')
 for k,(txt,c) in enumerate([('楼板与墙','#c2cccf'),('梯板与平台','#526d84'),('木构与踏面','#be754d'),('玻璃与采光顶','#78b8ce'),('吊饰与遮挡','#b36b94'),('框、扶手与支座','#274451')]):
  xx=70+k*310;rect(xx,1140,24,24,c,3);label(xx+37,1161,txt,23,'#324851')
 label(68,1212,('左右同尺度   ·   平台测点 X = 15.920 m，沿 X 投影 0.20 m 到此切面。两处净高均量至修后实际通行面。' if code=='A1' else '取自 Blender 实体剖切   ·   左右同尺度   ·   位置为图书馆局部坐标   ·   仅显示剖面相交的相关构件'),22,'#5d747a')
 label(1930,1212,'WHUT    /    NANHU      '+code,22,'#5d747a',600,'end','num')
 add('</svg>');(S/(code+'.svg')).write_text('\n'.join(svg),encoding='utf-8')
for k in data[0]:render(k)
(R/'section-index.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2),encoding='utf-8')
print(len(data[0]),'section pairs')
