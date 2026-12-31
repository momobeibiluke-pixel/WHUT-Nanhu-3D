# 武汉理工大学南湖校区 · V1.0

[校园总模型](Modeling/Campus/Nanhu.blend) · [南湖图书馆](Modeling/Library/NanhuLibrary.blend) · [博学主楼](Modeling/Boxue/Boxue.blend) · [当前复验](Reviews/PlazaMotion/) · [整合记录](Reviews/V1.0/) · [参考资料](References/Nanhu/)

南湖校区三维模型与图书馆漫游工程。校园总图包含道路、水体、运动场和现有建筑。橙色轮廓标记待核实高度的建筑，部分立面与室内细节按照片估算。

| [校园鸟瞰](Reviews/V1.0/01-campus.jpg) | [南湖图书馆](Reviews/PlazaMotion/south.jpg) |
| --- | --- |
| ![校园总图](Reviews/V1.0/01-campus.jpg) | ![图书馆南入口](Reviews/PlazaMotion/south.jpg) |

## 打开工程

安装 Git LFS 后执行以下命令。用 **Unity Hub** 添加克隆后的仓库根目录，选择 **Unity 6000.3.31f1**。

```sh
git lfs install
git clone https://github.com/momobeibiluke-pixel/WHUT-Nanhu-3D.git
cd WHUT-Nanhu-3D
git lfs pull
git lfs fsck
```

| 用途 | Unity 场景 |
| --- | --- |
| 查看校园、建筑和门扇交互 | [NanhuMain](Assets/Scenes/NanhuMain.unity) |
| 图书馆第一、第三人称漫游 | [NanhuWalk](Assets/Scenes/NanhuWalk.unity) |
| 核对校区、白模和测绘底图 | [校区](Assets/Scenes/NanhuDistrict.unity) · [白模](Assets/Scenes/NanhuWhite.unity) · [底图](Assets/Scenes/NanhuSurvey.unity) |

漫游时用 WASD 移动，鼠标环视，空格跳跃，Shift 冲刺，Ctrl 切换步速。F 切换视角，L 切换天气，1 至 6 切换定位点，F6 和 F7 前往两侧步道，H 隐藏帮助，Esc 释放鼠标。站立时按 Z 挥手、X 鞠躬、C 欢呼。移动或跳跃可打断动作。

## 继续开发

- [建模说明](Modeling/)列出 Blender 源文件、重建命令和输入数据。模型与场景更新后，用[复验脚本](Tools/verify.py)检查。
- [阶段记录与素材使用范围](PROGRESS.md)列出 V1.0 的验收边界和旧版归档。请保留来源标注，勿将角色或第三方照片另行分发。
