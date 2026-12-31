# 南湖图书馆 V35-A　结构复验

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
| A01 | 东南中庭踏步 · X 15.72 / Z −11.98 | 重复向上生成了一层，Y 21.80 踏面位于吊饰内。 | 中庭梯止于五层，保留通往六层的核心梯。调整邻梯吊饰底边。 | 同 X/Z 现存踏面 Y 17.00，至下缘 23.38 净高 6.38 m。 | [前](Views/Before/atrium-SE.jpg) [后](Views/After/atrium-SE.jpg) [A1](Sections/A1.svg) [表](after-priority.csv) |
| A02 | 东南中庭半平台 · X 15.92 / Z −7.60 | Y 23.40 的错误平台穿入吊饰。 | 恢复实际折返层数，保留下方平台和两侧扶手。 | 现平台 Y 18.60，净高 3.04 m。剖面标注沿 X 投影 0.20 m。 | [前](Views/Before/landing.jpg) [后](Views/After/landing.jpg) [A1](Sections/A1.svg) [表](after-priority.csv) |
| A03 | 采光顶 · X 17.61 / Z −13.369 | 原末级 Y 25.80 落在采光顶中。 | 撤去错误的五至六层两跑与平台，五层末端接回廊并封护临空侧。 | 同 X/Z 末级 Y 21.00，顶下皮 Y 25.77，净高 4.77 m。 | [前](Views/Before/well.jpg) [后](Views/After/well.jpg) [A2](Sections/A2.svg) [表](after-priority.csv) |
| A04 | 西北与东南 · 中心 X ±16.65 / Z ∓13.50 至 ∓6.7 | 同一生成规则在两处多出梯段，底面和栏杆穿过踏面。 | 重建两处各三组折返、连续梯板、半平台及两侧扶手，落在 6、11.4、16.2、21 m。 | 两条独立往返均 23/23 个检查点着地，顶层临边推碰有效。 | [前](Views/Before/atrium-NW.jpg) [后](Views/After/atrium-NW.jpg) [A4](Sections/A4.svg) [表](Walk/markers.csv) |
| A05 | 两端各四件 · X ±14.60、±18.25 / Z ∓10.65、∓7.10 | 统一底标高忽略楼梯上行轮廓，纹饰与背板相叠。 | 77 件均保留。四件底边提高 2.40 m，另四件提高 0.66 m，纹饰整件上移，顶部仍固定。 | 四层回跑最小静态净高 3.02 m。梯段与 86–90 号网格无超阈值体积相交。高度为模型推定。 | [前](Views/Before/baffle.jpg) [后](Views/After/baffle.jpg) [A3](Sections/A3.svg) [表](after-levels.csv) |
| A06 | 天窗横档 · Z −10.43、−4.47、−2.98 / Y 约 25.46 | 缺三根横档，44 个吊点上方没有对应支座。 | 按既有网格间距补档和吊点，玻璃在龙骨处留槽，侧边接回主框。 | 支点、吊饰及相邻框组通过接触复测。承托形式按原格网推定。 | [前](Views/Before/hanger.jpg) [后](Views/After/hanger.jpg) [D1](Sections/D1.svg) [表](after-contacts.csv) |
| A07 | 采光顶临边 · Z ±13.62 至 ±13.75 / Y 25.80 | 周边立柱脚高出平台约 20 mm，框和板边相交。 | 逐站补齐脚部到平台的实接面，龙骨、玻璃、板边分开收口。 | 灯井边界推碰通过，平台与框无超阈值相交。 | [前](Views/Before/sky.jpg) [后](Views/After/sky.jpg) [D1](Sections/D1.svg) [表](after-barriers.csv) |
| C01 | 东北 · X 25.20 / Z 16.52 / Y 25.16 | 上庭遮挡块从 25.80 m 起侵入楼梯，净高 0.64 m。 | 按梯井轮廓重做洞口，墙、框、玻璃离开梯段和平台。 | 保留原踏面，净高 4.53206 m。往返、11 层出口和顶层护栏通过。 | [前](Views/Before/coreNE.jpg) [后](Views/After/coreNE.jpg) [CNE](Sections/CNE.svg) [表](after-priority.csv) |
| C02 | 东南 · X 25.20 / Z −14.88 / Y 25.16 | 上庭遮挡块占用梯井，净高 0.64 m。 | 对南侧对应洞口重做板边和墙边支承。 | 原踏面净高 4.53206 m。往返、11 层出口和顶层护栏通过。 | [前](Views/Before/coreSE.jpg) [后](Views/After/coreSE.jpg) [CSE](Sections/CSE.svg) [表](after-priority.csv) |
| C03 | 西北 · X −28.80 / Z 16.52 / Y 25.16 | 上庭遮挡进入梯段，净高 0.64 m。 | 按西侧井位单独留出转折空间，保留两侧承托。 | 原踏面净高 4.53206 m。往返、11 层出口和顶层护栏通过。 | [前](Views/Before/coreNW.jpg) [后](Views/After/coreNW.jpg) [CNW](Sections/CNW.svg) [表](after-priority.csv) |
| C04 | 西南 · X −28.80 / Z −14.88 / Y 25.16 | 上庭遮挡进入梯段，净高 0.64 m。 | 对西侧镜像洞口分层退墙、分框和收板。 | 原踏面净高 4.53206 m。往返、11 层出口和顶层护栏通过。 | [前](Views/Before/coreSW.jpg) [后](Views/After/coreSW.jpg) [CSW](Sections/CSW.svg) [表](after-priority.csv) |
| C05 | 四井 · X ±27 / Z ±15.70 / Y 0–49.8 | 板边、深色带、玻璃挤占通廊。东侧两井六至十一层的 12 处出口实走受阻。 | 分开庭院外壳与梯井通道，重做转身平台边、门口和通往走廊的侧向出口。 | 四井共 44 次出梯再返回均到达。六层和八层见 C1、C2。 | [前](Views/Before/exitN.jpg) [后](Views/After/exitN.jpg) [C1](Sections/C1.svg) [表](after-routes.csv) |
| C06 | 核心梯 · 例 X −28.9825 / Z −17.245 / Y 0.84 | 原 440 个立柱脚检查项存在间隙，例点悬高 36.081 mm。扶手、踏步也互穿。 | 重建承梯斜板、踏板、柱脚鞋、平台转角及连续扶手，保留层高。 | 新拓扑中 1,532 项核心梯栏柱支座通过，详见坐标表。 | [前](Views/Before/coreGuard.jpg) [后](Views/After/coreGuard.jpg) [C0](Sections/C0.svg) [表](after-bearings.csv) |
| C07 | 四座顶层梯间 · Y 49.8 至 54.31 | 原顶层侧墙停在楼面，墙板、服务井与屋顶构件局部穿插。 | 将梯间侧墙上接至顶板底，设备井在檐下止口，转角留足通行面。 | 全部顶层可进出。四处顶层临边测试通过，井墙与顶板无超阈值相交。 | [前](Views/Before/coreEnd.jpg) [后](Views/After/coreEnd.jpg) [C0](Sections/C0.svg) [表](after-barriers.csv) |
| P01 | 两端上柱及回折 01 / 17 · X ±11.88 / Y 19.26–25.44 | 短耳伸到一半，距白墙仍有 382 mm，端底局部凸阶。 | 顺直端部并归位底饰，后侧白墙折回承托。保留外侧前缘约 670 mm 空隙。 | 两端上回折对墙距离均为 0，17 个柱头、回折和下饰接点已复核。 | [前](Views/Before/eastUpper.jpg) [后](Views/After/eastUpper.jpg) [P2](Sections/P2.svg) [表](after-portal.csv) |
| P02 | 中柱 01 / 13 · X ±11.88 / Z −33.83 至 −33.086 | 旧短耳离墙 362 mm，下段突出，前后层次不清。 | 重做后侧贴接，保留交错下垂段。下端悬出长度按 010、029 的相对遮挡推断。 | 两端后侧接墙，前下部不填实。西侧上部对照见 P6。 | [前](Views/Before/westBearing.jpg) [后](Views/After/westBearing.jpg) [P3](Sections/P3.svg) [表](after-portal.csv) |
| P03 | 下梁 01–16 · 中心 X −11.1375 至 11.1375 / Y 15.10–15.844 | 下梁与后横梁贯穿，尾部占用幕墙框，横梁两侧离墙约 702 mm。 | 16 处重做上下相让的搭接，后横梁两端接回侧墙，梁尾退到 Z −27.07。 | 16 处接触无叠体，梁尾至幕墙框各留 170 mm，4 个横梁端点接墙。 | [前](Views/Before/rearBind.jpg) [后](Views/After/rearBind.jpg) [P4](Sections/P4.svg) [表](after-portal.csv) |
| P04 | 四根落地柱 · X ±4.455、±5.94 / Z −33.458 / Y 6.0 | 四根柱侧与两根门厅梁有 1.5 mm 缝，梁顶与楼板重叠。 | 保留四柱同排，梁接实柱身，板底开两处梁窝。 | 四个柱脚及四处柱梁贴合，梁窝上方连续板厚 116 mm。 | [前](Views/Before/postBase.jpg) [后](Views/After/postBase.jpg) [P5](Sections/P5.svg) [表](after-portal.csv) |
| P05 | 南端白墙与玻璃 · X ±12.252 至 ±22.395 / Y 11.4–25.44 | 第一道肋和下口突然终止，玻璃顶与框交叠。 | 参考 003 的带状变化和 029 近端侧影做有深度的退台、斜收与回折，补齐框料。 | 两处边框接墙，玻璃与框无叠体。首肋深度与隐蔽墙后做法需目视确认。 | [前](Views/Before/foldE.jpg) [后](Views/After/foldE.jpg) [G1](Sections/G1.svg) [表](after-portal.csv) |
| P06 | 南门活动扇 · X 约 0 / Z −27 / Y 6 | 框槽、门垫与门扇或门头重叠。 | 按扇体原边界让开静态框槽和地垫，保留自动门脚本。 | 日间、暮色、雨天均可进门、内侧关门、出门、外侧关门。 | [前](Views/Before/doorJamb.jpg) [后](Views/After/doorJamb.jpg) [G1](Sections/G1.svg) [表](Walk/checks.txt) |
| S01 | 两座旋梯 · 轴 X ±26.60 / Z ±3.90 / Y 6–21 | 扇形部件插入楼板，上层缺端部防护，栏杆和梯面交叉。 | 按圆洞重做承托、扇形踏面、柱头和止端扶手，平台贴板边。 | 两路各 207/207 个检查点通过。临空侧推碰无跌落。 | [前](Views/Before/spiralEdge.jpg) [后](Views/After/spiralEdge.jpg) [S1](Sections/S1.svg) [表](Walk/summary.csv) |
| S02 | 阅览区双侧 · X ±12.62 至 ±13.18 / Z 约 −5.65、3.35、12.35 | 两侧木挡板封死三层平台入口，原六处横向路线全受阻。 | 每处开通 1.55 m 宽侧向通道，灯条和内衬同步退让。 | 全部六处均进入并原路返回。三级高度为 1.5、3.0、4.5 m。 | [前](Views/Before/bay.jpg) [后](Views/After/bay.jpg) [S2](Sections/S2.svg) [表](after-routes.csv) |
| S03 | 阅览区外缘 · X ±15.09 / Z −13.50 至 13.418 | 扶手在平台处间断，末端临空。 | 保留每段十级，外侧扶手跨平台接续，最高一级回折，五金与木板分槽。 | 东西侧梯往返和两处临边阻挡通过。 | [前](Views/Before/reading.jpg) [后](Views/After/reading.jpg) [S2](Sections/S2.svg) [表](after-barriers.csv) |
| N01 | 北平台 · X ±22.34 / Z 36.095–45.055 / Y 6.1 | 上层外沿与翼部平台未设连续临边防护。 | 沿原平台向内退 160 mm，接续细框玻璃栏板，翼部留出横向通廊。 | 正沿、两侧和两翼 5 处推碰通过。样式和位置为推定，需人工确认。 | [前](Views/Before/northEdge.jpg) [后](Views/After/northEdge.jpg) [N1](Sections/N1.svg) [表](after-barriers.csv) |
| N02 | 北门 · X ±1.1 附近 / Z 32.66 / Y 6.8–7.94 | 拉手背后缺少回接，玻璃、门头和地垫相交。 | 按原四根拉手各设上下两只连接臂，门扇、门头和玻璃各自收口。 | 把手臂接至原玻璃，框组无超阈值相交。北门五金为静态件，未增加开门功能。 | [前](Views/Before/northHead.jpg) [后](Views/After/northHead.jpg) [G2](Sections/G2.svg) [表](after-contacts.csv) |
| N03 | 北门构架 · X ±11.10 / Z 36.7 / Y 15.32–16.11 | 端饰与背板相隔 4 mm，梁脚和台面相叠。 | 将浮离纹样退回背板，梁脚止于石材面，灯头留窝。 | 端饰组参与接触检查，76、77 号构件不再叠体。 | [前](Views/Before/northPier.jpg) [后](Views/After/northPier.jpg) [N2](Sections/N2.svg) [表](after-contacts.csv) |
| R01 | 南广场 · X 约 ±9.2 / Z −51.84 至 −36.44 | 14 组灯柱的钢座、两侧件、灯片与踏面互相贯穿。 | 保留 36 级踏步，按原钢座留 24 mm 浅窝，侧件和灯片贴座。 | 钢座与踏面无叠体，两侧外梯往返测试通过。 | [前](Views/Before/southFoot.jpg) [后](Views/After/southFoot.jpg) [R2](Sections/R2.svg) [表](after-routes.csv) |
| G01 | 外立面 · X ±38.6、Z 约 ±32.5 的转角及檐口 | 幕墙角部框、玻璃、檐线与屋面板同占一段体积。 | 重分转角边框，玻璃和横料止于立柱面，压顶在外壳内收口。 | 对应对象对无超阈值叠体。东西侧各有一条连续外廊实走，未覆盖每扇窗视线。 | [前](Views/Before/westSoffit.jpg) [后](Views/After/westSoffit.jpg) [G1](Sections/G1.svg) [表](pair-audit.csv) |
| G02 | 中庭回廊与结构柱 · X ±36 / Z ±29 内 | 扶手、框与栏板相互穿插，楼板和柱头需复核。 | 扶手、杆、玻璃逐层让接，按上下承托面复核柱脚。 | 436 项建筑柱、24 项外侧木柱与 2,659 项栏杆支点检查通过。 | [前](Views/Before/gallery.jpg) [后](Views/After/gallery.jpg) [C0](Sections/C0.svg) [表](after-bearings.csv) |
| D01 | 南门厅灯带 · X ±13 / Z −26.73 至 −15.65 | 78 根灯具在板底下方约 130 mm，缺少固定件。 | 每根补两只吊点，接至 Y 11.11 或 15.91 板底，发光面不动。 | 156 个连接段已生成，灯具、门头及板底无超阈值叠体。 | [前](Views/Before/lights.jpg) [后](Views/After/lights.jpg) [D2](Sections/D2.svg) [表](after-contacts.csv) |
| E01 | 东、西花格 · X 约 ±42 / Y 约 21–54.6 | 820 片中有 278 片没有直接落到原框，面板、框和支架局部相交。 | 保留原纹样。542 片接原框，207 片接背肋，71 片加短接片。 | 逐片复核，820 片均有支点，接片尺寸与背部构造为推定。 | [前](Views/Before/eastSeat.jpg) [后](Views/After/eastSeat.jpg) [E1](Sections/E1.svg) [表](screen-seats.csv) |
| D02 | 上庭屋面 · Z ±17.98 / Y 54.83 | 两条长底槽与支承面之间有 10 mm 阴影缝，墙与收边穿插。 | 把底槽下缘接至原承托高度，屋面板及收边留开既有树池。 | 底槽下缘回到 54.83 m，轮廓与树池保留。该标高仅几何复核。 | [前](Views/Before/courtReturn.jpg) [后](Views/After/courtReturn.jpg) [C0](Sections/C0.svg) [表](after-objects.csv) |

