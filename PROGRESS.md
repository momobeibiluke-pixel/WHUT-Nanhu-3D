# 南湖图书馆 · V35-B · 2026-12-30

[Blender 模型](Modeling/Library/V35B/NanhuLibrary.blend) · [入口和阅览区对照](Reviews/2026-12-30/Library-V35B/) · [历次评审](Reviews/)

主场景和漫游场景均使用 `Library35BTry05.asset`。双扇门测试完成于本轮家具更新之前，更新后的整楼走查与目视验收仍待完成。以下记录按各阶段当时的状态保留。

---

# 南湖图书馆 · V35-A 结构专项 · 2026-12-30

本地待视觉验收。基线 d8fc92a 保存在 walk-free-camera，V35-A 模型提交 58eedec。原场景名保留。当前 Blender 源文件在 [Modeling/Library/V35A/NanhuLibrary.blend](Modeling/Library/V35A/NanhuLibrary.blend)，主场景 Assets/NanhuBlender27.unity，漫游 Assets/NanhuWalk.unity，均引用 Library35A.asset。独立客户端在 D:\WHUT-Nanhu-Check\WalkPlayer-V35A。

[同机位、剖面与实走](Reviews/2026-12-30/Library-V35A/index.html)　·　[32 项复验](Reviews/2026-12-30/Library-V35A/REPORT.md)　·　[交付校验](Reviews/2026-12-30/Library-V35A/delivery.csv)

四处核心梯堵点净高从 0.64 m 恢复到 4.532 m。两座中庭梯在五层收头，入口梁架保留 17 / 16 交错和两侧留空。10 条连续上下行、64 条通行和 16 处临边测试通过。保留花池、家具 7 对相交记录。北平台护栏、南门隐蔽支承和吊饰高度等待人工确认。材质、植被和其他建筑暂缓。

---

# 南湖校区项目进度 · 2026-12-28

本次归档整理了已有成果并生成评审图，未改动建筑几何、漫游功能或原始参考目录。当前以建筑外观和空间关系核对为主，漫游开发暂停。

## 建模状态

| 对象 | 已有成果 | 待核对 |
|---|---|---|
| 南湖图书馆 V27 | 四立面、凹凸窗带、铜色镂空屏、屋顶庭院、南入口交错梁柱、门扇、馆名基座与花台。已有中庭、书架、阅览平台和楼梯。 | 门厅光照、幕墙反射、梁头质感、局部连接、灯柱和花台尺度。模型中 15 个玻璃网格共用材质。 |
| 博学主楼第二版 | 弧形柱廊、两翼竖格栅、端塔、中央屏幕。屏幕下方为贯通通道，北楼独立。 | 背面与屋面依据有限，洞口和楼高按照片比例估算。旧对象名中的约 18 米沿用早期底图，不能作为最终实测高度。 |
| 校园其他区域 | 包含教学楼群、体育场馆、宿舍、食堂、门楼、道路、绿地、水面和运动场。较多建筑仍只有体块和示意窗带。 | 44 处仅有轮廓，缺高度或现场核实。候选门楼、未核名对象、估算层数均需复核。 |
| 漫游试玩 | 独立场景保有塔菲经典 2.0、第一和第三人称切换、自动门、日光与暮色、五个定位点。 | 部分楼层、通行边界和动作仍为简化版本。试玩场景与主场景共用部分资源，后续更新需单独检查。 |

## 工程结构

- `Assets/NanhuBlender27.unity` 是当前建模核查场景，包含修正后的博学主楼。保留早期编号的网格和材质，场景仍会引用它们。
- `Assets/NanhuDistrict.unity` 是第八版校园基线。`NanhuSurvey.unity` 和 `NanhuWhite.unity` 用于底图与白模检查。`NanhuWalk.unity` 是独立试玩场景。
- `Assets/Editor/` 存放 Unity 导入、生成及核查脚本。部分旧脚本依赖对应版本的工作目录和触发文件，仅供追溯。直接打开现有场景无需运行它们。
- `Packages/`、`ProjectSettings/` 和全部 Unity 素材的 .meta 文件一同保留。未归档编辑器缓存、日志、临时目录、构建成品、用户设置、历史清理包与登录凭据。
- `Modeling/Library/V27/` 存放图书馆 .blend、FBX、建模脚本、建模输入与 Unity 交换数据。`Modeling/Library/V23/union.pkl` 是重新生成外壳时使用的历史输入。
- `Modeling/Boxue2/` 存放博学主楼 .blend、脚本、底图数据库、网格和通道检查素材。其余建筑的主数据在 Unity 场景内，尚无逐栋独立 .blend。
- `Modeling/` 汇集早期分阶段建模脚本、底图、来源与核对表。归档副本中的部分输出路径已调整为相对仓库根目录。历史脚本可能需要原始工具链、外部数据或当时工作目录，未逐一重跑。
- `References/` 沿用仓库原有资料。[本次评审索引](Reviews/2026-12-28/README.md) 收录 52 个立体对象各六个角度和两张校园总图，共 314 张。门楼候选按各自场景编号列出，数量不代表经核实的独立楼栋数。

