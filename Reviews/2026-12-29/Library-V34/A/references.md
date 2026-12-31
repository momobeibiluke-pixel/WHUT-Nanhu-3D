# 参考、机位与推定边界

[仓库图源目录](../../../../References/Nanhu/sources.json) · [华工设计院项目摄影及图纸](https://www.gooood.cn/library-of-south-lake-campus-of-wuhan-university-of-technology-china-by-architectural-design-and-research-institute-of-scut.htm)。三位编号沿用仓库同级 Nanhu-V32-Audit/sources.csv，图源直链见[清单](sources.csv)，本地复核缓存为主工作区 .git/ref32/g序号.jpg（序号去零）。未重复上传第三方摄影。

|部位|实景、图纸与机位|读数及取舍|还需要|
|---|---|---|---|
|南入口回折|References/Nanhu/refs/03.jpg 广场正面、05.jpg 西南低机位；003正面、010檐下正对、029斜侧。public03、public05、fit、lowR|两排梁端透空，原横向670 mm净距不可视作缺料。无法定位背后接榫，改做框、板、支承关系可实测的东固定跨。|两端贴墙向上及反看背面，带尺度|
|北侧坡道|031底层、032入口、043北立面、044纵断，[北侧前次剖面](../../../2026-12-28/Library-V33/C/detail.svg)|按中央45 m模型宽推约9 m单侧开口，3.2 m为模型洞高，不能确定各级坡度。|从两侧各拍坡顶、坡脚和相邻门头|
|天井长台|016沿长轴、References/Nanhu/refs/16.jpg剖面索引及[既有横剖](../../../2026-12-28/Library-V33/D/light.svg)|V33台宽2.57 m为推定。视角无法分辨检修走道或深窗台。|侧向正对断面、窗下回看|
|台地灯饰|014夜间局部、05.jpg台阶斜侧、042立面|方形透雕存在，只有相对高度，不能确定侧别与数量。|白天从轴线同时拍到灯座、台阶和入口|
|地下联系|031排座及044低位剖面，[前次中轴](../../../2026-12-28/Library-V33/C/center.svg)|图示−4.050与现模零点对应不明，不能认定地下通路。|地下层总平面、室内外基准及连续行进视频|

[机位表](../../../../Modeling/Library/V34/poses.txt)为 Unity 局部眼位 XYZ、目标 XYZ、垂直视角。public03及fit含移轴，详见 Review33.cs.txt。实景03宽256 px，横向1 px约对应外壳0.4 m量级，不能用于毫米级构造定标。

## 复用资产

- V33 D 原模型延续，#13、16、23、27、63、64、71、73本次由 Modeling/Library/V34/A.py 重算。米制，柱脚、门框和踏面面向约0.5至5 m近景。项目内部复用，未新增第三方模型授权。
- [Poly Haven 资产清单及作者、许可](../../../../Modeling/Library/V29/LICENSES.md)。granite_tile_04 石材2 m、grey_plaster_02 细表面1 m、既有天空环境与 shrub_01 叶片，CC0。铺装测试近至约1 m，叶片与天空仅为环境，未借本轮核定其近景品质。
- [Ahuang 仓库](https://github.com/ruibin666/Ahuangs-skills/tree/37e8070609a00fcbd6774ee3c30712d0934c5125) 中12月21日 AGENTS.md 的阶段内单份工作源、灰模复查，以及12月28日 guide/04-决策记录.md 的阶段交接与未决项管理用于本轮。平台试铺被否决、后台空渲染作废、栏杆反向复查三次决策见自检页。未引入角色项目的插件或素材。
