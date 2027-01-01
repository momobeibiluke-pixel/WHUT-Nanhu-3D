# 南湖校区 V1.0 交接记录

2026-12-31 · [阶段复验](Reviews/V1.0/) · [建模与复现](Modeling/) · [整合前快照](https://github.com/momobeibiluke-pixel/WHUT-Nanhu-3D/tree/420ed7147a8a665ad58b25f372841a53e030f859)

## 2027-01-01 自动复验与清理

从 `5837bfd` 继续。Windows 下用 Unity 6000.3.31f1 依次完成默认、带截图、默认三轮复验。每轮结束后临时工程都已回收。带图报告包含 175 张截图，最后一次运行用 172.25 KiB 的无图报告替换了它。最后一轮 9 份 CSV 与改动前留存的结果逐字节一致，正式客户端、场景和模型未改动。运行方式见[自动复验](README.md#windows-自动复验)。

清理和并发保护另有 11 项[小型测试](Tools/test_verify.py)。若文件持续被占用，先退出占用测试目录的进程再重试。遇到目录标识不符时先核对路径和所有权，保留未知内容。

## 人物光影和招手

从本地提交 4fc63a0 继续。修复人物外侧的屏幕空间遮蔽断层与夜间泛光，重做 Z 键招手。保留 V1.0 和北广场静态基线。见[动作参考、测试和局限](Reviews/PlazaMotion/Greeting.md)。

## 北广场与角色动作更新

以 V1.0 标签 d4da0e0 为回退点。已按北广场实景移除背墙旧字，更新校园总图、两个 Unity 场景和漫游动作。保留原角色 FBX、南入口馆名和整合基线。看[复验与限制](Reviews/PlazaMotion/)及[动作脚本](Assets/Scripts/NanhuMotion.cs)。后续若取得北广场测量或正对石牌的近照，复核石牌距离、字形和尺寸。若发现其他穿模，请记录定位点、面向、动作与帧。

## 版本与回退

V1.0 统一维护校园、图书馆、博学主楼和景观。原始五个 Unity 场景及在用模型保留原 GUID。主场景由 NanhuBlender27 改名为 NanhuMain，场景统一移到 `Assets/Scenes/`。旧的路径、外部快捷方式和按旧路径运行的个人脚本需要相应更新。

| 原入口 | 当前入口 |
| --- | --- |
| 图书馆 V35-B | [Library](Modeling/Library/) |
| 博学主楼 Boxue2 | [Boxue](Modeling/Boxue/) |
| 第八版校园 | [校区场景](Assets/Scenes/NanhuDistrict.unity) · [底图与数据](Modeling/Campus/) |
| 天气、园林和路面 | [运行资源](Assets/Environment/) · [来源](Modeling/Landscape/SOURCES.md) |

归档标签 `archive/pre-v1.0` 指向 420ed71，包括完整的第八版备份、历代阶段脚本、旧模型与评审图。标签 `v1.0` 对应本次整合。要复查旧版，在全新目录执行 `git worktree add --detach ../Nanhu-archive archive/pre-v1.0`，再执行 `git -C ../Nanhu-archive lfs pull`。后续更新以当前主分支为起点。

## 保留与待核实

- 同一批资源同时供主场景和漫游场景使用。保留场景内部的历史对象名、材质名和 Resources 加载键。原有编辑器菜单和三个辅助场景仍可使用。
- 图书馆出入口、桌椅和灯具的部分五金与尺寸来自图片估算。博学主楼的背面、屋顶和楼高仍需核实。校区原始记录中有 44 处待核实高度的轮廓。
- [本次复验](Reviews/V1.0/)关注整合前后的模型、场景和功能一致性。后续美术调整另行对照现场。原有空材质槽、部分楼梯近墙视角和入口题字方向问题见复验记录。

## 资料和使用范围

地理数据含 © OpenStreetMap contributors，采用 [ODbL](https://www.openstreetmap.org/copyright)。CNBH-10m、地形和卫星影像的出处见[底图来源](Assets/Data/Evidence.txt)、[地形署名](Modeling/Campus/Terrain/Attribution.md)与[校区说明](Modeling/Campus/Notes.txt)。包含经修改的 Copernicus Sentinel 2026 数据。工程为教学建模与核对用途，不应用作测绘或施工依据。

[实景参考](References/Nanhu/)按原资料限制使用。角色来自已有的塔菲经典 2.0 FBX 与七张贴图，[素材镜像](https://github.com/yr-z/tafei-3d-assets)仅供核对出处，限个人非商业学习试玩。保留[景观和天空材质署名](Modeling/Landscape/SOURCES.md)。本阶段未分发独立客户端。
