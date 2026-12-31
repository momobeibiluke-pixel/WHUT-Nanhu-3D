# 南湖图书馆 V34-D · 待视觉验收

基线 d2ac847，Unity 运行时修改和截图 ce4a32e。保留 B 入口几何、C 建筑比例与探针。独立工程副本复测，未覆盖用户的 EXE、Blender 源文件或实拍原片。

[36 组 C/D 同机位图和 6 组原像素裁切](pairs.md) · 本地打开 index.html 拖动滑块。以下实拍按构件及方向对应，视角和光照有差异。

|已有参考|C|D|
|---|---|---|
|![中庭](../../../../References/Nanhu/refs/09.jpg)|![C](C-atrium.jpg)|![D](D-atrium.jpg)|
|![北向轴线](../../../../References/Nanhu/refs/01.jpg)|![C](C-square.jpg)|![D](D-square.jpg)|
|![台座](../../../../References/Nanhu/refs/05.jpg)|![C](../C/C-public05.jpg)|![D](D-public05.jpg)|
|![内廊](../../../../References/Nanhu/refs/13.jpg)|![C](C-westIn.jpg)|![D](D-westIn.jpg)|

## 检查与返工

1. [中庭仰看](D-inside.jpg)。源模型含顶面散射层、竖向吊片和纹样。撤掉三者的绿色自发光，分开处理散射顶和半透明吊片，侧看增强反射。保留实拍的灰绿色。[屋顶反查](D-court.jpg)已无大面积绿光。吊片交叉处仍受透明排序限制。
2. [南向初轮](trial-road.jpg)道路外树干排成直线。[第二轮](second-road.jpg)增加高低错落和林下层，再将原有湿铺装效果限制在人行区，避免横跨车道及草地。[终稿](D-road.jpg) · [斜看](D-cross.jpg)。远处估算楼体调低白度，仍能看见简化轮廓，远景未逐栋实测。
3. 北广场按 01 的中央暖色铺装、两侧树带和轴线关系调整。[首轮](trial-northW.jpg)横向步道过白。[复测](second-northBed.jpg)低灌木像从硬地穿出，按 Green48/49 边界补土层与边缘。[终稿](D-northBed.jpg) · [座椅](D-northSeat.jpg)。六组花池及座凳设碰撞。绿化位置与设施尺寸为估配，不能据此推定现场数量。
4. 复用[现有授权贴图](../../../../Modeling/Library/V29/LICENSES.md)，叶簇按枝向分散，变化树高、偏冠、分枝和下层灌木。近距离侧视发现叶片贴近视点，缩小临路枝叶。[返工前](second-trees.jpg) · [返工后](D-trees.jpg)。树形仍有相似，西侧近灌木的视线遮挡保留在对照中。
5. [西廊桌边](D-book.jpg)与[东廊](D-eastDesk.jpg)沿 V33 的 36 张桌、144 把椅子增加桌缘、座下框和靠垫，改木面、织物与金属，少量桌面放书。保留走道宽度。参考 13 用于天花与窗墙明暗，家具为设计推定，端墙仍偏空。
6. [台座近景](D-under.jpg)将深色底座改为暖灰石面，补局部反弹光，保持悬挑和阴影边界。南立面远看见 [D-south](D-south.jpg)。

## 漫游复查

南门通道中线相对平台高 1.65 m，每隔 45° 转向。首测贴近柱边，复拍移动到中线，保留构件遮挡。

|朝门|右前|右|右后|
|---|---|---|---|
|![0](tour-turn0.jpg)|![1](tour-turn1.jpg)|![2](tour-turn2.jpg)|![3](tour-turn3.jpg)|
|回望|左后|左|左前|
|![4](tour-turn4.jpg)|![5](tour-turn5.jpg)|![6](tour-turn6.jpg)|![7](tour-turn7.jpg)|

[北侧步道](tour-northClear.jpg) · [西侧步道](tour-westClear.jpg) · [独立客户端上阶](D-150.jpg) · [门前](D-778.jpg) · [转身](D-1000.jpg)

独立客户端 1280×720 固定路线各 987 帧，915 帧切第三人称，其余截图为第一人称。D 全程接地，无侧撞。帧耗时中位数从 3.668 到 3.843 ms，P95 从 4.242 到 4.202 ms，D 峰值 79.647 ms。单次离屏采样不代表实际游玩帧率。另在运行模式下复测东西内廊、北侧通道及三种天气自动门进出关合。[结果](results.json) · [采样](D.csv)

复现使用 [ReviewC](../../../../Modeling/Library/V34/ReviewC.cs.txt)，主场景用 [31 个机位](../../../../Modeling/Library/V34/posesD.txt) 输出 originalD 和 finalD，漫游场景加 -tour29 用 [10 个补充视角](../../../../Modeling/Library/V34/tourD.txt) 输出 tourD。灰模沿用前 22 机位抽查，见 [中庭](clay-inside.jpg) 和 [内廊](clay-westIn.jpg)。[整理脚本](../../../../Modeling/Library/V34/collectD.py) 读取各轮截图和日志。下一步等待人工确认树形、广场设施和中庭颜色。
