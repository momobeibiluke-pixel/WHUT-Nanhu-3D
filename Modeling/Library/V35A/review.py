"""Portable local review. Reads the measured evidence and uses local photography only if available."""
from audit import *
from html import escape
from PIL import ImageDraw, ImageFont
verify()
S=json.loads((R/'section-index.json').read_text(encoding='utf-8-sig'))
site=json.load(open('References/Nanhu/sources.json',encoding='utf-8-sig'))[2]['page']
m={t['id']:t for t in read('cameras')}
shots={k:[*v,m[k]['clay']=='True',*(m[k][i]for i in ('eyeX','eyeY','eyeZ','width','height','verticalFoV'))] for k,v in cameras.items()}
frames={n:[names[n],[x.name for x in sorted((W/'FirstPerson').glob(n+'-*.jpg'))]] for n in names}
frames['Release']=['正式客户端',sorted([x.name for x in (W/'Client').glob('*.jpg')],key=lambda k:int(k[4:-4]))]
payload=json.dumps([shots,S,frames,issues,photos,site],ensure_ascii=False)
links={'after-priority.csv':'七个原坐标','portal-audit.csv':'153 处入口关系','pair-audit.csv':'254 对相交记录','after-levels.csv':'分层净高','after-bearings.csv':'柱脚与支承','after-contacts.csv':'构件接触','screen-seats.csv':'花格逐片','after-routes.csv':'64 条通行','after-barriers.csv':'16 处临边','Walk/markers.csv':'802 个实走点','Walk/checks.txt':'客户端日志摘录','delivery.csv':'交付校验值','cameras.csv':'全部机位','issues.csv':'32 项记录'}
body=(V/'review.html').read_text(encoding='utf-8-sig').replace('__DATA__',payload).replace('__LINKS__',''.join(f'<a href="{k}" target="_blank">{v}</a>'for k,v in links.items()))
(R/'index.html').write_text(body,encoding='utf-8')
md="""# 南湖图书馆 V35-A　结构复验

2026-12-30　｜　原版 d8fc92a　→　模型 58eedec　｜　待人工视觉验收

[打开同机位对照、剖面与实走图库](index.html)　·　[分项表](issues.csv)　·　[第一人称实走](Walk/summary.csv)　·　[构建记录](Walk/checks.txt)

## 先看三处

- [东北梯剖面](Sections/CNE.svg)　四个堵点原踏面仍在 25.16 m。原净高 0.64 m，修后 4.53206 m。四处核心梯均接通十一层。
- [东南中庭剖面](Sections/A1.svg)　对照 035、036、044、047，中庭梯终止于五层。三处按相同 X/Z 复测下方实际通行面，净高为 6.38、3.04、4.77 m。标高变更见[修前](before-priority.csv)与[修后](after-priority.csv)。
- [南门回折](Sections/P2.svg)　[下梁与幕墙](Sections/P4.svg)　上 17 下 16，间距 1.485 m，四根落地柱在同一排。保留可见空隙，137 个接触关系、16 个后退间距符合模型目标。请确认两端回折、吊饰高度和北平台护栏。

## 定位与复验

坐标取图书馆局部坐标，X、Z 为平面，Y 是高度，单位米。下表中的剖面用来定位相邻构件，精确判断请查对应数表。模型数值不能代替现场测量或工程安全鉴定。

| 项 | 部位与坐标 | 原因 | 处理 | 结果 | 对照 |
|---|---|---|---|---|---|
"""
for i,where,cause,fix,result,section,key,raw in issues:
 md+=f'| {i} | {where} | {cause} | {fix} | {result} | [前](Views/Before/{key}.jpg) [后](Views/After/{key}.jpg) [{section}](Sections/{section}.svg) [表]({raw}) |\n'