## 打开与复核

1. 安装 Git LFS 并执行 `git lfs install`。完整克隆后运行 `git lfs pull` 和 `git lfs fsck`。避免用只包含指针的副本打开工程。
2. Unity 版本为 6000.3.31f1。使用 Unity Hub 添加仓库根目录，打开相应场景。旧版三个 Library inscription 空材质槽在整理前已存在；场景中的立体馆名字形另有网格。
3. 两个原生源文件可直接用 Blender 5.2 打开。需要重建时请先复制工作目录，在对应目录用 Blender 后台运行 build.py。图书馆脚本读取已有的 union.pkl 和 profiles.pkl；如需重新计算外壳，另用安装 numpy 与 manifold3d 的 Python 运行 facade.py。只加载可信的 pickle 文件。博学主楼重建依赖 Windows 楷体 simkai.ttf。
4. 渲染工具仅在内存中设置相机、工作室灯光与查看材质，不保存回源模型。图书馆和博学主楼从原生 .blend 渲染，分辨率 3200×1800。其他 50 组从 Unity 可见网格按编号导入 Blender，分辨率 1920×1080。校园总图 3600×3600，隐藏了会遮挡建筑的高程示意网格。透明玻璃按蓝灰色显示。总图不含运行时文字、角色或实时光效。

在临时工程副本中，将 `Tools/NanhuExport.cs.txt` 复制为 `Assets/Editor/NanhuExport.cs`，使用 Unity 的 `-batchmode -nographics -quit -projectPath` 指定该副本并追加 `-executeMethod NanhuExport.Run`。从仓库根目录执行以下命令，最后一个参数指向导出的临时网格，日期可替换。

```sh
blender -b --factory-startup -t 6 --python-exit-code 1 -P Tools/review.py -- 2026-12-28 both /path/to/campus.bin
python Tools/index_reviews.py 2026-12-28
```

索引程序依赖 Pillow，检查文件集合、可解码性、尺寸和基本画面变化，并记录 SHA-256。核对图用于比较几何，不能代替竣工图或现场测量。

## 资料和使用范围

