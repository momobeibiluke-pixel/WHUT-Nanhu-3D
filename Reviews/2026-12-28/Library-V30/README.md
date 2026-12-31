# 南湖图书馆 V30 ｜ 构件连接复查

[打开 40 组前后对比，点击查看原图](index.html) · [修复前数据](before.csv) · [修复后数据](after.csv) · [相机参数](../../../Modeling/Library/V30/views30.txt)

|复现机位|V29 修复前|V30 修复后|
|---|---|---|
|馆名左侧斜看|![前](before-photo1.jpg)|![后](after-photo1.jpg)|
|南入口东侧仰看|![前](before-photo2.jpg)|![后](after-photo2.jpg)|

两张来图没有相机参数，按字框、梁端、幕墙和柱顶的相对位置拟合。每一对复用同一台 Unity 相机的位姿、视场角、画幅和晴天设置。第一组 2160 × 1322，第二组 2160 × 1602。另有 38 组 1920 × 1080，包含第二组的宽幅画面。外圈和入口平台按站立高度布置，节点另设高位特写。环绕检查采用离散机位。

## 发现与修复

|部位|原状与处理|复查图|
|---|---|---|
|館名字面|V28 的 sign() 让内芯朝外多出 44 mm。沿原字形投影重建 33 mm 边框、侧壁与凹底，内芯退至边框后 22 mm，加 5 mm 倒角。字形排布、背面和边框前沿不动。参考[入口照片](../../../References/Nanhu/refs/05.jpg)，深度是视觉试定值。|[斜看](after-photo1.jpg) · [正看](after-sign.jpg)|
|南入口两侧|旧侧板与壳体错开 78 mm，叠接区在仰视时露出窄条。拆掉重复部分，侧壁和门头并入连续白壳，玻璃边框随洞口收齐。保留真实阴影与表面分缝。|[东](after-photo2.jpg) · [西](after-seam4.jpg)|
|顶棚与入口装饰|17 根上部竖件顶端标高从 25.21 m 调至 25.44 m，逐根向上射线测得顶面与壳体底面相接，误差在 0.1 mm 内。合并重复梁段。|[仰看](after-upper.jpg) · [斜看](after-joint.jpg)|
|柱与幕墙|南侧柱后缘补足 50 mm，东西柱退至玻璃外沿。北入口柱头和框料按实际檐底截齐。|[南](after-col.jpg) · [北](after-northTop.jpg)|
|玻璃转角与檐口|侧幕墙和框架上下端统一至 11.40、59.40 m。南北玻璃延至转角，侧面端部退让，门厅窗框裁去柱墙内重叠部分。保留共享玻璃材质。|[转角](after-glass.jpg) · [楼板](after-slab.jpg) · [高窗](after-topGlass.jpg)|
|楼板与台阶|按原平面轮廓重建楼板，裁掉板内柱段和踏步内部交界面。顶阶从 6.01 m 收至平台 6.00 m。外沿基座下接场地，台阶与种植池相交处裁切，草皮加厚至支承面。|[台阶](after-stair.jpg) · [北台基](after-northBase.jpg) · [南台基](after-southBase.jpg)|
|栏杆与屋面|七组扶手及支撑封端，五组双面共面玻璃沿原轴线改成 10 mm 实体，边缘倒角 1 mm。合并屋面与庭院重复边界，裁去板内交叠。|[栏杆](after-handrail.jpg) · [屋顶](after-roof.jpg) · [庭院](after-court.jpg)|
|铜屏与重复单元|沿原有镂空轮廓重建两侧铜屏，消除分块内部的重合面。另两批格件在三角形序列中间断开，按完整棱柱重新分组。|[东](after-eastScreen.jpg) · [西](after-westScreen.jpg)|

## 验证与边界

- Blender 5.2.6 重新打开成品，实测边框和凹底的 Y 坐标为 −40.655 和 −40.633 m。外壳包围盒保持 X ±42.38、Y ±36.215、Z 11.40 至 59.40 m。
- 182 组基础网格的非流形边合计从 43,151 降到 22,668，剩余全部属于六组有意开放的植被片。按同组相同顶点索引统计，重复面从 6,144 降至 0。176 组非植被网格应用修改器后均通过边连通、绕向和正体积检查。该统计不能排除所有跨对象相交、近共面闪烁或其他光照下的色差。
- Unity 6000.3.31f1 两个场景逐行对比，各仅改变 86 条 MeshFilter 网格引用。对应三角面由 384,480 增至 473,592。保留原有简化碰撞体、交互、材质和变换。当前编辑器重新加载 NanhuBlender27 后数得 86 条新版引用。
- NanhuWalk 运行角色控制器，三种天气各执行一次进门、馆内关门、出门、门扇复位，均通过。[记录 0](trip0.csv) · [记录 1](trip1.csv) · [记录 2](trip2.csv)。仅自动走测门厅路线，未遍历每级楼梯及屋顶碰撞。

## 复现

基线为本地分支 archive/library-v29 的 68e2e0b。在独立副本根目录以 Blender 后台加载 Modeling/Library/V28/NanhuLibrary.blend，运行 Modeling/Library/V30/build.py。Blender Python 3.13 依赖 shapely 2.1.2 和 manifold3d 4.0.0，分别装入 .git/v28deps 和 .git/v30deps。对生成的 Modeling/Library/V30/NanhuLibrary.blend 运行 Modeling/Library/V30/verify.py。

Unity 复测使用基线场景副本。将 V30 下三个 .cs.txt 去掉 .txt 放入副本 Assets/Editor，复制 keys30.txt、views30.txt、Modeling/Library/V27/parts.tsv 到副本根目录，mesh.bin 复制为 mesh30.bin。先执行 Review30.Run -check30 采集旧图，再执行 Import30.Run，退出编辑器后运行 python Modeling/Library/V30/apply.py 副本路径，重复拍摄。执行 Walk30.Run -roundtrip30 检查门厅。Modeling/Library/V30/review.py 从 .git/ReviewUnity/shots30 整理原图，需要 Pillow。
