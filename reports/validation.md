# 构建校验记录

- 版本：1.0.1，个人使用初版；调用名由 philosophy-analysis 改为 zhesi。
- 日期：2026-10-08（Asia/Shanghai）。
- 内容依据：用户在本次规划对话中确认的原则、问题分析协议、多轮修正规则与自查约束。
- 交付形态：独立 Skill 目录与 ZIP 包；安装到用户全局技能目录，并推送到公开 GitHub 仓库。
- 运行要求：读取 Markdown；无运行脚本、付费服务或固定连接器依赖。需要外部事实时使用宿主可用检索能力；不可核实时明确限制。

## 已执行

| 检查 | 工具或方法 | 结果 |
|---|---|---|
| 标准 Skill 结构 | skill-creator 的 quick_validate.py | 通过 |
| 包结构与兼容元数据 | yao-meta-skill 的 validate_skill.py | 通过，无警告 |
| UI 元数据一致性 | 对比 openai.yaml 与 interface.yaml 的 interface | 一致 |
| JSON 数据与主文件占位符 | 解析 JSON、检查未完成标记 | 通过 |
| 触发词组冒烟检查 | trigger_eval.py + 包内 trigger-config.json | 8 个正例、6 个负例、4 个近邻例均符合配置预期 |

触发详情见 [trigger-smoke.json](trigger-smoke.json)。该工具使用词组与权重匹配；18/18 只说明这组已知开发样例在此配置下的结果，**不代表真实模型或宿主触发准确率，也不是盲测**。

主文件为 91 行。agents/openai.yaml 为宿主 UI 元数据；agents/interface.yaml 为 Yao 兼容校验元数据，两者显示信息一致。

## 未取得的证据

- 10 个行为案例未执行独立模型运行，见 [behavior-cases.json](../evals/behavior-cases.json) 的 not_run 状态。
- 未进行与普通回答的独立对照、人工盲评或真实用户迁移评测。
- 已检查全局安装文件与源文件一致；实际自动触发尚未进行行为验证。

当前交付证明结构可用、材料齐全；不声称分析质量已优于普通回答。

## 构建后完整性

打包时检查所有 Markdown 本地链接、压缩包路径与逐文件内容一致性；实际结果记录于 [archive-verification.json](archive-verification.json)。该记录覆盖除记录自身以外的所有交付文件。
