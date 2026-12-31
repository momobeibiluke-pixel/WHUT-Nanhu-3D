# 图书馆 V29 · 视觉评审

基线 050a1b8。保留 [V28 模型](../../../Modeling/Library/V28/NanhuLibrary.blend) 与既有场景。优先看同机位下白色格栅、入口梁头、台阶和湿地反光。所有图均为 Unity 实际截图，1920 × 1080。点击可看大图。

## 操作

打开 NanhuBlender27 或 NanhuWalk，进入 Play 并聚焦 Game 视图。按 L 循环切换晴天、黄昏、雨夜。主场景可右键环视、滚轮改变距离、Home 返回。漫游用 WASD 移动、F 切视角、4 到南门、H 隐藏提示。视觉组件在场景运行时挂接，编辑模式仍显示原场景。

## 日景复核

| 机位 | V28 | V29 |
|---|---|---|
| 南广场 | ![V28 日景 front](v28-front.jpg) | ![V29 晴天 front](day-front.jpg) |
| 东南约 35° | ![V28 日景 corner](v28-corner.jpg) | ![V29 晴天 corner](day-corner.jpg) |
| 台阶仰视 | ![V28 日景 steps](v28-steps.jpg) | ![V29 晴天 steps](day-steps.jpg) |
| 梁柱近景 | ![V28 日景 joint](v28-joint.jpg) | ![V29 晴天 joint](day-joint.jpg) |
| 门厅 | ![V28 日景 hall](v28-hall.jpg) | ![V29 晴天 hall](day-hall.jpg) |
| 第一人称 | ![V28 日景 first](v28-first.jpg) | ![V29 晴天 first](day-first.jpg) |
| 鸟瞰 | ![V28 日景 aerial](v28-aerial.jpg) | ![V29 晴天 aerial](day-aerial.jpg) |

## 天气复核

| 机位 | 晴天 | 黄昏 | 雨夜 |
|---|---|---|---|
| 近广场 | ![V29 晴天 court](day-court.jpg) | ![V29 黄昏 court](sunset-court.jpg) | ![V29 雨夜 court](rain-court.jpg) |
| 南广场 | ![V29 晴天 front](day-front.jpg) | ![V29 黄昏 front](sunset-front.jpg) | ![V29 雨夜 front](rain-front.jpg) |
| 东南约 35° | ![V29 晴天 corner](day-corner.jpg) | ![V29 黄昏 corner](sunset-corner.jpg) | ![V29 雨夜 corner](rain-corner.jpg) |
| 台阶仰视 | ![V29 晴天 steps](day-steps.jpg) | ![V29 黄昏 steps](sunset-steps.jpg) | ![V29 雨夜 steps](rain-steps.jpg) |
| 梁柱近景 | ![V29 晴天 joint](day-joint.jpg) | ![V29 黄昏 joint](sunset-joint.jpg) | ![V29 雨夜 joint](rain-joint.jpg) |
| 门厅 | ![V29 晴天 hall](day-hall.jpg) | ![V29 黄昏 hall](sunset-hall.jpg) | ![V29 雨夜 hall](rain-hall.jpg) |
| 第一人称 | ![V29 晴天 first](day-first.jpg) | ![V29 黄昏 first](sunset-first.jpg) | ![V29 雨夜 first](rain-first.jpg) |
| 鸟瞰 | ![V29 晴天 aerial](day-aerial.jpg) | ![V29 黄昏 aerial](sunset-aerial.jpg) | ![V29 雨夜 aerial](rain-aerial.jpg) |

## 性能实测

Windows，Unity 6000.3.31f1，内置管线，Gamma，Direct3D 12，RTX 5060 Laptop GPU（Unity 报告 7899 MB），Core Ultra 9 275HX。相同画质档 5、1920 × 1080 离屏、4× MSAA、阴影距离 200 m、Very High、关闭垂直同步和帧率限制。基准取自主场景南广场和漫游南门第一人称，非全程平均。

| 场景 | 天气 | FPS | 帧时间 ms | 渲染含回读 ms | 三角面 | Draw Calls | 图形内存 MiB |
|---|---|---:|---:|---:|---:|---:|---:|
| 广场 | [V28 日景](Evidence/v28-main.txt) | 197.43 | 5.065 | 8.641 | 7,620,189 | 2,012 | 556.8 |
| 广场 | [V29 晴天](Evidence/day-main.txt) | 185.70 | 5.385 | 9.008 | 7,406,137 | 1,724 | 568.1 |
| 广场 | [V29 黄昏](Evidence/sunset-main.txt) | 196.74 | 5.083 | 8.622 | 7,409,399 | 1,725 | 568.1 |
| 广场 | [V29 雨夜](Evidence/rain-main.txt) | 118.72 | 8.423 | 14.477 | 13,736,488 | 3,077 | 579.5 |
| 第一人称 | [V28 日景](Evidence/v28-walk.txt) | 221.86 | 4.507 | 9.878 | 7,923,840 | 1,763 | 661.8 |
| 第一人称 | [V29 晴天](Evidence/day-walk.txt) | 221.51 | 4.515 | 9.190 | 7,365,262 | 1,672 | 673.1 |
| 第一人称 | [V29 黄昏](Evidence/sunset-walk.txt) | 263.38 | 3.797 | 8.588 | 7,296,007 | 1,540 | 673.1 |
| 第一人称 | [V29 雨夜](Evidence/rain-walk.txt) | 250.72 | 3.988 | 8.994 | 7,347,781 | 1,701 | 673.1 |

