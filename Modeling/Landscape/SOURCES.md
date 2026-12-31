# 景观资产与来源

本阶段新增素材来自 [Poly Haven 的 CC0 资产库](https://polyhaven.com/license)。许可适用于资产本身，未将网站预览图、作者介绍或参考作品复制到工程。[原文件地址及上游校验值](sources.json)列出本轮取用的 34 个文件。未新增付费或要求单独登录的运行依赖。

|资产|工程用途与转换|
|---|---|
|[Tree Small 02](https://polyhaven.com/a/tree_small_02) · [Island Tree 01](https://polyhaven.com/a/island_tree_01)|Blender 取 LOD1，分别简化至约 4.46 万及 3.27 万三角形，保留树皮、枝条和叶片分材质。|
|[Shrub 01](https://polyhaven.com/a/shrub_01) · [Shrub 02](https://polyhaven.com/a/shrub_02) · [Shrub 03](https://polyhaven.com/a/shrub_03)|每种取两个网格变体，使用原始 UV 和透明遮罩，花池与林下分层。仍使用裁切叶面。|
|[Grass Medium 01](https://polyhaven.com/a/grass_medium_01)|两种小丛网格，只放在近景草带。|
|[Grass Ground](https://polyhaven.com/a/grass_ground) · [Leafy Grass](https://polyhaven.com/a/leafy_grass)|主层读取颜色、法线和 ARM，落叶层仅混合颜色，旋转第二层并改变比例。|
|[Asphalt 04](https://polyhaven.com/a/asphalt_04) · [Pavement 03](https://polyhaven.com/a/pavement_03)|1K 地面三张贴图，按 3 m 和 2 m 模块作世界坐标映射。|

视觉参考采用[校园照片及总图](../../References/Nanhu/README.md)和 Ana Barrós 的 [House in the Woods 制作复盘](https://anabarros3d.com/2022/05/19/creando-la-casita-del-bosque/?lang=en)，重点参考地表重复控制和景观分层。没有使用该作品的模型或渲染图。


# 贴图与天空资源

以下文件来自 [Poly Haven](https://polyhaven.com/license)，按 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) 提供。只加入美术资源本身，未打包网站预览、网页或 API 数据库。下载后逐份核对源文件摘要。保留 1K 原文件，Unity 导入生成的缓存不入库。

| 资源与作者 | 用途 | 文件 |
|---|---|---|
| [granite_tile_04](https://polyhaven.com/a/granite_tile_04) · Amal Kumar | 花岗岩广场、台阶和石台，2 m 周期 | [Diffuse](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/granite_tile_04/granite_tile_04_diff_1k.jpg) · [nor_gl](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/granite_tile_04/granite_tile_04_nor_gl_1k.jpg) · [Rough](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/granite_tile_04/granite_tile_04_rough_1k.jpg) |
| [grey_plaster_02](https://polyhaven.com/a/grey_plaster_02) · Rob Tuytel | 暖灰墙和金属细部微表面，1 m 周期 | [Diffuse](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/grey_plaster_02/grey_plaster_02_diff_1k.jpg) · [nor_gl](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/grey_plaster_02/grey_plaster_02_nor_gl_1k.jpg) · [Rough](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/grey_plaster_02/grey_plaster_02_rough_1k.jpg) |
| [shrub_01](https://polyhaven.com/a/shrub_01) · Rico Cilliers | 颜色与透明遮罩，实例化树冠和灌木 | [Diffuse](https://dl.polyhaven.org/file/ph-assets/Models/jpg/1k/shrub_01/shrub_01_diff_1k.jpg) · [Alpha](https://dl.polyhaven.org/file/ph-assets/Models/jpg/1k/shrub_01/shrub_01_alpha_1k.jpg) |
| [kloofendal_48d_partly_cloudy_puresky](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky) · Greg Zaal、Jarod Guest | HDR 天空云层与反射环境 | [hdri](https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/1k/kloofendal_48d_partly_cloudy_puresky_1k.hdr) |

树干、叶丛几何、树池与天气效果由本轮代码生成。此清单不变更原有角色、参考照片或其他项目资产的授权范围。
