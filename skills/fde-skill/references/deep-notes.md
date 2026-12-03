# FDE 公开课程逐课笔记

本文件按 Claude Academy 的公开文字课时梳理。FDE 路径的伙伴课程与 Academy 同名课程可能使用不同版本、课节数和示例；以下记录仅代表实际读取的公开版本，不能作为伙伴版逐课内容的证明。课程中的型号、命令和可用性可能变化，实施前核对当时的官方文档。阅读日期：2026-12-03。

## AI capabilities and limitations

[课程目录](https://academy.claude.com/courses/ai-capabilities-and-limitations)列出 13 课和测验。已阅读 13 个非测验课节的文字、页面上的练习说明；视频本身、交互模拟的每一步及测验未完成。用生成机制、知识、工作记忆和可控性四条轴辨别失败，并依据问题风险选择核验强度。

| 课节 | 记录 |
| --- | --- |
| Intro | 列出近期 4–6 项真实 AI 任务，标注首次可用还是需返工。将人类协作的 4D 与系统的四项属性对应。 |
| What We Mean by AI | 区分生成内容与分类、排序，针对每项任务先标记最可能影响质量的属性。 |
| How AI Gets Its Character | 预训练形成模式预测能力，后续训练塑造助手行为。注意迎合、啰嗦、过度谨慎及信心与准确性不匹配。用带错误前提的提问与邀请反驳的版本比较。 |
| Next Token Prediction | 流畅表述不等于来源可靠。人名、数字、时间、引用和网址值得逐项核实；在熟悉领域比较普通问题与要求精确事实的输出。 |
| Try It Out: Next Token Prediction | 马尔可夫词语接续模拟演示频次表、概率分布、采样与温度等设置。大型语言模型使用更复杂的神经网络及上下文，练习中的简单表仅用于解释采样。 |
| Knowledge | 无工具时模型知识受训练覆盖与截止时间约束。比较常见、冷门、新近和地方知识，补充可信资料或检索。 |
| Try It Out: Knowledge | 二维与三维语义空间演示文档和问题的向量邻近度、top-k 检索及余弦相似度。向量相似是相关性的线索，实际答案仍需看原文和权限。 |
| Working Memory | 对照无背景、提供真实约束和新会话三种情况。上下文截断和长输入中的重要细节遗漏需要检查，外部状态或人工记录可保存关键事实。 |
| Try It Out: Working Memory | 练习用首尾与中段的信息回忆说明长上下文中的位置效应。实践中以目标模型、长度和任务实测，不把某次研究的幅度当作所有模型的保证。 |
| Steerability | 把输出格式、实际目标和检查点分开写。测试多步骤推导是否产生误差累积；字面满足要求但用户仍不满意时，回到目标描述。 |
| Try It Out: Steerability | 比较“缩短”“更专业”“增加细节”的字面修改与明示受众、目的后的结果，观察隐藏意图如何影响质量。 |
| When Properties Collide / Next Steps | 用生成与知识缺口诊断虚构事实，用工作记忆和可控性诊断长会话漂移。对一项真实任务写下本周采用的一个核查、上下文或检查点改动。 |

FDE 的转化：客户问“模型为什么把政策说错”时，先分别确认正确政策是否被检索、是否进入当前上下文、答案引用是否吻合，再选择修复；不要把所有错误都归因于模型本身。

## AI Fluency for builders

[课程目录](https://academy.claude.com/courses/ai-fluency-for-builders)。已读取 9 个非测验文字课时，未操作视频或提交测验。

| 课节 | 记录 |
| --- | --- |
| Welcome | 写一页 builder brief，说明用户、问题、个人责任、技术和时间约束，以及希望委派给 AI 的工作。 |
| 4D Framework | Delegation 决定分工，Description 传递需求，Discernment 评估产物，Diligence 对交付与后果负责。描述与辨别构成日常内循环，委派与尽责约束整体。 |
| AI capabilities & limitations | 在熟悉领域比较不同受众解释、虚构来源、时效变化与困难细节，记录哪些任务可委派、哪些需强审查。 |
| Delegation & toolkit | 先拆问题，再按自动化、协作增强或有边界的代理行动分配。诊所等待时间项目第一阶段交付问题简报、委派计划和 5–7 条可观察验收条件。 |
| Description & building | 需求翻译链是用户表述 → 产品需求 → 技术方案 → AI 指令 → 测试。诊所案例从“方便查等待时间”具体化到手机可用、数据不可用及诊所关闭等情况，再请人实际操作。 |
| Discernment for code | 可运行的程序仍可能在并发、安全或规模条件下失败。观察用户自行操作，记录三个需要改变的地方。 |
| Discernment for user experience | 将体验反馈转成流程、信息层级、交互、反馈与错误处理，并审查颜色对比、键盘及屏幕阅读器可用性。 |
| Stand behind what you build | 上线前解释代码、复核边界案例、识别被排除的人、明确误用风险与反馈渠道；上线后基于真实用户反馈迭代。 |
| Closure | 用一个本周真实任务串联四项能力：分配与判断，写出需求翻译链，审查技术及体验，决定是否愿意承担结果。 |

FDE 的转化：先陪客户定义用户可以观察到的结果，再设计实现与衡量，交付时让客户实际试用并交接维护责任。

## Claude Platform 101

[课程目录](https://academy.claude.com/courses/claude-platform-101)。已读取全部 13 个文字课时；未运行需 API 密钥的代码，未提交测验。

| 课节 | 记录 |
| --- | --- |
| What is the Claude Platform? | 平台提供 API、SDK、命令行和控制台；课程把能力拆为基础调用、运行基础设施与运营控制。客服草拟示例从读取工单到 API 再呈现在按钮旁。 |
| Your first API call | 请求包含模型、输出预算、消息和可选系统指令；响应可能有多个不同类型的内容块。密钥通过环境变量管理。 |
| Choosing the right model | 用 20–30 个代表样本比较质量、延迟、token、价格与纠错成本，再选择满足要求的型号；版本 ID 以使用时文档为准。 |
| The agent loop explained | 发送消息与工具定义，处理工具请求，把带调用 ID 的结果反馈并继续；结束、截断和拒绝等状态不能一律重复请求。 |
| What is tool use? | 定义名称、具体描述和输入模式，应用负责执行客户端工具。课程演示手写循环及 SDK tool runner；工具描述与参数均需实测。 |
| What is thinking? | 在多步推理或权衡任务比较推理强度对质量、延迟和成本的影响；复杂度低时先测是否确有收益。 |
| Built-in tools | 区分服务端执行的搜索、抓取、代码执行，与应用端执行的工具；结果块和实际权限、费用与工具配置一起核对。 |
| Skills | 封装可按需加载的步骤和资源；课程示例通过 API 上传并在请求中配置，实际权限和运行环境按当前文档设置。 |
| MCP | 用标准协议发现外部工具，限制连接的工具范围，并保留服务端鉴权；第三方维护不代表使用方无需管理权限。 |
| Context management | 按需读取、压缩、缓存和跨会话记忆解决不同问题。明确保存客户重要事实与来源，验证压缩后是否遗漏。 |
| What are managed agents? | 课程展示托管环境中的会话、工具、流事件、独立评估、记忆和多智能体等能力；外部发送与权限仍需管理。 |
| Building your first managed agent | 建立 agent、environment、session 和事件流；先接收事件再启动，依据 idle 的原因判断是否完成，断线恢复时去重。 |
| Building with Claude Code | 指定文件、实现模式和验收状态，让编码工具补全后审阅差异与运行结果。 |

## Claude Code 101

[课程目录](https://academy.claude.com/courses/claude-code-101)。已读取 12 个文字课时；未安装软件、运行命令或完成测验。

| 课节 | 记录 |
| --- | --- |
| What is Claude Code? | 编码智能体可在权限范围内读代码、改文件、运行命令及利用工具；工作目录、授权和上下文决定可见范围。 |
| How Claude Code works | 读取上下文、行动、观察与验证形成循环；了解不同权限模式和压缩可能造成的信息丢失。 |
| Installing | 课程介绍终端、IDE、桌面与 Web 的不同入口和前提，版本、计划及安装方式以当前官方页面为准。 |
| Your first prompt | 写清期望的界面和约束，先查看计划、再选择适当授权。 |
| Explore → plan → code → commit | 先定位代码及依赖，明确验收，再实现和核对结果；对有风险的变更采用独立视角审查。 |
| Context management | 明确当前任务与需要保留的限制；课程介绍检查上下文、压缩及新会话，注意摘要并不等于原始证据。 |
| Code review | 看实际 diff，包括未跟踪文件，留意范围外更改、削弱的测试、新依赖和硬编码；逐项核实审查发现。 |
| CLAUDE.md | 用项目说明、命令和可检查约定减少重复交代；只保留在后续任务持续有用的内容。 |
| Subagents | 隔离上下文可用于相对独立的调查或审查；任务边界、交接证据及工具权限需说清。 |
| Skills | 根据描述按任务加载知识；项目和个人作用范围不同。课程正文修正了视频中自定义命令只能手动触发的旧说法。 |
| MCP | 明确本地、用户或项目范围，按任务关闭不需要的连接；授权应由目标系统执行。 |
| Hooks | 事件和匹配条件决定脚本何时运行。前置事件可阻止调用，后置事件发生时操作已执行；审查脚本失败和未覆盖的执行路径。 |

## Claude Code in action

[课程目录](https://academy.claude.com/courses/claude-code-in-action)。已读取 9 个非测验文字课时；未配置账户、CI、插件或执行测验。

| 课节 | 记录 |
| --- | --- |
| Steering long sessions | 先定义范围和完成条件；压缩时指定应保留的上下文，分支错误时回退。独立工作树减少并行任务互相覆盖。 |
| Writing a CLAUDE.md that Claude actually follows | 长指令会竞争注意力，写清可检查约定。导入文件有助组织，仍占上下文。需要强制执行的规则应落在真正受控的执行层。 |
| Verification skills | 将重复的测试、差异检查和证据报告封装到按需加载的技能；检查测试是否被弱化，自动触发仍需观察实际效果。 |
| Permission modes | 模式决定哪些操作需要人工、自动审查或直接拒绝；自动审查意图不等于测试功能正确。 |
| Hooks | 事件、匹配条件和脚本共同决定覆盖范围。课程特别说明 Stop、缺失脚本和 JSON 输出的特殊情况；使用前应按当前版本测试成功和失败路径。 |
| Scheduled tasks and headless | 云端计划任务、命令行非交互模式和 SDK 适用于不同运行环境。课程提醒默认分支、权限及上下文加载行为均需核实。 |
| GitHub Actions and Code Review | 托管审查侧重 PR 发现，Action 可执行 CI 任务。无人在场时限制权限、可用工具和循环次数，并验证日志与退出状态。 |
| Trust it: Verifying unsupervised runs | 从原始提交比较 diff 和新文件，核实测试实际运行，用新上下文审查较高风险变更。 |
| Plugins | 插件可打包技能、代理、hooks 和 MCP 配置。安装前阅读实际执行的代码与配置；多个 hook 会叠加，团队迁移时避免重复运行。 |

## Introduction to Model Context Protocol

[课程目录](https://academy.claude.com/courses/introduction-to-model-context-protocol)。已读取 10 个非测验文字课时；未运行需要密钥的示例或完成测验。伙伴版页面显示 16 讲，课节数与此版本不同。

| 课节 | 记录 |
| --- | --- |
| Introducing MCP | 服务端把外部系统能力以标准协议暴露给客户端；服务方维护接口实现，应用仍负责授权及风险控制。 |
| MCP clients | 客户端发现工具、将定义提供模型、转发调用并把执行结果传回模型；连接使用哪种传输取决于实现。 |
| Defining tools | 以文档读取、查找替换演示 Python SDK 装饰器、类型和描述如何生成输入模式与注册工具。示例数据在内存中。 |
| Server inspector | 独立连接服务器，检查工具参数、返回值及连续读写后的状态；还要测试错误和边界。 |
| Implementing a client | 包装连接生命周期，实现列工具与调用工具，将结果传回模型；课件演示异步资源清理。 |
| Defining resources | 静态 URI 和带参数的 URI 可暴露文档列表或内容，MIME 类型帮助客户端解释数据。 |
| Accessing resources | 应用读取资源，为文档提及和自动完成提供上下文，并根据类型解析返回值。 |
| Defining prompts | 服务端提供带参数的可复用提示，检查器可验证填参后的消息。课件的文档编辑示例应另行施加写入权限控制。 |
| Prompts in the client | 客户端列出可用提示，填入文档 ID，再向模型提供构造好的消息。 |
| MCP review | 课程将工具、资源、提示分别按模型、应用和用户发起的典型交互加以区分；具体实现仍应按实际调用方和权限验证。 |

## Introduction to agent skills

[课程目录](https://academy.claude.com/courses/introduction-to-agent-skills)。已读取 6 个文字课时，未安装插件或执行示例。

| 课节 | 记录 |
| --- | --- |
| What are skills? | 用 SKILL.md 和触发描述封装重复且任务相关的做法；个人与项目目录的共享范围不同。 |
| Creating your first skill | 示例把 PR 描述流程写成技能，验证触发与输出；冲突时注意企业、个人、项目及命名空间优先级。 |
| Configuration and multi-file skills | 入口写触发条件与核心步骤，较长资料放按需引用的文件。课程中特定宿主的 allowed-tools 行为不能直接套到其他平台。 |
| Skills vs. other features | 长期通用约定、按需技能、隔离执行上下文、事件 hook 与外部工具协议各有职责。 |
| Sharing skills | 项目仓库、插件与组织托管分别适用于不同共享范围；新上下文不一定继承当前会话中的技能。 |
| Troubleshooting | 检查名称、frontmatter、描述触发、冲突和依赖。触发用自然请求实测，格式校验不能代替行为验证。 |