### 读数边界

[采样脚本](../../../Modeling/Library/V29/Review29.cs.txt) 在编辑器 Play 批处理下预热 15 帧，记录接下来的 30 帧墙钟时间，以均值换算 FPS。三角面和 Draw Calls 为自动渲染的末帧计数，含场景与额外渲染通道。另取 30 次 Camera.Render 加单像素同步回读的时间，原始毫秒序列在各行链接内。图形内存为 Unity Profiler 的图形驱动分配量，未取得独显物理驻留量或峰值。数据仅代表该设备和短时测试，不能外推为独立发行版或全校漫游的稳定帧率。

正面晴天比 V28 多约 0.32 ms，雨夜增加平面倒影通道，较晴天多约 3.04 ms。第一人称在门廊内关闭室外倒影和贴脸雨丝，测试数值与全景不同。V28/V29 保持建筑几何，场景三角面计数变化同时受阴影通道、相机剔除、植被与镜像影响。

## 调整范围

- 以 [V28 南入口](../Library-V28/README.md)、[实拍与图纸](../../../References/Nanhu/sources.json) 为依据。基准图中白墙与地面偏亮。保留原渲染管线、建筑网格和碰撞，暖灰外墙按米制坐标投射抹灰纹理，1.5 × 1.2 m 估算分缝，增加微表面与大尺度明暗变化。台阶、字座和新铺地用 2 m 花岗岩贴图，木色金属与馆名字面分别调整反射。原 V28 外壳和 15 个共享玻璃网格映射仍可回退。
- 玻璃在运行时按外窗、入口、门扇切换实例。入口按局部坐标识别正面，门扇最后绘制。以菲涅耳、探针反射、蓝灰透色和分区暖窗近似日夜光线。间接光用三色环境光近似，128 像素实时反射探针随天气刷新。叠加深度邻域接触阴影、轻量分级和低分辨率亮部扩散。未烘焙 GI，未逐块验证所有透视角度，暖窗分布为视觉模拟。
- 广场和花台增加 8 个树池，固定种子改变树高、分枝和冠幅。叶丛共享两级网格和 GPU 实例化材质。树位和品种为参考实拍的近似，树池无新增碰撞。运行时太阳、雾、天空、探针随天气变化，其他楼也受全局天气影响，本轮没有替换其他楼资产。
- 雨夜在广场附近使用 640 × 360 平面反射、动态波纹、屏幕雨丝和轻雾。镜像和屋檐遮雨按区域近似，未模拟排水、雨滴物理碰撞或逐窗真实室内照明。下一步可降低雨夜远景倒影刷新频率，并检查更多门廊侧视和遮雨边界。
- [许可与来源](../../../Modeling/Library/V29/LICENSES.md) · [运行时控制](../../../Assets/V29/NanhuVisual29.cs) · [植被生成](../../../Assets/V29/Garden29.cs) · [着色器和材质资源](../../../Assets/V29/Resources/NH29/)

## 运行与通行复核

两场景均在播放中依次调用与 L 键相同的天气设置方法，截取每种天气。主场景机位依次为正面、东南、台阶、梁头、门外、鸟瞰。第一人称使用 NanhuWalk 真实相机，从第 4 定位点看向门厅。另补近广场三张检查湿地，不与 V28 配对。没有通过实体键盘注入按键。

[晴天往返](Evidence/trip0.csv) · [黄昏往返](Evidence/trip1.csv) · [雨夜往返](Evidence/trip2.csv) · [角色自测](Evidence/test.txt)

三轮均由原 CharacterController 沿门中线从 z=-32 m 走至 -22.28 m 后退回，进出时左右门扇移至 ±1.96 m，内外停留时均关闭。每轮 86 个记录点，首帧定位后均接地，未记录侧碰。另执行项目已有的 -walktest，角色定位、前行和入馆通过。旧自测在更深处 z=-13.54 m 仍记录到 Brass 碰撞，未改动。未验证斜向拥挤、角色换装或所有楼层。

在隔离 Unity 工程将 [Review29.cs.txt](../../../Modeling/Library/V29/Review29.cs.txt)、[Walk29.cs.txt](../../../Modeling/Library/V29/Walk29.cs.txt)、[Controls29.cs.txt](../../../Modeling/Library/V29/Controls29.cs.txt) 去掉 .txt 放入 Assets/Editor。带图形设备执行 -batchmode -executeMethod Review29.Run -check29，追加 -tour29 测漫游。V28 只复制 Review29。另用 -executeMethod Walk29.Run -roundtrip29 和 -executeMethod Controls29.Run -walktest 分别复核。测试自动退出，勿加 -quit。截图输出到 shots29，旧自测写入工程同级 Walk，须在隔离副本运行。
