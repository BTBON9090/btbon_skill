# 驾驶模拟与高精度车辆

`$driving-sim-craft` 用于实车建模、局部修形和驾驶模拟验收。可以从一张暴露问题的照片开始，也可以从 Blender 工程追到游戏实际加载的 GLB，逐层定位偏差。

## 从输入到成片

先按[制作流程](references/production.md)锁定基准、选工具和机位。封闭车身与开放座舱看 [Livis / RB22](references/vehicles-livis-rb22.md)，宽体和双版本看 [Focus RS RX](references/focus-rx43.md)。[六处场地](references/courses.md)覆盖综合驾驶试验场、纽北、图里尼、瑞典、芬兰和卫城。[摄影与回放](references/cinematography.md)说明如何从车外切入驾驶室内英雄镜头、核对动感和导出。

## 五项重点验收

[核心标准与返工条件](SKILL.md)覆盖参数化曲面规整度、全车实体厚度、完全模块化、真实车漆和全场景电影感。白模关掉贴图后要经得起斜看和剖切。开门、开盖后要看得到内板与舱体。进入驾驶位，光影、空气微粒和镜头炫光要随车辆运动与遮挡自然变化。

## 安装与调用

将完整的 `skills/driving-sim-craft/` 文件夹放到个人技能目录，例如 `~/.agents/skills/driving-sim-craft/`。保留 `references/`、`scripts/` 和 `agents/` 的相对位置。在新会话中输入技能名和任务，附上车型、配置、可用的参考图或工程，以及最能看出问题的角度。

> $driving-sim-craft 正面看灯带高度没问题，左前斜看机盖两角却向上挑。请在工作副本里提取白模三视图，用同机位高低斜视对照实车，分开检查平面内收和轮眉隆起。保留中央灯高，修完从另一侧复拍。

> $driving-sim-craft 车库里车门正常，进入驾驶后开门会把内饰甩出去，低头还能看见路面。请找出第一帧异常，检查父级、碰撞、门槛和地板，再验证半开、满开与复位。

> $driving-sim-craft 雨夜压过积水时，轮后水雾、地面反光和胎噪像是各自播放。请用同一路段的干湿对照检查接触时机、速度变化、座舱听感和移动端帧耗。

> $driving-sim-craft 车漆在室外像玻璃，夕阳横光还会穿过 A 柱。请用同款实车的柔光与掠光参考校准漆面，再从驾驶位分开检查丁达尔光束、微粒和变形宽银幕炫光。保留同一路段遮挡前后的对照。

## 选择资料

| 要解决的问题 | 先读什么 |
| --- | --- |
| 三视图看不出的问题，实拍与白模如何对齐 | [多角度案例](references/livis-atlas.md) · [白模校形与截面](references/body-review.md) |
| 灯、镜、轮胎、玻璃、座舱透景和门盖运动 | [实体与装配](references/vehicle.md) · [Livis 与 RB22](references/vehicles-livis-rb22.md) |
| 车漆、贴图、启动、光影、驾校与赛道 | [成像](references/film.md) · [场地](references/stage.md) |
| 车辙、飞溅、悬挂、转角、音效和路书 | [地表与天气](references/weather-road.md) · [驾驶与声音](references/drive.md) |

## 随附工具

- [装配与同机位渲染](scripts/inspect_assembly.py) 在 Blender 后台按连通壳记录拓扑和有向体积，可选输出实材质与白模对照。

- [白模出图](scripts/whitebody_views.py) 通过 Blender 后台运行，默认输出五张正交图和八张透视图。可复用相机、输出反射条纹与截面。先看[运行示例与坐标约定](references/body-review.md#views)。
- [实车与白模对照页](scripts/compare_views.html) 下载后用本地浏览器打开。先在 Blender 匹配透视，再用两对基准点等比对齐，用独立测点查误差。支持并排、叠加、滑动分界和 JSON 导出。测得的是图像像素差。
- [GLB 统计](scripts/glb_report.py) 在技能目录运行 `python3 scripts/glb_report.py car.glb`，检查几何与资源统计。还需在游戏中确认装配、动态表现和性能。

案例按可复用的方法整理。包内不含实车照片、私人对话、车型工程或游戏资产。请使用与目标车型、年款和配置相符且有权使用的资料。

[技能入口](SKILL.md) · [返回技能合集](../../README.md)
