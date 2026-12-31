# 建模源文件

| 对象 | 模型与数据 | 说明 |
| --- | --- | --- |
| 南湖图书馆 | [V35-B](Library/V35B/) · [V35-A 基线](Library/V35A/) · [历版](Library/) | 用 Blender 5.2 打开各版的 `NanhuLibrary.blend`。 |
| 博学主楼 | [Boxue2](Boxue2/) | 模型、网格、生成脚本和通道检查图。 |
| 校园 | [V8](NanhuV8/) · [白模](NanhuWhite/) · [地理底图](WHUT-Nanhu-Phase1/Assets/Source/) | NanhuV2 至 NanhuV7 保留早期建模过程。 |

## 复查图书馆

V35-B 的 [check.py](Library/V35B/check.py) 从仓库根目录运行。它会加载 [V34 构建函数](Library/V34/build.py)、[V30 检查模块](Library/V30/audit.py)、[V27 构件表](Library/V27/parts.tsv)和 [V30 包围盒](../Reviews/2026-12-28/Library-V30/before-boxes.json)。保留这些文件和[本版评审数据](../Reviews/2026-12-30/Library-V35B/)。

检查脚本会重写评审 CSV。请在独立副本中运行，并确保 Blender 的 Python 环境能导入 NumPy、Shapely 和 manifold3d。

```sh
blender -b Modeling/Library/V35B/NanhuLibrary.blend --python-exit-code 1 -P Modeling/Library/V35B/check.py
```

历史版本中，V27 和 Boxue2 的脚本在各自目录运行。Unity 测试脚本中的 `v35b/` 是测试副本的工作目录。直接打开已有场景无需运行导入脚本。
