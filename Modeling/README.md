# V1.0 建模与复现

| 文件 | 用途 |
| --- | --- |
| [校园总模型](Campus/Nanhu.blend) | 按校区世界坐标组织的静态网格，分为重点建筑、校园建筑、景观与场地、地理参考四组。 |
| [南湖图书馆](Library/NanhuLibrary.blend) | 可继续编辑的原生模型，保留门轴、构件和细节。 |
| [博学主楼](Boxue/Boxue.blend) | 可继续编辑的原生模型，包含南侧弧形柱廊和中部通道。 |
| [景观与场地](Landscape/SOURCES.md) | 景观模型与材质来源。静态部分在校园总模型中，动态植被、天气、道路效果由 [Unity](../Assets/Environment/) 加载。 |

总模型从 Unity 主场景可见的静态 MeshFilter 导出，使用米制，Unity 的 X、Z、Y 对应 Blender 的 X、Y、Z。它保存三角面、对象路径和材质示意色。高程参考默认隐藏。图书馆与博学主楼的原生文件供单体细化，修改后须先整合到 Unity 再更新总模型。运行时角色、文字、光照、门控、碰撞和天气在 Unity 中核对。

## 复现

命令从仓库根目录运行，输出在忽略的 `Build/` 下。使用 Blender 5.2.6，图书馆脚本要求 Blender 的 Python 能导入 NumPy 与 manifold3d 4.0.0。重建博学主楼使用 Windows 楷体。仅打开已有模型不需要运行脚本。

```sh
blender -b Modeling/Library/NanhuLibrary.blend --python-exit-code 1 -P Modeling/Library/check.py
blender -b Modeling/Library/NanhuLibrary.blend --python-exit-code 1 -P Modeling/Library/build.py
blender -b Build/Library/NanhuLibrary.blend --python-exit-code 1 -P Modeling/Library/check.py -- --rebuilt
blender -b --factory-startup --python-exit-code 1 -P Modeling/Boxue/build.py
blender -b Modeling/Campus/Nanhu.blend --python-exit-code 1 -P Modeling/Campus/render.py
```

图书馆的 [inputs.npz](Library/inputs.npz) 仅保留程序生成所需的 35 个原始构件输入，构件编号见 [parts.tsv](Library/parts.tsv)。重建脚本先在内存中恢复对应输入，再依次重建入口、台阶、门扇和室内。它按[本阶段清单](../Reviews/V1.0/geometry.json)替换相应构件，输出用于复验。手工修改过的构件请先另存。

北侧石牌使用 Windows 楷体和 [plaza.py](Library/plaza.py)，建模尺寸为照片估计。已有 Unity 网格可直接使用。重建石牌时从根目录运行以下命令，保留 `Assets/PlazaMarker.asset.meta` 中的 GUID。第二步需要先关闭同一项目的编辑器。

```sh
blender -b --factory-startup --python-exit-code 1 -P Modeling/Library/plaza.py
Unity.exe -batchmode -quit -projectPath . -executeMethod PlazaImport.Run
```

运行 [Unity 复验](../Reviews/PlazaMotion/) 后，在产生的测试工程中找到 `campus.bin`。将下面的 `PATH_TO_EXPORT` 替换为该文件路径，生成 `Build/Campus/Nanhu.blend`。

```sh
blender -b --factory-startup --python-exit-code 1 -P Modeling/Campus/assemble.py -- PATH_TO_EXPORT
python Modeling/Campus/district.py
```

第二条命令单独重建校区底图网格，使用系统 Python 的 NumPy、Shapely、pyproj 和 rasterio。GIS、卫星图与建筑表位于 [Campus](Campus/)，估算口径见[地理说明](Campus/Notes.txt)。
