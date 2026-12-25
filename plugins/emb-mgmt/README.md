# emb-mgmt · 管理

管理嵌入式产品开发的推进过程：让每个 issue 一眼看出“完没完、卡在哪、谁拍板”，并回答“离下一个开发阶段还差什么”。

## 适用场景

- 新建、改写、拆分、分诊、复核或关闭 issue / 工单（GitHub、GitLab、Jira、飞书等任何工具）
- 判断一个 issue 能不能关闭，验收条件和判据怎么写
- 做 open issue 清单、验证矩阵、项目总览
- EVT / DVT / PVT / MP 阶段评审：能不能进入下一阶段
- 为项目建立 issue 模板、标签和管理规范
- 登记、修改或取代受控文件，检查登记表

## Skills

| Skill | 调用方式 | 状态 | 作用 |
| --- | --- | --- | --- |
| [issue-tracking](skills/issue-tracking/SKILL.md) | `/emb-mgmt:issue-tracking` | ✅ 已发布 | 四类 issue（问题、验证、缺陷、任务）的写法与关闭方式，证据等级 L0–L4，总览与阶段门禁检查 |
| [artifact-conventions](skills/artifact-conventions/SKILL.md) | `/emb-mgmt:artifact-conventions` | ✅ 已发布 | 用 YAML 登记表管理受控文件：哈希检查、冻结、历史追溯和基线导出 |

> 状态说明：✅ 已发布（含评测用例）；🚧 开发中（已提供用例，行为评测待运行）。新增 skill 的流程见仓库根目录 [CONTRIBUTING.md](../../CONTRIBUTING.md)。

## 与其他插件的分工

| 场景 | 用哪个 |
| --- | --- |
| 验证项的判据、判定与关闭（“过没过”） | `emb-mgmt:issue-tracking` |
| 技术方案的取舍与决策记录 | `emb-design:adr-write`；对应的“问题”issue 以 ADR 作为答案，问题 issue 的“决策记录”链接 ADR |

## 受控文件 hash 提醒

插件启用时，`hooks/hooks.json` 注册一个只读 hook：

| 时机 | 注入内容 | 大约体积 | 开关 |
| --- | --- | --- | --- |
| 编辑文件后（`PostToolUse`，Edit / Write） | 仅当改的是**启用了 hash 校验的受控文件**时：提示更新 hash，或提示该文件已冻结、应撤销 | 约 200 字符，其余情况不输出 | `integrity_reminders` |

hook 只读取插件自身文件和项目登记表，不审批、不拦截、不写入仓库、不访问网络。编辑提醒在编辑完成后才送达，所以它不能阻止编辑，只能让 Claude 立即补上 hash 或撤销；最终由项目 CI 把关。

### 关闭自动注入

安装 `emb-mgmt` 就会带上这些 hook。不需要时可以关闭：

- 在 Claude Code 中打开 `/config`，找到 `emb-mgmt` 的“受控文件 hash 提醒 / Registry hash reminders”，设为关闭；或
- 在终端执行：`echo '{"integrity_reminders":"false"}' | claude plugin configure emb-mgmt@embedded-skills --values-stdin`

### 运行要求

- **Python 3.8 及以上**：hook 经 `hooks/run-python.sh` 启动，依次尝试 `python3`、`python`、`py -3`，用第一个真正能运行的；只装了 python.org 版 Python（没有 `python3`）的 Windows 也能用。都不可用时，Claude Code 会显示 hook 错误，提醒你安装 Python。
- **Windows 需要 Git for Windows**：Claude Code 在 Windows 上通过 Git Bash 运行 hook 命令（Bash 工具同样需要它）。没有 Git Bash 时 hook 无法启动，会显示 hook 错误；不影响 skill 的手动调用。
- hook 读写一律按 UTF-8 处理，不受 Windows 中文系统本地编码（cp936 / GBK）影响；项目路径含中文也可以。

修改 hook 后，运行 `python3 skills/artifact-conventions/scripts/selfcheck.py` 自检（仓库 lint 也会自动运行它）。

## 安装

```text
/plugin marketplace add MD-20880/embedded-skills
/plugin install emb-mgmt@embedded-skills
```

## 版本

当前版本见 [.claude-plugin/plugin.json](.claude-plugin/plugin.json)，变更记录见 [CHANGELOG.md](CHANGELOG.md)。许可：issue-tracking 沿用原仓库的 [MIT 许可](skills/issue-tracking/LICENSE)。