地理数据与影像来源见 [出处说明](Assets/Evidence.txt)、[地形说明](Assets/TerrainAttribution.txt) 和 [第八版记录](Modeling/NanhuV8/Notes.txt)。底图含 © OpenStreetMap contributors，遵循 [ODbL](https://www.openstreetmap.org/copyright)。原始踏勘和建模参考见 [References](References/Nanhu/)。塔菲模型来自用户本地已转换的经典 2.0 FBX 和七张贴图，[原素材镜像](https://github.com/yr-z/tafei-3d-assets) 仅作来源说明。按随附说明限个人非商业学习试玩，未经另行核实不要公开分发。

## 下一步建议

1. 补齐博学主楼背面、屋顶及贯通口的可定位照片，核对楼高与北楼间距。
2. 按实拍复核图书馆门厅、幕墙转角和台阶连接，保留统一玻璃材质。
3. 分区复核博学东、西、北楼与待测轮廓。取得可靠资料后再细化，逐区回导 Unity 并核对定位、比例和朝向。

## 2026-12-28 · 图书馆 V28

[评审对照、参数与通行记录](Reviews/2026-12-28/Library-V28/README.md) · [Blender 模型](Modeling/Library/V28/NanhuLibrary.blend) · [生成脚本](Modeling/Library/V28/refine.py)

南入口保留交错梁柱，修正折返件接缝、端盖和字座支点，沿原字形制作凸面收边，调整木色钢饰面、灯柱、踏步与门厅灯带。NanhuBlender27 与 NanhuWalk 已引用 Assets/Library28.asset。V27 文件及其原资产保留，回退基线为 d2e37f5。图书馆 606,842 三角面，15 个共享玻璃网格保持不变。Unity 编辑器双向进出与自动门复核通过。

下一步优先核对铜屏转角近照、入口材质和近景倒角的运行开销。尺寸与色彩还需现场校准。博学主楼按本轮要求顺延。

## 2026-12-28 · 图书馆 V29 视觉与天气

[31 张同机位对照与实测](Reviews/2026-12-28/Library-V29/README.md) · [素材许可](Modeling/Library/V29/LICENSES.md)

V29 在 V28 模型之上增加运行时材质、广场铺装、实例化植被、天空、反射探针与雨夜效果。打开 NanhuBlender27 或 NanhuWalk 进入播放模式，按 L 切换晴天、黄昏和雨夜。V28 的场景文件、Blender 模型和碰撞体保留。两场景已切换天气，漫游三轮双向穿行和自动门复核通过。广场雨夜帧时间由晴天的 5.385 ms 升至 8.423 ms，优先优化镜像渲染。独立构建、实际显存驻留与极端角度玻璃排序仍待验证。博学主楼未动。


## 2026-12-28 · 图书馆 V30
[复查与同机位对比](Reviews/2026-12-28/Library-V30/README.md)。保留 archive/library-v29。Modeling/Library/V30/NanhuLibrary.blend 修正馆名凹底、南门侧墙、顶棚竖件、幕墙转角、楼板、台基、栏杆及重复屏风。Assets/Library30.asset 已接入 NanhuBlender27 和 NanhuWalk。下一步核实字面实测深度，扩大台阶与屋顶碰撞走测，评估近景新增三角面开销。


## 2026-12-28 · 图书馆 V32
[入口近景、走查与性能记录](Reviews/2026-12-28/Library-V32/README.md)。合并 3b24bd8 和本地 V30 后，更新馆名、支座、幕墙、自动门、踏步和栏杆。Modeling/Library/V32/NanhuLibrary.blend 与 Assets/Library32.asset 已接入主场景和漫游场景。下一步获取南门五金与檐底细部依据，补独立客户端性能测试。

## V33 · 基线 1992452，评审 4546569
- A 已验收。东西九轴和沿廊走测见 [A](Reviews/2026-12-28/Library-V33/A/README.md)。下一阶段 B。
- B 已验收。入口端跨、控制点与梁框干涉见 [B](Reviews/2026-12-28/Library-V33/B/README.md)。下一阶段 C。
V33 C 已验收双侧低位入口、底层分隔和北馆名。见 Reviews/2026-12-28/Library-V33/C，地下联系待核。
V33 D 已完成窗边样段推广、楼梯边带、天井分板及绿化收边。主场景与漫游场景同步。60组图和80条记录见 Reviews/2026-12-28/Library-V33/README.md。下一步补拍北侧坡道、南入口回折、长台剖面及台地灯具方位。

## 2026-12-29 · 下一轮计划（待执行）

沿用 V33 D，以图书馆试点 [Ahuang 项目复盘方法](https://github.com/ruibin666/Ahuangs-skills)，保留现有验收记录。试点通过后推广至博学主楼和其他建筑。

- [ ] 编写项目 AGENTS.md 和建筑建模 SKILL.md，明确参考资料、分阶段制作、自检和交付要求。
- [ ] 优先补核北侧坡道、南入口回折、长台剖面、台地灯具方位及地下联系。记录照片机位、尺寸来源和待核项，不为匹配透视随意缩放建筑。
- [ ] 固定实景对应机位，先核灰模轮廓和开间，再做窗框、玻璃及收边样段。分别检查反射、透射和室内纵深，样段确认后推广。
- [ ] 整理可复用构件、PBR 材质和植被资产库，记录来源、授权、尺度及适用距离。
- [ ] 每阶段由 Codex 自查穿插、悬空、接缝、贴图尺度及两场景一致性，提交同机位实景与修改前后对照、近景和步行视角，列出待确认问题。记录决策依据、返工原因和复验结果，保留独立客户端性能测试。

## V34-A · 南入口样段待视觉验收

按 Issue #1 从 a5451cb 开始，cdb1634 提交东侧固定跨、平台、东阶七处柱脚和栏杆端部。已建立 AGENTS.md 与项目技能。主场景及漫游共用八组网格。独立客户端同轨迹复测，27组主场景对照、5组走测、10组近景及未决项见 [自检](Reviews/2026-12-29/Library-V34/A/README.md)。平台首轮窄条试铺已返工。暂不推广，待确认压条、支座和石材。南门遮挡面、地下联系、灯位及长台现状缺少补证。中庭梯另案。

## V34-B · 南入口局部精修，待视觉验收

A 版视觉未通过，保留 ceb500c。B 版 3494261 重建转角支座及馆名台座，调整入口石材、木纹和玻璃，复核梁列，完成双场景与独立客户端回归。[实景、同机位与返工记录](Reviews/2026-12-29/Library-V34/B/README.md)。未经视觉确认不整楼推广。

## 2026-12-29 · V34-C 待视觉验收
保留 B 入口几何，Unity 全楼材质、反射、天光、阴影及周边绿化更新见 ce59cb5。[实拍与 33 组对照](Reviews/2026-12-29/Library-V34/C/README.md)。三种天气自动门往返通过。下一步按验收反馈复核树冠、北广场和中庭。

## 2026-12-29 · V34-D 待视觉验收
Unity 更新 ce4a32e，保留 B/C 入口和主体。已复测中庭、回望、北广场、树群、内廊和台座。[36 组对照及漫游复查](Reviews/2026-12-29/Library-V34/D/README.md)。树形、广场设施和中庭透光待确认，远景仍有简化楼体。

## 2026-12-29 · V34-E 待视觉验收
Unity 资产与步道 4e1de24，截图及采样 4be3c53。[评审与实走记录](Reviews/2026-12-29/Library-V34/E/README.md) · [授权与复现](Reviews/2026-12-29/Library-V34/E/SOURCES.md)。南入口帧耗时中位数增加约 4%。F6/F7 为新增两侧独立体验段，旧版 EXE 保持不变。树冠密度、远楼轮廓及单帧尖峰待复核。
