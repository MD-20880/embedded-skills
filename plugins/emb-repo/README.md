# emb-repo · 项目 Repo 管理

维护嵌入式仓库的“地基”：项目画像、受管理文件约定、目录与构建、文档索引和版本发布。

## 适用场景

- 项目首次接入 embedded-skills（先建项目画像）
- 新增板子 / 硬件版本 / 程序时按约定落位
- 保持 README 与文档索引和实际目录一致
- 发版时整理变更记录

## Skills

| Skill | 调用方式 | 状态 | 作用 |
| --- | --- | --- | --- |
| [project-profile](skills/project-profile/SKILL.md) | `/emb-repo:project-profile` | ✅ 已发布 | 建立 / 更新 / 核查项目画像 `docs/embedded-profile.md`，供所有 skills 共用 |
| [artifact-conventions](skills/artifact-conventions/SKILL.md) | `/emb-repo:artifact-conventions` | ✅ 已发布 | 用 YAML 登记表管理受控文件：哈希检查、冻结、历史追溯和基线导出 |
| repo-layout | `/emb-repo:repo-layout` | 📝 规划中 | 梳理或执行目录与构建约定：新增板、硬件版本、程序时的落位与改动清单 |
| docs-index-sync | `/emb-repo:docs-index-sync` | 📝 规划中 | 检查并同步 README、文档索引与实际目录 |
| release-notes | `/emb-repo:release-notes` | 📝 规划中 | 整理版本变更记录与发布说明 |
| [mcu-pin-map](skills/mcu-pin-map/SKILL.md) | `/emb-repo:mcu-pin-map` | 🚧 开发中 | 将网表整理为单个 MCU 的引脚 Markdown，绑定实际来源 SHA-256；支持生成、更新和只读来源检查 |

> 状态说明：✅ 已发布（含评测用例）；🚧 开发中（实现和评测用例已加入，正式行为评测待运行）；📝 规划中（名称与范围可能调整）。新增 skill 的流程见仓库根目录 [CONTRIBUTING.md](../../CONTRIBUTING.md)。

## 来源绑定的 MCU 引脚资料

`/emb-repo:mcu-pin-map create|update|check` 从已导出的网表生成单个板卡版本、单个 MCU 的引脚速查文档，供驱动与 bring-up 工作按需读取。输入先捕获为临时快照，完整生成后同时写入正文及来源摘要；`check` 只读返回 CURRENT、STALE 或 UNVERIFIABLE，不提供“只刷新 SHA”来认可旧正文的操作。

来源绑定不是硬件一致性验证：SHA 匹配不保证提取正确、不证明网表由当前原理图导出，也不证明实板接线。仅有 Git LFS 指针时不能声称已读取源文件。人工备注与自动提取事实分开，并在更新时保留。

脚本仅使用 Python 标准库；在 Git 工作树捕获来源时调用 Git 查询 LFS 属性。每个输入固定记录摘要模式，后续校验不依赖 Git 是否可用。元数据采用 JSON 对象形式的 YAML frontmatter，不需要新增解析依赖。模板、字段和使用流程见 [mcu-pin-map](skills/mcu-pin-map/SKILL.md)。不修改项目画像、不新增 hook；通过 project-profile 的现有更新流程加入资料链接后，再在项目规则或消费者工作流中接入“使用前检查来源”。

## 受控文件 hash 提醒

插件启用时，`hooks/hooks.json` 注册一个只读 hook：

| 时机 | 注入内容 | 大约体积 | 开关 |
| --- | --- | --- | --- |
| 编辑文件后（`PostToolUse`，Edit / Write） | 仅当改的是**启用了 hash 校验的受控文件**时：提示更新 hash，或提示该文件已冻结、应撤销 | 约 200 字符，其余情况不输出 | `integrity_reminders` |

hook 只读取插件自身文件和项目登记表，不审批、不拦截、不写入仓库、不访问网络。编辑提醒在编辑完成后才送达，所以它不能阻止编辑，只能让 Claude 立即补上 hash 或撤销；最终由项目 CI 把关。

### 关闭自动注入

所有领域插件都依赖 `emb-repo`，所以安装任何一个插件都会带上这些 hook。不需要时可以关闭：

- 在 Claude Code 中打开 `/config`，找到 `emb-repo` 的“受控文件 hash 提醒 / Registry hash reminders”，设为关闭；或
- 在终端执行：`echo '{"integrity_reminders":"false"}' | claude plugin configure emb-repo@embedded-skills --values-stdin`

### 运行要求

- **Python 3.8 及以上**：hook 经 `hooks/run-python.sh` 启动，依次尝试 `python3`、`python`、`py -3`，用第一个真正能运行的；只装了 python.org 版 Python（没有 `python3`）的 Windows 也能用。都不可用时，Claude Code 会显示 hook 错误，提醒你安装 Python。
- **Windows 需要 Git for Windows**：Claude Code 在 Windows 上通过 Git Bash 运行 hook 命令（Bash 工具同样需要它）。没有 Git Bash 时 hook 无法启动，会显示 hook 错误；不影响 skill 的手动调用。
- hook 读写一律按 UTF-8 处理，不受 Windows 中文系统本地编码（cp936 / GBK）影响；项目路径含中文也可以。

修改 hook 后，运行 `python3 skills/artifact-conventions/scripts/selfcheck.py` 自检（仓库 lint 也会自动运行它）。

## 依赖的项目画像章节

全部章节（本插件负责生成画像）；artifact-conventions 不读取画像。画像规范见 [profile-spec](../emb-repo/skills/project-profile/references/profile-spec.md)；项目中尚无画像时，先运行 `/emb-repo:project-profile`。

## 安装

```text
/plugin marketplace add MD-20880/embedded-skills
/plugin install emb-repo@embedded-skills
```

## 版本

当前版本见 [.claude-plugin/plugin.json](.claude-plugin/plugin.json)，变更记录见 [CHANGELOG.md](CHANGELOG.md)。
