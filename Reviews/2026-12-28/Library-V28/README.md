# 南湖图书馆 V28 · 南入口复核

[本轮要求](https://github.com/momobeibiluke-pixel/WHUT-Nanhu-3D/blob/232ed691f07c1ea292aad7c56800e618ddc6c098/Reviews/2026-12-28/NEXT.md) · 基线 d2e37f5 · [V27 原件](../../../Modeling/Library/V27/NanhuLibrary.blend) · [V28 模型](../../../Modeling/Library/V28/NanhuLibrary.blend) · [三角面与材质清单](../../../Modeling/Library/V28/counts.json)

请先看台阶上的三字轮廓、端面和柱列，再看远景。以下 14 张图均取自 Unity 6000.3.31f1 的 NanhuBlender27 场景，2400 × 1500。日景前后使用相同透视、光向和默认曝光，没隐藏馆名或前排构件。点图可看原尺寸。

| 机位 | V27 | V28 |
|---|---|---|
| 台阶前仰视 | ![台阶前](sign-before.jpg) | ![台阶后](sign-after.jpg) |
| 梁柱近景 | ![交接前](joint-before.jpg) | ![交接后](joint-after.jpg) |
| 南广场 | ![正面前](front-before.jpg) | ![正面后](front-after.jpg) |
| 东南约 35° | ![转角前](corner-before.jpg) | ![转角后](corner-after.jpg) |
| 门外看门厅 | ![门厅前](hall-before.jpg) | ![门厅后](hall-after.jpg) |

| 暮色 · 馆名 | 暮色 · 门厅 |
|---|---|
| ![馆名暮色](dusk.jpg) | ![门厅暮色](hall-dusk.jpg) |

暮色使用临时天光、太阳与灯柱、门厅补光，关闭低角度太阳阴影。没有将预览灯写入日景，也不代表漫游的夜景配置。

## 对照依据与取舍

- [南立面](../../../References/Nanhu/refs/03.jpg)、[转角](../../../References/Nanhu/refs/04.jpg)、[入口与馆名](../../../References/Nanhu/refs/05.jpg)及[总图](../../../References/Nanhu/refs/14.jpg)、[平面](../../../References/Nanhu/refs/15.jpg)、[剖面](../../../References/Nanhu/refs/16.jpg)、[楼层图](../../../References/Nanhu/refs/17.jpg)、[立面分析](../../../References/Nanhu/refs/18.jpg)取自[来源表](../../../References/Nanhu/sources.json)。照片用于核对形态和遮挡，未从低分辨率图纸读取施工尺寸。
- 原 [entry.py](../../../Modeling/Library/V27/entry.py) 负责门、灯柱、花台、字座和照明，[bronze.py](../../../Modeling/Library/V27/bronze.py) 定义错轴构件与端饰。保留轴距 1.485 m、交错排布、4 根落地柱、上排和下排梁头距柱前缘约 1.27 / 1.35 m。柱顶从 19.28 m 收至 19.26 m，消除与折返件 20 mm 重叠。梁端与盖板齐接，局部梁宽 744 → 741 mm，保留端面印纹和向下的小封板。近景按构件取 4–18 mm 倒角，落地柱在两道梁高处收缝，木色钢饰面金属度 0.23、粗糙度 0.51。
- 按 V27 原字模提取“圖書館”外形和内孔，暖色收边内退 33 mm，浅色字面外凸 44 mm，边缘倒角 8 mm。字座支点贴合不同笔画下缘，石台颜色与正立面白色分开。踏步减弱高光，灯柱收细倒角。灯柱间距、花台、踏步高度及馆名位置保持原值。
- [灰模斜光](gray.jpg)可见格栅后退和悬挑底面，东侧铜屏与白框的接缝没有足够近照支持改动。外壳、侧屏和内窗退距保留原尺寸。远处右上转角阴影和铜屏连接仍需现场近照，未验证背面隐蔽接点。
- [门厅玻璃试样](hall-test.jpg)在基准场景单独切出 63 号网格正面 52 片，其余 6 片保持原样。Alpha 0.16 → 0.095，光滑度 0.84 → 0.68。与原图对比，透光变化有限，未采用分材质。正式版只调整门厅原有灯带为暖色，保留门框、门扇位置及 15 个玻璃网格的完整映射。门厅亮度与反射尚未做实测标定。
- 所有毫米值、光泽、色温观感和下列机位均为模型参数或估算。未做现场测量、全楼逐面相交检测或独立设备性能测试。

## 固定机位

以 Library V4 局部坐标（右、上、向北，米）表示。眼高为行走面上约 1.65 m，日景太阳局部欧拉角 (31,32,0)，阴影距离 210 m。

| 视角 | 相机 | 目标 | 垂直视场 |
|---|---|---|---|
| 南广场 | 0,1.65,-117 | 0,23,-34 | 46° |
| 东南 | 73,1.65,-104 | 0,32,0 | 54° |
| 馆名 | -5.1,1.65,-53 | 0,7,-40 | 42° |
| 门厅 | 1.2,7.65,-35.5 | 0,9.5,-26.8 | 58° |
| 梁柱 | 7,7.65,-41.8 | 5,16,-34 | 68° |

## 验证与复现

- Blender 5.2.6 后台重开和 Unity 场景回读均为 182 个图书馆网格。修改器求值后三角面从 558,958 增至 606,842（+47,884，约 8.57%）。其中 77 个更新网格从 21,744 增至 69,628，主要增量来自字边及近景倒角。其余两处只换局部材质。
- 与基线按 Unity 文本对象 ID 对比，主场景 5,179 个、漫游 6,121 个序列化对象，分别仅 77 个 MeshFilter 的网格引用和 79 个 MeshRenderer 的材质引用改变。Transform、碰撞体、脚本、门轴及自动门引用未变。原碰撞网格保留，不追随毫米级装饰倒角。
- [双向穿行记录](walk.csv)来自 Unity 编辑器播放模式，使用原 CharacterController 和自动门逻辑，以测试脚本驱动直线移动。起点 z=-32 m，进门至 -22.28 m，等关门后原路退回。两次过门左右门扇分别移开 1.96 m，内外停留时均归零。第 0 帧为传送落地前，随后记录均接地，无侧向阻挡。未覆盖所有楼层、斜向挤门或实际键鼠操作。
- [Blender 脚本](../../../Modeling/Library/V28/refine.py)从仓库根目录执行。使用 Blender 5.2 自带 Python 3.13 所兼容的 Shapely 2.1.2，可安装到 .git/v28deps。执行 blender -b --factory-startup --python-exit-code 1 -P Modeling/Library/V28/refine.py，生成模型、清单和局部网格包。
- 重建 Unity 资产请用 d2e37f5 的干净临时副本。复制 Modeling/Library/V28/entry.bin 和 Modeling/Library/V27/parts.tsv 至副本根目录，将 [Library28.cs.txt](../../../Modeling/Library/V28/Library28.cs.txt) 和 [Walk28.cs.txt](../../../Modeling/Library/V28/Walk28.cs.txt) 去掉 .txt 放入 Assets/Editor。用带图形设备的 Unity 执行 -batchmode -quit -executeMethod Library28.Run。再用 [apply.py](../../../Modeling/Library/V28/apply.py) 以副本路径为参数写入局部引用，创建空文件 verify28 后重跑同一命令生成修改后截图。执行 -batchmode -roundtrip28 -executeMethod Walk28.Run（不加 -quit）复核通行。v28 目录接收截图和测试记录。直接查看已提交场景无需重建。
