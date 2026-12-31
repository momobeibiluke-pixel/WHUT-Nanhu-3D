# V34-A 复现

使用 a5451cb 独立工程副本。Blender 5.2.6 后台从 Modeling/Library/V33/NanhuLibrary.blend 运行 Modeling/Library/V34/build.py，参数 -- A。依赖沿用V33的 numpy、shapely、manifold3d。输出 Modeling/Library/V34/NanhuLibrary.blend 和当批 mesh.bin，切盒检测为倒角前体积。生成器沿用 V33 名称的日志标识。

Unity 6000.3.31f1 另建测试副本，将 Modeling/Library/V30/keys30.txt、Modeling/Library/V27/parts.tsv、Modeling/Library/V34/poses.txt 复制到测试副本根目录（最后一个改名为 views33.txt）。把 V34 的 Import33、Review33、BenchBuild 和 V33 的 Walk33 从 .cs.txt 复制为 Assets/Editor 下同名 .cs，Bench.cs.txt 为 Assets/Bench.cs。每次测试从无 Library34A.asset 的上阶段副本开始。

1. 在测试副本 pass33 写 pre，用 -batchmode -executeMethod Review33.Run -check33 生成基线。建空文件 clay32 重跑得灰模，再移走该标记。
2. 把 mesh.bin 复制为 mesh33.bin，pass33 写 A，-batchmode -quit -executeMethod Import33.Run。在源码根运行 python Modeling/Library/V34/apply.py 测试副本绝对路径 A，更新两场景。同步本次 Fabric.shader，改 pass33 为 post 重拍。
3. 写入 D 启用全部六条回归路线，以 -batchmode -executeMethod Walk33.Run -roundtrip33 复验。前后各用 -batchmode -quit -executeMethod BenchBuild.Run 打包，在 Bench34 工作目录执行 NanhuWalk.exe -bench34 pre 或 post，参数 -screen-width 1280 -screen-height 720 -screen-fullscreen 0。日志按类名写到副本根目录。正常游玩不加 -bench34。
4. collect.py 接收测试工程路径并回写场景、资产和报告。trial-base.jpg、trial-bay.jpg 是首次窄条试铺的中间截图，复跑可从评审目录复制到 shots33。最后运行 overlay.py。只复查成果时直接打开已提交的 NanhuBlender27 或 NanhuWalk 场景，无需安装测试脚本。
