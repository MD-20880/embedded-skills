# emb-utils · 常用工具

不限于某块板或某个产品阶段的工具。

## Skills

| Skill | 调用方式 | 状态 | 作用 |
| --- | --- | --- | --- |
| [writing-style](skills/writing-style/SKILL.md) | `/emb-utils:writing-style` | 🚧 开发中 | 编写、改写或只读审查工程文档，保留原始约束和证据范围 |
| [adr-write](skills/adr-write/SKILL.md) | `/emb-utils:adr-write` | ✅ 已发布 | 编写和维护架构决策记录，采用 Nygard 格式，用 adrs 命令新建、取代、改状态和链接 |
| [artifact-conventions](skills/artifact-conventions/SKILL.md) | `/emb-utils:artifact-conventions` | ✅ 已发布 | 用 YAML 登记表管理受控文件：哈希检查、冻结、历史追溯和基线导出 |

> 状态说明：✅ 已发布（含评测用例）；🚧 开发中（已提供用例，行为评测待运行）。新增 skill 的流程见仓库根目录 [CONTRIBUTING.md](../../CONTRIBUTING.md)。

## 依赖的工具

`adr-write` 使用 [adrs](https://github.com/joshrotenberg/adrs) 命令行工具（`cargo install adrs` 或 `brew install adrs`）。没有安装时按同样的格式手写。

## 受控文件 hash 提醒

插件启用时，`hooks/hooks.json` 注册一个只读 hook：

| 时机 | 注入内容 | 大约体积 | 开关 |
| --- | --- | --- | --- |
| 编辑文件后（`PostToolUse`，Edit / Write） | 仅当改的是**启用了 hash 校验的受控文件**时：提示更新 hash，或提示该文件已冻结、应撤销 | 约 200 字符，其余情况不输出 | `integrity_reminders` |

hook 只读取插件自身文件和项目登记表，不审批、不拦截、不写入仓库、不访问网络。编辑提醒在编辑完成后才送达，所以它不能阻止编辑，只能让 Claude 立即补上 hash 或撤销；最终由项目 CI 把关。

### 关闭自动注入

安装 `emb-utils` 就会带上这些 hook。不需要时可以关闭：

- 在 Claude Code 中打开 `/config`，找到 `emb-utils` 的“受控文件 hash 提醒 / Registry hash reminders”，设为关闭；或
- 在终端执行：`echo '{"integrity_reminders":"false"}' | claude plugin configure emb-utils@embedded-skills --values-stdin`

### 运行要求

- **Python 3.8 及以上**：hook 经 `hooks/run-python.sh` 启动，依次尝试 `python3`、`python`、`py -3`，用第一个真正能运行的；只装了 python.org 版 Python（没有 `python3`）的 Windows 也能用。都不可用时，Claude Code 会显示 hook 错误，提醒你安装 Python。
- **Windows 需要 Git for Windows**：Claude Code 在 Windows 上通过 Git Bash 运行 hook 命令（Bash 工具同样需要它）。没有 Git Bash 时 hook 无法启动，会显示 hook 错误；不影响 skill 的手动调用。
- hook 读写一律按 UTF-8 处理，不受 Windows 中文系统本地编码（cp936 / GBK）影响；项目路径含中文也可以。

修改 hook 后，运行 `python3 skills/artifact-conventions/scripts/selfcheck.py` 自检（仓库 lint 也会自动运行它）。

## 安装

```text
/plugin marketplace add MD-20880/embedded-skills
/plugin install emb-utils@embedded-skills
```

## 版本

当前版本见 [.claude-plugin/plugin.json](.claude-plugin/plugin.json)，变更记录见 [CHANGELOG.md](CHANGELOG.md)。