md+="""
## 看图和复核时注意

- 原模型有 182 组网格。剔除 6 组非闭合植被后，对 176 组闭合源网格做对象间体积相交检查，先排除包围盒重叠厚度小于 0.01 mm 的对，统计体积 ≥ 10⁻⁷ m³ 的组合。修改前 254 对，修后 7 对。数字按对象组合计，同一对内可含多个交点。对照表列原相交包围盒、处理工项和复测结果。闭合组的非流形边、相邻面绕序异常和重复索引三角均为 0。判断不涵盖所有同组内部面或所有像素级闪烁。
- 仍有花池及草地与石材 14/15、14/18、18/26，以及家具和书架 56/57、58/59、58/61、58/62。原有 7 对按范围保留。具体位置、体积见[残留清单](after-intersections.csv)。本版没有改材质、植被、其他建筑或角色操作。
- 第一次检查记录 21,522 个静态测点，其中 1,382 个净高低于 2.20 m。重建后按实际梯段、平台、门口及横向通路取 20,874 点，没有踏面偏差大于 3 mm 或净高低于 2.20 m 的点，最小值 3.02 m。数量变化包含取消错误梯段。另做 10,927 项分件邻接检查与 3,119 项支点检查。接触并不证明实际建筑受力能力。
- Unity 6000.3.31f1 使用原角色控制器，身高 1.62 m、半径 0.238 m、跨级 0.285 m。原 60 条主路线中 24 条受阻，另有 6 次补测下行。现有 64 条通行路线、1,144 个停靠点全部达到，头顶碰撞 0 次。脚下原点逐帧上射的最小值 2.819 m，与按三角面静态采点的位置和时刻不同。另有 16 处临边推碰、8 条侧向通路、正门三种天气开关测试。后台窗口失焦时曾暂停输入，复测工具恢复输入后通过，正式版未改暂停逻辑。
- 单独的验证客户端用测试输入经过自由漫游的正常移动、重力和碰撞逻辑，固定每秒 60 步。每条路线在起点定位一次，之后连续上楼并折返。累计 67,310 步，十条路线 802 个点全部着地。非旋梯标高差最大 0.025 m。旋梯路径按弧线插值，途中最大高差 0.170 m，楼层平台约 0.025 m。验证客户端和正式版分开，后者已完成启动、跳跃、冲刺与自动门测试。
- 单独的固定机位可在错误梯段移除后悬在空中，部分近景紧贴栏杆。行人视角请切换到实走页。95 组机位和 32 组灰模只按同一套相机比较。亮度、饰面、环境留给其他阶段。
- 对照照片在本机原缓存目录 .git/ref32 下，页面仅本地引用，不将原图写入版本库。局部连接尺寸据原模型与照片的可见关系推定。平台栏板、吊件和背面接法仍需近照或人工视觉确认。
"""
md+=f'\n[设计院项目图片及图纸出处]({site})\n\n'
for k,(title,key,note)in photos.items():md+=f'- 参考 {k:03} · g{k}.jpg　{title}　{note} [当前视角](Views/After/{key}.jpg)\n'
md+="""
010 标定机位 (0, 7.88, −52.50)，垂直视场 61.38°，1700 × 1211，主点约 (829,1054)。003、029、017 为近似机位。不得将镜头差异解释为实物尺寸。

## 迭代与交接

1. 原版复现堵塞、余量和构件交叠，保留原版模型、角色及客户端。核查楼层、入口端头与留空后，先改中庭、四座核心梯，再改次梯与门廊。前三轮对象相交记录从 254 降至 160、144、97，对应原始表保存在 [Iterations](Iterations/)。
2. 第一轮处理后仍发现柱脚和栏杆衔接问题。复查补齐楼板支承、顶层安全边界、幕墙角部、灯和柱脚。第七次记录仍有 23 对，最后再处理花格支承、门头和屋面收边，留下 7 对限定范围外的记录。拍摄完整终版后执行通行与独立客户端测试。
3. 主场景 Assets/NanhuBlender27.unity 与漫游 Assets/NanhuWalk.unity 分别更新 106 处渲染网格，漫游另更新 75 处碰撞网格。原控制脚本和碰撞启用状态不变。新版模型在 Modeling/Library/V35A/NanhuLibrary.blend，Unity 网格 Library35A.asset。旧版 d8fc92a 和 WalkPlayer-Free 保留。
4. 人工复核建议先看原堵点、南门两端与北平台，再走一次核心梯，确认后决定下一步。没有更新远程分支。
"""
md+='\n'+'　·　'.join(f'[{v}]({k})'for k,v in links.items())+'\n'
(R/'REPORT.md').write_text(md,encoding='utf-8')
# Contact sheets made from unaltered 1:1 crops, paired by exact pixel bounds.
C=R/'Details';C.mkdir(exist_ok=True)
for key,box,title in [('coreNE',(430,0,1470,600),'东北核心梯　原 0.64 米堵点'),('well',(430,0,1470,600),'中庭末跑　吊饰与采光顶'),('eastUpper',(420,260,1460,860),'南门东端　白墙回折与柱端'),('rearBind',(460,150,1500,750),'下梁末端　后横梁与幕墙'),('bay',(690,440,1730,1040),'阅览平台　横向通道'),('northHead',(470,290,1510,890),'北门　拉手连接件'),('northEdge',(20,270,1060,870),'北平台　临边防护待确认')]:
 out=Image.new('RGB',(2160,792),'#edf2f1');d=ImageDraw.Draw(out)
 def txt(x,y,t,size,c,b=False):d.text((x,y),t,fill=c,font=ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd'if b else '')+'.ttc',size))
 txt(28,15,title,42,'#183239',True);txt(1638,29,'南湖图书馆    /    V35-A     结构复验',26,'#177066')
 for n,tag in enumerate(['Before','After']):
  off=28+1064*n;txt(off,87,['修前     V34-E','修后     V35-A'][n],26,['#9b5039','#086858'][n],True)
  with Image.open(R/'Views'/tag/(key+'.jpg'))as im:out.paste(im.crop(box),(off,135))
 txt(28,747,f'Unity   ·   {key}    /    1 : 1 原像素取窗    ({box[0]}, {box[1]}) – ({box[2]}, {box[3]})',22,'#485e65')
 out.save(C/(key+'.png'))
