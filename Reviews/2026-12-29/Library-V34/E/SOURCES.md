# V34-E 资产清单与复现

本阶段新增素材来自 [Poly Haven 的 CC0 资产库](https://polyhaven.com/license)。许可适用于资产本身，未将网站预览图、作者介绍或参考作品复制到工程。[原文件地址及上游校验值](../../../../Modeling/Library/V34/sourcesE.json)列出本轮取用的 34 个文件。未新增付费或要求单独登录的运行依赖。

|资产|工程用途与转换|
|---|---|
|[Tree Small 02](https://polyhaven.com/a/tree_small_02) · [Island Tree 01](https://polyhaven.com/a/island_tree_01)|Blender 取 LOD1，分别简化至约 4.46 万及 3.27 万三角形，保留树皮、枝条和叶片分材质。|
|[Shrub 01](https://polyhaven.com/a/shrub_01) · [Shrub 02](https://polyhaven.com/a/shrub_02) · [Shrub 03](https://polyhaven.com/a/shrub_03)|每种取两个网格变体，使用原始 UV 和透明遮罩，花池与林下分层。仍使用裁切叶面。|
|[Grass Medium 01](https://polyhaven.com/a/grass_medium_01)|两种小丛网格，只放在近景草带。|
|[Grass Ground](https://polyhaven.com/a/grass_ground) · [Leafy Grass](https://polyhaven.com/a/leafy_grass)|主层读取颜色、法线和 ARM，落叶层仅混合颜色，旋转第二层并改变比例。|
|[Asphalt 04](https://polyhaven.com/a/asphalt_04) · [Pavement 03](https://polyhaven.com/a/pavement_03)|1K 地面三张贴图，按 3 m 和 2 m 模块作世界坐标映射。|

视觉参考采用[校园照片及总图](../../../../References/Nanhu/README.md)和 Ana Barrós 的 [House in the Woods 制作复盘](https://anabarros3d.com/2022/05/19/creando-la-casita-del-bosque/?lang=en)，重点参考地表重复控制和景观分层。没有使用该作品的模型或渲染图。

## 复验说明

1. 检出含 Git LFS 的工程即可使用[已转换资源](../../../../Assets/V29/Resources/NH29/E)。重新转换才需要按清单将六个 blend 和原图放入工作副本旁的 WHUT-Nanhu-3D/.git/ReviewUnity，保留 textures 相对目录与对应 Poly Haven 文件元数据 JSON。[后台导出](../../../../Modeling/Library/V34/packE.py)以该目录为当前目录，末参数为 Edata 绝对路径。[导入检查](../../../../Modeling/Library/V34/importE.py)在工作副本根目录执行。
2. 独立 Unity 6000.3.31f1 副本用 [ReviewC](../../../../Modeling/Library/V34/ReviewC.cs.txt) 和 [28 个机位](../../../../Modeling/Library/V34/posesE.txt)，将机位复制成 views33.txt。pass33 标识分别为 beforeE、trialE、checkE、siteE。灰模使用 clay32 标志和 clayE 前缀。复拍终稿只需要 siteE。
3. [WalkE](../../../../Modeling/Library/V34/WalkE.cs.txt) 放入独立副本 Assets/Editor/Walk33.cs，pass33 使用 D 以启用全部历史路线。独立客户端以 [GardenBench](../../../../Modeling/Library/V34/GardenBench.cs.txt) 作为 Assets/Bench.cs，按 [BenchBuild](../../../../Modeling/Library/V34/BenchBuild.cs.txt) 构建，使用 -bench34 e34 和 -bench34 gardenE 分别运行。D 基线沿用上阶段 d34。测试工具不进入日常客户端。
4. [整理脚本](../../../../Modeling/Library/V34/collectE.py)接收包含各轮截图和日志的独立工程路径，校验配对尺寸、帧数和接地情况。初轮与中间试验截图、原始记录随报告保留，正式运行源为最终版。
