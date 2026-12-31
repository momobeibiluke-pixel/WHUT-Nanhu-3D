# 南湖图书馆 V33　四阶段验收

[逐项报告](checklist.csv) · [本地交互对照](index.html) · [模型](../../../Modeling/Library/V33/NanhuLibrary.blend) · [生成脚本](../../../Modeling/Library/V33/)

从4546569独立工作副本开始。对应同级 Nanhu-V32-Audit 原编号，12项修正、33项部分处理、16项待核、13项保留、6项范围说明。按现场依据决定调整边界。图、视频序号与原报告一致，未复制第三方原片。

|阶段|核查及测量|同机位晴天对照|主要边界|
|---|---|---|---|
|A|[东西侧首层](A/README.md)|[13组](A/pairs.md)|轴位与包饰分开，宽度估计|
|B|[南入口](B/README.md)|[15组](B/pairs.md)|下首印误差减小，白墙控制点仍约50 px|
|C|[北台基](C/README.md)|[13组](C/pairs.md)|两侧低位入口走通，地下联系待核|
|D|[室内及庭院](D/README.md)|[19组](D/pairs.md)|只扩展同型窗区，不猜上层家具和灯饰位置|

图片为 Unity 主场景运行时截图。相邻阶段之间固定机位对照，A前为V32。每阶段结果目录含 geometry.json、results.json、route.csv、sides.csv、trip0–2.csv 和两组逐帧数据。sides 0、1为西东廊，2、3为北侧低位双洞，4、5为窗间。南门从台阶至门厅，另测三种天气往返、门扇开启与复位。通过表示测过的路线和网格检查符合记录，未覆盖所有可达性。

|南侧同轨迹320帧|中位帧间隔 ms|P95 ms|渲染三角形中位数|绘制调用中位数|
|---|---:|---:|---:|---:|
|V32|5.989|8.440|8262812|1678|
|V33 D|5.759|7.838|9226364.5|1642|

编辑器批处理采样，包含环境和多遍渲染，非独立播放器帧率。每场景替换网格三角形净变动依次为−27936、−7124、+1030、+77000，合计+42970，不含运行期植被。帧间隔受缓存和系统负载影响，不据单次试验断言提速。

## 重现

- Blender 5.2.6 后台 Python 安装 shapely、manifold3d。项目根目录用 blender -b Modeling/Library/V32/NanhuLibrary.blend --python-exit-code 1 -P Modeling/Library/V33/build.py -- A。随后按 B、C、D 顺序以上一步 Modeling/Library/V33/NanhuLibrary.blend 为输入。每步用同一方式运行 measure.py，先保留上一阶段切片。每次 mesh.bin 仅存当批变化。D 的 foliage.py 从成品生成 Garden29.cs 的树冠坐标。
- Unity 6000.3.31f1 在上阶段工程副本执行。Modeling/Library/V33/*.cs.txt 去掉 .txt 置于 Assets/Editor，复制 Modeling/Library/V27/parts.tsv、Modeling/Library/V30/keys30.txt、Modeling/Library/V33/views33.txt 至工程根。写 pass33 为阶段字母，复制 mesh.bin 为 mesh33.bin。逐批运行 -batchmode -quit -executeMethod Import33.Run，然后 python Modeling/Library/V33/apply.py 工程副本路径 阶段字母。保留已有四批 asset 与 meta，重建须从上一批开始。
- 分别用 -batchmode -executeMethod Review33.Run -check33 和 -batchmode -executeMethod Walk33.Run -roundtrip33。版本对应的运行脚本需一同应用。原始截图在 shots33。collect.py 用阶段字母及副本路径收集相邻批次数据，track.py D 读取同级本地报告。仅查看成果无需重建。
