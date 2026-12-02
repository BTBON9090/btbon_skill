---
name: btdesign-system
description: 使用 BTDESIGN 现有 React 或 Vue 3 组件和主题变量实现页面、调整品牌主题，或从 Studio 场景生成可交付项目。适用于用户指定 BTDESIGN、项目已使用 @btdesign 包或已有 Studio 导出文件的任务。
---

# 使用 BTDESIGN

先确认业务项目的框架和已有设计资料。已有 Studio 导出包时，从其中的 `AGENTS.md`、`.btdesign/system.json` 和 `.btdesign/components.json` 取得场景、品牌锁和组件约定，再按任务查阅本目录内的资料。

- **实现组件。** 从[组件注册表](packages/core/src/registry.ts)定位现有部件，按所用框架核对 [React API](packages/react/README.md) 或 [Vue API](packages/vue/README.md)。保持各框架约定的受控状态、事件与插槽。复杂表单、树和表格的适用条件见[企业组件指南](docs/enterprise-components.md)。
- **调整主题。** 读取项目现有的主题与锁定字段。按[主题契约](docs/theme-contract.md)选择品牌、深浅色语义或组件级覆盖。页面依次加载 `@btdesign/tokens/styles.css`、项目 `theme.css` 和业务样式。[tokens API](packages/tokens/README.md)
- **交付场景。** 团队工作台、项目协作和登录已有[场景实现](apps/docs/src/studio/ScenePreview.tsx)。基于已确认的项目配置，通过 Studio 的「开发交付」或 core 的 `getProjectFiles(project)` 取得对应框架的页面、CSS 和项目约定。已有业务项目按需接入页面和主题，数据与认证沿用业务实现。[交付 API](packages/core/README.md)
- **安装组件包。** 使用 Studio 导出的本地 tgz，或从 BTDESIGN 项目目录运行 `npm ci` 和 `npm run pack:libs`。安装 engine、tokens 和所选框架的对应版本。若任务涉及旧组件迁移，从[迁移指南](docs/migration.md)确认可映射的组件及需手工适配的交互。[运行与安装说明](README.md)