## 看图和复核时注意

- 原模型有 182 组网格。剔除 6 组非闭合植被后，对 176 组闭合源网格做对象间体积相交检查，先排除包围盒重叠厚度小于 0.01 mm 的对，统计体积 ≥ 10⁻⁷ m³ 的组合。修改前 254 对，修后 7 对。数字按对象组合计，同一对内可含多个交点。对照表列原相交包围盒、处理工项和复测结果。闭合组的非流形边、相邻面绕序异常和重复索引三角均为 0。判断不涵盖所有同组内部面或所有像素级闪烁。
- 仍有花池及草地与石材 14/15、14/18、18/26，以及家具和书架 56/57、58/59、58/61、58/62。原有 7 对按范围保留。具体位置、体积见[残留清单](after-intersections.csv)。本版没有改材质、植被、其他建筑或角色操作。
- 第一次检查记录 21,522 个静态测点，其中 1,382 个净高低于 2.20 m。重建后按实际梯段、平台、门口及横向通路取 20,874 点，没有踏面偏差大于 3 mm 或净高低于 2.20 m 的点，最小值 3.02 m。数量变化包含取消错误梯段。另做 10,927 项分件邻接检查与 3,119 项支点检查。接触并不证明实际建筑受力能力。
- Unity 6000.3.31f1 使用原角色控制器，身高 1.62 m、半径 0.238 m、跨级 0.285 m。原 60 条主路线中 24 条受阻，另有 6 次补测下行。现有 64 条通行路线、1,144 个停靠点全部达到，头顶碰撞 0 次。脚下原点逐帧上射的最小值 2.819 m，与按三角面静态采点的位置和时刻不同。另有 16 处临边推碰、8 条侧向通路、正门三种天气开关测试。后台窗口失焦时曾暂停输入，复测工具恢复输入后通过，正式版未改暂停逻辑。
- 单独的验证客户端用测试输入经过自由漫游的正常移动、重力和碰撞逻辑，固定每秒 60 步。每条路线在起点定位一次，之后连续上楼并折返。累计 67,310 步，十条路线 802 个点全部着地。非旋梯标高差最大 0.025 m。旋梯路径按弧线插值，途中最大高差 0.170 m，楼层平台约 0.025 m。验证客户端和正式版分开，后者已完成启动、跳跃、冲刺与自动门测试。
- 单独的固定机位可在错误梯段移除后悬在空中，部分近景紧贴栏杆。行人视角请切换到实走页。95 组机位和 32 组灰模只按同一套相机比较。亮度、饰面、环境留给其他阶段。
- 对照照片在本机原缓存目录 .git/ref32 下，页面仅本地引用，不将原图写入版本库。局部连接尺寸据原模型与照片的可见关系推定。平台栏板、吊件和背面接法仍需近照或人工视觉确认。

