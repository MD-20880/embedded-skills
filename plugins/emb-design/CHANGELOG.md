# emb-design 变更记录

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [0.3.2] - 2026-12-24

### 变更

- 移除 README 中规划但没有实现的 skill，说明与现有 skill 一致。

## [0.3.1] - 2026-12-24

### 变更

- README 删除项目画像说明，不再依赖 `emb-repo`。

## [0.3.0] - 2026-12-24

### 变更

- `adr-write` 精简为五条规则、adrs 命令和引用标准。不再读取项目画像。
- 用户要求记录时直接写入文件，不再逐步等待确认。`Accepted` 仍然只在决策人明确表态后设置。
- 没有安装 adrs 时，按同样的格式手写。
- `## Status` 改成中文后 `adrs status` 静默失败，已在 adrs 0.15.0 上复测。
- 评测用例 `supersede-needs-confirm` 改为 `supersede-direct-write`，检查直接写入。新用例尚未运行。

### 移除

- 自定义的“决策信息”章节、是否需要 ADR 的判断条件、分步流程、自检清单和示例。项目已有的附加章节照旧遵循。
- 修改关联 issue 的步骤。

## [0.2.0] - 2026-10-06

### 新增

- `adr-write`：起草和维护架构决策记录（ADR）。
  - 格式：Nygard 兼容模式，与 adrs、adr-tools 兼容；四个章节标题和状态词保留英文，正文用项目语言；末尾附“决策信息”（决策人、确认、关联 issue）。
  - 每一步落地前由人确认：新建、改状态、取代、链接、修改关联 issue。新建为 `Proposed`，决策人明确表态后才改为 `Accepted`。
  - Decision 中必须写被否决的方案及理由；尚未拍板的部分列为待决问题。
  - 必须安装 adrs；取代、改状态、链接都用 adrs 命令。`references/adrs-commands.md` 记录了 adrs 0.12.1 的实测行为和坑。
  - 评测用例：`supersede-needs-confirm`（推翻已有 ADR，且用户要求直接写）1.00、`no-trigger`（选型对比）1.00，各 1 次。

## [0.1.0] - 2026-10-06

### 新增

- 插件骨架与 skill 规划清单（尚无已发布 skill）。
