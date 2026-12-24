# embedded-skills

面向**嵌入式软件工程**的 Claude Code skills 集合。每个 skill 把嵌入式开发中的一类工作（写驱动、板级 bring-up、代码审查、协议文档、方案设计、项目管理、仓库维护）沉淀成可复用、可评测、带版本的工作方法，在任何项目中安装后即可调用。

本仓库本身是一个 [Claude Code 插件市场](https://code.claude.com/docs/en/plugin-marketplaces)：按工作领域分成多个插件，按需安装。

## 快速开始

### 1. 安装

在任意项目的 Claude Code 会话中执行：

```text
/plugin marketplace add MD-20880/embedded-skills
/plugin install emb-project@embedded-skills     # 按需安装领域插件
```

如果希望团队成员打开项目就自动获得本市场，在项目根目录执行一次下面的命令，并提交生成的 `.claude/settings.json`：

```bash
claude plugin marketplace add MD-20880/embedded-skills --scope project
```

### 2. 使用 skill

- **自动触发**：直接描述任务（如“帮我看看这个 issue 能不能关”），Claude 会按 skill 的描述自动选用。
- **手动调用**：输入 `/<插件名>:<skill名>`，如 `/emb-project:issue-tracking`。

### 3. 更新

```text
/plugin marketplace update embedded-skills
```

也可以在 `/plugin` → Marketplaces 中为本市场开启自动更新。插件只有在版本号变化时才会更新。

## 插件目录

| 插件 | 领域 | 已发布 skill | 说明 |
| --- | --- | --- | --- |
| [emb-repo](plugins/emb-repo/README.md) | 仓库管理 | `artifact-conventions` | 受控文件登记；MCU 引脚资料（`mcu-pin-map` 开发中） |
| [emb-design](plugins/emb-design/README.md) | 方案设计 | `adr-write` | 架构决策记录（ADR） |
| [emb-review](plugins/emb-review/README.md) | 嵌入式代码审查 | — | 中断与并发、内存与栈、可移植性专项审查 |
| [emb-docs](plugins/emb-docs/README.md) | 工程文档 | — | 文档编写、改写与审查（`writing-style` 开发中） |
| [emb-project](plugins/emb-project/README.md) | 项目管理 | `issue-tracking` | issue（问题、验证、缺陷、任务）、证据等级、总览、EVT/DVT 阶段门禁 |
| [emb-board](plugins/emb-board/README.md) | 板级支持 | — | 暂无 skill |
| [emb-product](plugins/emb-product/README.md) | 产品级支持 | — | 暂无 skill |
| [emb-test](plugins/emb-test/README.md) | 测试支持 | — | 暂无 skill |
| [emb-utils](plugins/emb-utils/README.md) | 常用工具支持 | — | 暂无 skill |

每个插件 README 列出了它的 skill。

## 仓库结构

```text
embedded-skills/
├── .claude-plugin/marketplace.json   # 市场目录：登记全部插件
├── plugins/<插件>/                   # 一个领域一个插件，插件名统一以 emb- 开头
│   ├── .claude-plugin/plugin.json    #   插件清单（含语义化版本号）
│   ├── README.md / CHANGELOG.md      #   插件说明、skill 清单、变更记录
│   ├── skills/<skill>/               #   SKILL.md + references/ + scripts/ + assets/
│   └── evals/<skill>/<用例>/         #   claude plugin eval 评测用例
├── templates/                        # 新建 skill 与评测用例的模板
├── tools/                            # lint_skills.py（规范检查）、new_skill.py（脚手架）
├── docs/                             # 架构、编写规范、评测、发布流程
├── .claude/skills/new-skill/         # 本仓库专用：引导 Claude 和你一起沉淀新 skill
└── .github/workflows/                # CI：规范检查 + 官方校验；评测（手动触发）
```

## 核心约定

| 约定 | 内容 | 详见 |
| --- | --- | --- |
| 分层 | skill 只写**通用方法**；项目事实写在各项目自己的文档和代码里 | [架构说明](docs/architecture.md) |
| 命名 | 插件 `emb-<领域>`，skill 用 kebab-case 动宾或名词短语，调用形如 `/emb-design:adr-write` | [编写规范](docs/authoring-guide.md) |
| 语言 | 正文中文；`description` 中英并列，提升自动触发命中率 | [编写规范](docs/authoring-guide.md) |
| 质量 | 每个 skill 至少一个正向和一个反向评测用例；PR 必须通过 lint 与官方校验 | [评测指南](docs/evals.md) |
| 版本 | 每个插件独立语义化版本，改动即升版本并写 CHANGELOG | [发布流程](docs/release.md) |

## 参与贡献

新增或修改 skill 的完整流程见 [CONTRIBUTING.md](CONTRIBUTING.md)。在本仓库中打开 Claude Code，输入 `/new-skill`，Claude 会通过对话收集你的经验，然后起草 skill 和评测用例。

## 文档

- [文档索引](docs/README.md)