[设计院项目图片及图纸出处](https://www.gooood.cn/library-of-south-lake-campus-of-wuhan-university-of-technology-china-by-architectural-design-and-research-institute-of-scut.htm)

- 参考 003 · g3.jpg　南立面正视　对齐南门中轴、两侧白墙开口和挑檐。可判梁架宽度、端部留空与白墙变化。镜头和前景有差异，台阶与树木不用于定尺。 [当前视角](Views/After/ref003.jpg)
- 参考 010 · g10.jpg　门廊正视　用立柱中心、上下梁端和玻璃横梁校准。17 根上排和 16 根下排错半格，四根长柱处于同一排。馆名遮挡、墙面亮度和取景高度与原片仍有差别。 [当前视角](Views/After/fit.jpg)
- 参考 029 · g29.jpg　南门斜侧　看外侧下垂端、前缘负空间、后退的白色窗带和上下遮挡。墙后承托、槽深与梁尾不可见，不能由照片直接定尺。 [当前视角](Views/After/ref029.jpg)
- 参考 017 · g17.jpg　中庭与阅览平台　看吊饰与梯段的前后关系及侧向开口。机位近似，吊饰实际高度和幕墙外景没有现场测量。 [当前视角](Views/After/ref017.jpg)
- 参考 032 · g32.jpg　阅览区平面　用中轴和台阶两翼定位两侧通路。踏面与侧向开口尺寸为项目模型读数。 [当前视角](Views/After/reading.jpg)
- 参考 035 · g35.jpg　中庭上层平面　和 036 连读，核对梯段停止的楼层与平台位置。 [当前视角](Views/After/atrTop.jpg)
- 参考 036 · g36.jpg　采光顶层平面　采光顶覆盖中庭。与 035、044、047 互证，不在采光顶上另开两座楼梯洞。 [当前视角](Views/After/sky.jpg)
- 参考 044 · g44.jpg　中庭剖面　核对吊饰下方通行空间和楼层关系。图纸没有给出每个吊件的固定方式。 [当前视角](Views/After/atrSide.jpg)
- 参考 047 · g47.jpg　横剖与采光顶　确认连续采光顶和中庭开口。灯片、龙骨连接和收边为模型内合理化。 [当前视角](Views/After/well.jpg)
- 参考 008 · g8.jpg　北侧外观　核对上层外挑平台与下层的关系。细框防护的材料、退距和转角仍需近照。 [当前视角](Views/After/northEdge.jpg)
- 参考 043 · g43.jpg　北侧构图及平台　核对两端翼部和上层平台范围。仅用于外轮廓判断，护栏样式暂定。 [当前视角](Views/After/northOrtho.jpg)

010 标定机位 (0, 7.88, −52.50)，垂直视场 61.38°，1700 × 1211，主点约 (829,1054)。003、029、017 为近似机位。不得将镜头差异解释为实物尺寸。

## 迭代与交接

1. 原版复现堵塞、余量和构件交叠，保留原版模型、角色及客户端。核查楼层、入口端头与留空后，先改中庭、四座核心梯，再改次梯与门廊。前三轮对象相交记录从 254 降至 160、144、97，对应原始表保存在 [Iterations](Iterations/)。
2. 第一轮处理后仍发现柱脚和栏杆衔接问题。复查补齐楼板支承、顶层安全边界、幕墙角部、灯和柱脚。第七次记录仍有 23 对，最后再处理花格支承、门头和屋面收边，留下 7 对限定范围外的记录。拍摄完整终版后执行通行与独立客户端测试。
3. 主场景 Assets/NanhuBlender27.unity 与漫游 Assets/NanhuWalk.unity 分别更新 106 处渲染网格，漫游另更新 75 处碰撞网格。原控制脚本和碰撞启用状态不变。新版模型在 Modeling/Library/V35A/NanhuLibrary.blend，Unity 网格 Library35A.asset。旧版 d8fc92a 和 WalkPlayer-Free 保留。
4. 人工复核建议先看原堵点、南门两端与北平台，再走一次核心梯，确认后决定下一步。没有更新远程分支。

[七个原坐标](after-priority.csv)　·　[153 处入口关系](portal-audit.csv)　·　[254 对相交记录](pair-audit.csv)　·　[分层净高](after-levels.csv)　·　[柱脚与支承](after-bearings.csv)　·　[构件接触](after-contacts.csv)　·　[花格逐片](screen-seats.csv)　·　[64 条通行](after-routes.csv)　·　[16 处临边](after-barriers.csv)　·　[802 个实走点](Walk/markers.csv)　·　[客户端日志摘录](Walk/checks.txt)　·　[交付校验值](delivery.csv)　·　[全部机位](cameras.csv)　·　[32 项记录](issues.csv)
