# 南湖图书馆 V32 · 从广场到门厅

[20 组晴天同机位对比、14 张走查截图及 6 张侧光灰模](index.html) · [相机参数](../../../Modeling/Library/V32/views32.txt) · [连续走查记录](route.csv)

基线为 0b1593e，合并远程 3b24bd8 后在 Unity 6000.3.31f1 独立副本验证。未找到单独的 V31 诊断报告，按 V32 要求先对照本轮入口部位。保留 V30 字形、字距、22 mm 凹深、入口主体比例、连续檐底和既有扶手封端。

|观察位置|V30|V32|
|---|---|---|
|原图一 · 馆名|![原](../Library-V30/after-photo1.jpg)|![新](after-photo1.jpg)|
|原图二 · 侧壁与檐底|![原](../Library-V30/after-photo2.jpg)|![新](after-photo2.jpg)|
|玻璃门拉手|![原](before-handle.jpg)|![新](after-handle.jpg)|
|门槛|![原](before-sill.jpg)|![新](after-sill.jpg)|
|幕墙嵌装|![原](before-mullion.jpg)|![新](after-mullion.jpg)|
|支座|![原](before-foot.jpg)|![新](after-foot.jpg)|
|踏步|![原](before-nose.jpg)|![新](after-nose.jpg)|
|梁端|![原](../Library-V30/after-joint.jpg)|![新](after-joint.jpg)|
|栏杆|![原](before-rail.jpg)|![新](after-rail.jpg)|

## 证据和判断

- [华南理工大学建筑设计研究院项目供稿](https://www.gooood.cn/library-of-south-lake-campus-of-wuhan-university-of-technology-china-by-architectural-design-and-research-institute-of-scut.htm)。原图 002、003 的南面实拍中，馆名为浅色亮边、较暗内壁，石台和字底之间能看到窄支点。010 正看入口，深色细框、透明门厅及上部横向分格清晰。029 斜看梁头，可辨前端和下表面的方形纹样及边框。004 核对转角悬挑，014、015 核对内院。参照 030 至 044 中场地、平面、立面与剖面图复核入口退进、外部台地与台阶关系。没有从缩略图反推毫米尺寸。
- [实拍视频 BV1hG411774o](https://www.bilibili.com/video/BV1hG411774o/)，以每秒一帧抽看。约 00:00–00:02 为街侧转角，00:03–00:05 为广场及另一面大门，约 00:06 切入室内。00:06、00:23–00:26 可见玻璃护栏、浅金属扶手及端部连接。未见连续经过南侧馆名、推门进厅的镜头，不能据此确认门轨及字脚内部构造。原片和视频帧不入库。
- 比对 V30 的 photo1、photo2、doors、glass、joint、handrail、stair 七张原图和本次重新运行的基线图，其中六张字节一致，doors 差异局限于 6 × 7 像素区域。原图复现采用 V30 的拟合机位，晴天前后共用同一相机参数和太阳方向。灰模另用侧光，保留透明材质。照片未能证实的构造均为模型估算。

## 样段、返修和推广

1. 馆名取消规律竖纹，按浅色金属与暗凹底分材质，边缘倒角试定 3 mm。六处字脚分为上下承托与中段。首轮射线检查发现“館”左脚一侧落在笔画外，沿 X 移动 65 mm。对各支座顶部九点复测，54 点误差均小于 0.1 mm。保留台座轮廓。
2. 幕墙在入口竖框增加窄脊、外压盖与两侧止口，推广至南面两翼同型竖框。原门按三角形中心拆分，改按整扇输出。前移门扇平面避让固定玻璃，补门头导轨、上挂件、门槛槽及圆柱拉手与连接座。关闭中缝试定 6 mm，下缘净空 9 mm。门型及位移保留项目的自动感应设定，五金尺寸与机构缺少施工详图。
3. 合并梁头边框角接，保留原装饰图案和厚度。在两翼柱顶留收边槽。36 级踏步加内退阴缝，台座与铺面按米制坐标分缝。中庭底层立柱增加落脚座，扶手使用偏冷金属。没有添加未经证实的紧固件。檐底旧侧缝修复保留，未凭空增设面板。
4. 石材、金属和木色饰面使用不同尺度与粗糙响应，细法线按表面方向投影。调整阴影偏移，反射探针由 128 提至 256，玻璃正视保留通透度、斜视加强环境反射。沿用玻璃分区渲染顺序。检查近景未见持续跳变，无法保证所有天气和视角都没有透明排序或细边闪烁。

## 运行验收

- 主场景替换 12 个网格，漫游场景替换 17 个。场景文件逐行比对仅变更网格引用，门扇碰撞随运行时网格更新。第一人称相机由脚底以上 1.21 m 改至 1.65 m，向南扩展入口碰撞面和复位范围。
- 角色控制器从局部坐标 (−5.62, 0.07, −60) 连续走到 (0, 6.025, −21.984)，绕过馆名、仰看梁底并穿过自动门。每五帧记录一次，除初始化外全部采样接地。门扇最大单侧位移 1.96 m。另测[晴天](trip0.csv)、[黄昏](trip1.csv)、[雨夜](trip2.csv)各一次进出与关门。自动走测使用控制器位移，未模拟键盘输入。
- 两个原机位分别为 2160 × 1322 和 2160 × 1602，另 18 组为 1920 × 1080。包含约 0.5–1 m 近景、3 m、10 m 与全景。门前近景取自静态主场景以观察关闭状态，走查图来自 NanhuWalk。
- 同机晴天固定相机轨迹预热 40 帧后记录 320 帧。[原始基线](before-perf.csv)与[新版](after-perf.csv)的编辑器帧间隔中位数为 4.78 → 5.11 ms，P95 为 6.31 → 6.75 ms。计时含编辑器调度和记录开销，单轮结果不代表独立客户端帧率。首轮全组幕墙倒角开销过高，返修后取消整组倒角。最终替换范围合计 113,408 → 121,810 个三角面，增加 8,402。
- 待补充南门五金与字脚近照、檐底施工节点及材质样本。尚未进行全楼碰撞遍历和低配设备测试。

## 复现

从 0b1593e 创建独立 Unity 副本。先用 Modeling/Library/V32/Review32.cs.txt 去掉 .txt 放进 Assets/Editor，复制 Modeling/Library/V32/views32.txt 到副本根目录。运行 Review32.Run 并传 -check32 生成 before。全程使用可渲染的 batchmode。

仓库根目录用 Blender 5.2.6 后台加载 Modeling/Library/V30/NanhuLibrary.blend，执行 Modeling/Library/V32/build.py，依赖沿用 [V30 配置](../Library-V30/README.md)。样段使用 -- --sample 和独立副本标记 clay32。正式版从干净基线执行，复制本次更新的运行时代码及着色器、Modeling/Library/V32/mesh.bin 为 mesh32.bin、Modeling/Library/V30/keys30.txt 和 Modeling/Library/V27/parts.tsv 到相应位置。将 V32 的 Import32 和 Walk32 脚本同样放进副本 Editor，运行 Import32.Run。退出后用 python Modeling/Library/V32/apply.py 副本路径更新场景，复跑 Review32.Run -check32 和 Walk32.Run -roundtrip32。Modeling/Library/V32/review.py 从 .git/ReviewUnity/shots32 读取结果，需要 Pillow 和样段灰模截图。
