# BTDESIGN

BTDESIGN 是面向 UI 设计师、前端工程师与 AI 编程工具的设计工作空间。你可以从一句需求开始，在真实组件组成的场景里调整风格、理解结构，把设计规则与 React / Vue 3 页面代码一起带进项目。

工作流程是：**表达意图 → 选择场景 → 理解设计与结构 → 确认共享规则 → 保存版本 → 交付给开发与 AI**。组件文档、开发指南、设计指南和最佳实践随时可查，创作入口围绕当前项目展开。

在浏览器打开 [BTDESIGN Studio](https://design.btbon.cn)，可直接预览场景、调整主题并导出 React 或 Vue 项目。

本目录包含 Studio、组件库和本地开发服务的完整源码。当前代码版本为 v0.17.0，组件包以本地安装包分发。Studio 与文档网站使用腾讯云 EdgeOne 托管，DeepSeek 接入需要部署者配置服务端密钥。

## 在编程助手里使用

合集中的项目路径为 `skills/btdesign-system/`。将整个目录作为 `btdesign-system` 技能安装到支持 Agent Skills 的助手中。入口 [SKILL.md](SKILL.md) 会按需引用同目录内的组件 API、主题契约和场景源码。启动 Studio 或生成 npm 安装包时才需要安装 Node.js 依赖。

例如，可以让助手处理以下任务。

- `用 $btdesign-system 给现有 Vue 3 成员页接入 DataTable，使用现有分页状态，沿用项目的深浅色主题。`
- `用 $btdesign-system 从团队工作台场景导出 React 页面，列出交付文件和需要连接真实数据的地方。`

### 从原独立仓库迁移

原项目位于 `BTBON9090/btdesign-system`。从合集检出后，先进入 `skills/btdesign-system/`，再执行原有的 npm 命令。现有业务依赖继续使用原来的 `@btdesign/*` 包名和版本。Studio 项目可导出为 JSON 备份，并从 Studio 导入继续编辑。

EdgeOne 原站使用独立仓库的根目录构建。仓库迁移后，站点维护者需核对原项目的 Git 集成是否仍指向独立仓库。如需从合集自动更新，请将代码源设为 `BTBON9090/btbon_skill`、分支设为 `main`、构建根目录设为 `skills/btdesign-system`，并在部署记录中核对提交和正式域名。当前集成状态待维护者验证。具体配置见[部署指南](docs/deployment.md)。

## v0.17：企业组件与共享行为层

本轮提供 **72 个组件族、94 个公开组件**，React 与 Vue 使用相同的部件名称、共享行为规则和主题变量。Vue 另提供安装插件 `BTDESIGNPlugin`。

- 新增 20 个组件族：表单、日历与日期单选/范围、单选与多选、切换与分段控件、列表与文件、树与组织选择、级联、穿梭器、侧边/顶部导航、下拉菜单与高级表格。
- 新增 FormField、FormSection、FormActions、ListItem、ListItemContent、ListItemActions 六个子部件；保留已有 Card、Table、InputGroup 的细分组合。
- 独立的 `@btdesign/engine` 统一同步校验、严格 ISO 日期、树选择与半选、多级表头、树形行筛选排序及根行分页；React / Vue 负责各自的渲染与交互。
- Design Lab 增加组件画布，直接切换组件、框架与状态。「理解每一层」连接设计用途、前端结构与变量，示例代码随选项同步。
- 新增表单、选择、日历、树、导航、列表、浮层、伸缩框和进度九组几何规则；与既有按钮、输入、卡片、字段、表格规则共同支持继承、重置、品牌锁和项目导出。

## 在工作空间里做什么

1. **从意图或场景开始。** 描述使用者、任务与希望传达的感受；连接 DeepSeek 后生成可比较、可修改、可放弃的提案。也可以直接选择团队工作台、项目协作或登录场景。
2. **在真实界面里理解规则。** 切换 React / Vue、深浅色与窄屏预览，操作成员筛选、表单和项目状态。在检查模式中选择页面、按钮、输入、卡片或表格，同时查看设计原因、前端语义、相关变量与组件用法。
3. **让修改影响整套系统。** 品牌基础、语义颜色与组件尺寸由共享主题控制；组件覆盖有明确范围，锁定字段会在编辑和 AI 提案应用时保留。
4. **留下可追溯的决定。** 当前项目自动保存在浏览器；支持撤销、重做、命名版本、前后比较与恢复。重要版本可导出 JSON，交给后续参与者继续使用。
5. **把上下文交给开发。** 复制 AI 上下文，或下载包含项目规范、组件 API、主题、场景源代码及可选组件安装包的 ZIP。

## 当前实现与范围

| 能力     | 当前实现                                                                                |
| -------- | --------------------------------------------------------------------------------------- |
| 场景     | 3 个维护好的场景：团队工作台、项目协作、登录；两种框架均真实渲染                        |
| AI 提案  | 服务端调用 DeepSeek，返回场景选择、名称、文案、主题种子与解释；校验后在浏览器预览与应用 |
| 组件     | 72 个组件族、94 个公开组件；包含表单、日期、层级选择、导航、列表与多级高级表格          |
| 设计规则 | 品牌主色、圆角、密度、字体；深浅色语义颜色；12 类组件几何覆盖、组件画布与品牌锁         |
| 项目记录 | 一个本地活动项目、最多 20 个命名快照；当前会话最多 50 步撤销记录                        |
| 迁入     | 风格映射预览、只读源码审计、报告筛选与处理建议                                          |
| 交付     | `AGENTS.md`、机器可读项目与组件约定、主题 CSS、同源 React/Vue 页面代码、安装说明        |

AI 当前在这三个场景中选择并配置内容与主题，不生成任意应用架构或新的组件实现。组件画布用于验证规则与复制组件用法，不是拖拽页面搭建器。场景里的成员、项目、设置和登录操作是本地示例；认证、邮件、权限与持久化需接入业务服务。

Form 提供同步校验与字段状态；日期采用 `YYYY-MM-DD`；时间选择使用浏览器原生时间输入，不包含时间范围与时区处理。树与组织选择使用本地数据。DataTable 支持多级表头、树形行、筛选排序、分页、选择及基础编辑；暂不包含虚拟滚动、拖动列宽、任意单元格合并或远程自动加载。FileList 展示文件状态，不负责上传。完整边界与用法见 [企业组件指南](docs/enterprise-components.md)。

本地版本与品牌锁用于编辑流程；当前没有云端项目列表、协作账号、租户权限或组织审批服务。浏览器数据不是跨设备备份，导出的项目文件可用于保存与转交。

## 本地运行

需要 Node.js **22.12 或更高版本**与 npm。BTDESIGN 在 `skills/btdesign-system/` 下维护独立的 npm workspaces。下文的 npm 命令和产物路径均以该目录为起点。

```sh
git clone https://github.com/BTBON9090/btbon_skill.git
cd btbon_skill/skills/btdesign-system
npm ci
npm run dev
```

网站默认在 `http://127.0.0.1:5173`，AI API 在 `http://127.0.0.1:8787`。开发命令先构建包、生成可下载的安装包，再启动网站和 API。网站源码由 Vite 热更新；修改组件包或场景定义后，应重新运行 `npm run build:packages`，同步包产物与导出源代码。

仓库不附带可用的服务端密钥。手动编辑、场景预览与导出无需连接模型；启用 AI 时：

```sh
cp .env.example .env
# 在 .env 中填写 DEEPSEEK_API_KEY，然后重启开发服务。
```

模型和接口地址由服务端 `AI_MODEL`、`AI_BASE_URL` 配置。生产环境还要求独立的 `LAB_API_TOKEN`；浏览器只在当前页面内存中使用该访问令牌，模型密钥保留在服务端。未配置或请求失败时显示连接状态与错误，不会用预设结果冒充 AI 回复。详见 [AI 接入说明](docs/ai-api.md)。

## 从 Studio 启动新项目或接入已有系统

在「开发交付」中可以检查每个文件，再复制上下文或下载项目包：

```text
AGENTS.md                    给编程助手的设计与实现约定
.btdesign/system.json         ProjectSpec：场景、内容、主题、策略与版本格式
.btdesign/components.json     72 个组件族及可组合子部件的 API 与语义变量映射
App.tsx 或 App.vue           当前场景的页面组件
app.css / theme.css          页面样式与深浅色主题
package.json / vite.config.ts 运行依赖与 Vite 配置
index.html / main.tsx 或 .ts  启动入口
tsconfig.json / base.css      类型检查与基础页面样式
README.md                    安装与接入说明
btdesign-project.json         Studio 项目恢复文件
packages/*.tgz               可选的 engine、tokens 与对应框架安装包
```

页面主体和 Studio 预览来自同一份 React/Vue 渲染定义与样式。构建时提取定义，浏览器导出静态源码；导出的独立页面补充模式切换与操作反馈，移除 Studio 检查器。交付包含完整的 Vite + TypeScript 前端脚手架。保持「包含组件安装包」开启，解压后在项目目录执行 `npm install`、`npm run dev` 即可启动；`npm run build` 执行类型检查并生成静态网站。React 图标及所选 Inter 字体依赖已声明。运行仍需网络安装框架与构建工具；未包含组件包时，需先补齐 `packages/` 下的 engine、tokens 与所选框架三个本地 tgz。

脚手架不包含业务后端；认证、邮件、权限和持久化需接入自己的服务。已有项目也可只复制 App 与主题/场景 CSS，按包内 README 安装运行时依赖，不覆盖已有入口和构建配置。

组件包尚未发布到 npm。可从项目 ZIP 获取本地安装包，或在 BTDESIGN 目录运行：

```sh
npm run pack:libs
```

产物位于 `apps/docs/public/downloads/`，共有 engine、tokens、React、Vue 四个包。把前两个共享包和对应框架包复制至目标项目，以实际路径安装：

```sh
# 目标项目已安装 React / React DOM 18 或 19
npm install ./btdesign-engine-0.17.0.tgz ./btdesign-tokens-0.17.0.tgz ./btdesign-react-0.17.0.tgz

# 或目标项目已安装 Vue 3.4+、低于 4
npm install ./btdesign-engine-0.17.0.tgz ./btdesign-tokens-0.17.0.tgz ./btdesign-vue-0.17.0.tgz
```

包提供 ESM 与 TypeScript 声明。基础使用示例：

```tsx
import { Button, Card } from '@btdesign/react';
import '@btdesign/tokens/styles.css';
import './theme.css';

export default function App() {
  return (
    <Card>
      <h1>团队工作空间</h1>
      <Button>开始构建</Button>
    </Card>
  );
}
```

Vue 使用同名组件及 `v-model` / slots；样式顺序同样为基础组件样式、导出主题、业务样式。用 `data-theme="light"` 或 `data-theme="dark"` 切换导出 CSS 的模式，动态局部主题使用 `createTheme(theme, mode)`。详见 [主题契约](docs/theme-contract.md)。

## 命令与项目结构

| 命令                                                                     | 用途                                           |
| ------------------------------------------------------------------------ | ---------------------------------------------- |
| `npm run dev`                                                            | 构建包与下载产物，启动 Studio、文档与本地 API  |
| `npm run build`                                                          | 构建库、API、下载包与网站                      |
| `npm test`                                                               | 检查主题、组件、项目契约、AI API 与迁移工具    |
| `npm run typecheck`                                                      | 构建包并检查网站类型                           |
| `npm run pack:libs`                                                      | 生成 engine / tokens / React / Vue 四个安装包  |
| `npm run verify:examples`                                                | 严格检查实验台实际生成的 React / Vue 示例代码  |
| `npm run verify:packages`                                                | 在独立项目安装四包，检查导出、SSR 和消费类型   |
| `npm run migrate:audit -- /path/to/app --framework react --out ./report` | 只读审计并创建报告；Vue 使用 `--framework vue` |

```text
packages/engine/     无框架依赖的校验、日期、树、表格与选项行为
packages/tokens/     主题结构、生成逻辑、共享组件 CSS
packages/core/       项目规范、组件注册表、设计知识、AI 上下文与源码交付
packages/react/      React 组件与类型
packages/vue/        Vue 3 组件与类型
apps/docs/           Studio、真实场景、检查器、迁入工具与文档
apps/api/            DeepSeek 配置/场景提案 API、本地服务与测试
api/                 Vercel 函数入口
scripts/             开发启动、打包、只读迁移审计
```

## 构建与部署

```sh
npm test
npm run build
npm run verify:examples
node scripts/verify-packages.mjs --skip-pack
```

静态网站产物为 `apps/docs/dist/`，Node API 为 `apps/api/dist/`。可在 Vercel 导入 `BTBON9090/btbon_skill`，将 Root Directory 设为 `skills/btdesign-system` 以使用本目录的 `vercel.json`，或将静态网站部署在个人网站的子目录，通过同源反向代理提供 API。例如：

```sh
BASE_PATH=/design-system/ VITE_API_BASE_URL=/design-system/api npm run build
```

静态托管不会自动提供 AI 服务，GitHub Actions 也不会自动发布网站或 npm 包。部署方式、环境变量与回滚步骤见 [部署指南](docs/deployment.md)。

## 进一步了解

- [项目架构与扩展](docs/architecture.md)
- [主题、项目格式与品牌约束](docs/theme-contract.md)
- [框架与组件支持边界](docs/compatibility.md)
- [企业组件用法与能力边界](docs/enterprise-components.md)
- [带入现有风格与渐进迁移](docs/migration.md)
- [DeepSeek 接入与错误处理](docs/ai-api.md)
- [验证记录](docs/verification.md)

自动检查覆盖代表性语义、主题计算、项目校验、源代码一致性与接口行为。真实业务仍需验证自己的数据、状态、目标设备和辅助技术使用方式。BTDESIGN 原创代码采用 [MIT License](LICENSE)，第三方依赖及字体保留各自许可。
