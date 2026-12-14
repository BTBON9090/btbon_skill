# BTBON 的技能与插件

这里集中维护 BTBON 自制的 AI 技能和插件。点开技能名称可以查看适用场景、调用示例和配套资料。

| 技能 | 用途 | 示例 |
| --- | --- | --- |
| [驾驶模拟与高精度车辆](skills/driving-sim-craft/README.md) | 在 Blender 中对照实车校正白模，排查驾驶舱穿模、车门开合与灯具问题，并验证材质、路面、声音和操控。 | `$driving-sim-craft` 正面看灯带没问题，为什么前斜看两角还在上挑？ |
| [智能体可靠性工程](skills/agent-reliability/README.md) | 设计工具调用流程，排查重复执行、错误交接和循环失控，并为发布建立可复核的评估。 | `$agent-reliability` 退款请求超时后，怎样验证重试只会退一次？ |
| [FDE 企业交付与职业教练](skills/fde-skill/README.md) | 发掘企业需求、诊断现场问题，把试点周报转为决策简报，核算采用与价值，并通过对照案例训练 FDE。 | `$fde-skill` 试点使用率很低，如何判断问题并决定是否扩张？ |
| [哲思](skills/zhesi/README.md) | 运用哲学与社会科学梳理现实困惑，区分事实、解释与价值判断，形成可以尝试和调整的行动。 | `$zhesi` 两份工作分别满足收入和成长，我该怎样比较？ |
| [BTDESIGN 设计系统](skills/btdesign-system/README.md) | 用现有设计变量、React / Vue 3 组件和场景构建界面，或把已有界面迁入 BTDESIGN。目录内包含 Studio 和组件库完整源码。 | `$btdesign-system` 用 Vue 3 的现成组件搭一个可筛选的成员列表。 |

## 安装与调用

在 Codex 中，将所需的整个 `skills/<名称>/` 文件夹放入个人技能目录（默认 `~/.codex/skills/`）。在新会话中输入表格里的 `$技能名` 和任务。BTDESIGN 作为技能使用时可直接阅读配套指南。要启动 Studio 或构建组件包，请按其 README 的本地运行步骤操作。

## 目录约定

- 每个独立技能使用 `skills/<名称>/`，其中 `SKILL.md` 给助手使用，`README.md` 给使用者阅读。参考文档、脚本和评测案例随技能存放。
- 独立插件使用 [plugins/](plugins/README.md)，按插件名分目录。目前还没有独立插件。
- 新增技能或插件时，同一提交中更新本页索引，并在项目自己的 README 中写明用途、安装方式和至少一个可直接使用的例子。项目自带的许可证保留在相应目录。
