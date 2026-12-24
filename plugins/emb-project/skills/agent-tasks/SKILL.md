---
name: agent-tasks
description: 编写交给 AI agent 或同事执行的 issue，并验收交回的 PR 和实板测试结果。Write execution issues for AI agents or colleagues, and accept the PRs and board-test results they deliver.
when_to_use: 要把目标拆给 Codex、Claude 等 agent 或同事执行，或要验收他们交回的 PR、实板测试结果时使用。触发语如“把这个阶段拆成 agent 能做的 issue”“写一个给 Codex 的执行 issue”“验收这个 PR”；"split this milestone into agent tasks", "write an execution issue for an agent", "review this agent PR for acceptance"。判断 issue 类型和能否关闭用 issue-tracking，记录架构决策用 adr-write。
argument-hint: "[阶段 issue、执行 issue 或 PR]"
allowed-tools: Read Glob Grep
---

# 交给他人执行的 issue

项目已有执行流程和 issue 模板时，按项目的来。没有时用本页的流程和 [execution-issue.md](assets/execution-issue.md)。

## 分层

| 层 | 载体 | 内容 | 何时关闭 |
| --- | --- | --- | --- |
| 目标 | milestone 和一个父 issue | 要交付的成果和截止日 | 所有阶段通过 |
| 阶段 | 子 issue | 进入下一阶段需要的证据 | 证据齐全，决策人确认 |
| 执行 | 阶段下的子 issue | 一个执行方能独立交付的一件事 | 验收通过 |

## 角色

| 角色 | 负责 |
| --- | --- |
| 决策人 | 确定目标，派发执行 issue，批准协议、接口变更和阶段结论，合并 PR |
| 统筹方 | 编写执行 issue，建议执行方，验收，合并后更新并关闭 issue |
| 执行方 | 完成 issue 范围内的工作并交付 |

执行方不验收自己的交付。统筹方自己执行时，由另一个执行方审查。

## 流程

执行 issue 带 `exec` 标签，用 `agent:<执行方>` 标明当前执行方，用以下标签标明状态：

| 状态 | 含义 | 下一步 |
| --- | --- | --- |
| `status:draft` | 草稿 | 决策人确认并指定执行方，改为 `ready` |
| `status:ready` | 可以执行 | 执行方完成后改为 `review`，无法继续时改为 `blocked` |
| `status:blocked` | 等待外部条件或决定 | 条件满足后改回 `ready` |
| `status:review` | 已交付，等待验收 | 通过则合并并关闭，不通过改为 `changes` |
| `status:changes` | 需要修改 | 执行方在同一个 PR 或 issue 中修改，完成后改为 `review` |

返工多次仍不通过时，交决策人处理。

验收通过后，决策人合并 PR。统筹方在执行 issue 中写明交付记录并关闭，再勾选阶段 issue 中对应的完成定义。阶段的执行 issue 全部关闭后，统筹方给出[阶段门禁](../issue-tracking/SKILL.md#总览与阶段门禁)结论，由决策人确认。

## 编写

1. 一个执行 issue 只交给一个执行方，最多对应一个 PR。现有 issue 已经满足时直接使用，不另建。
2. 开发和实板测试分成两个 issue，实板测试加 `needs:hw` 标签。开发 PR 可以先合并，实板项在实板测试通过前不勾选。
3. 执行方只能看到仓库和 issue。需要的数值和决定写进正文，并注明来源。
4. 范围写成目录，没有列出的都不改。
5. 完成定义可以直接检验，写明条件、单位和[证据等级](../issue-tracking/SKILL.md#证据等级)。
6. 停止条件只写确实无法继续的情况，并写明停止前怎样重试。

## 交付

1. PR 写明执行过的验证及结果、没有执行的验证及原因、与 issue 不一致的地方。
2. PR 用 `Refs` 引用执行 issue，不用 `Closes`。
3. 会影响以后构建、运行或判定的内容提交到仓库，包括可复用的测试源码和脚本。
4. 实板测试的结论和关键数据写在 issue 中，注明固件的提交和 SHA-256。原始日志不进仓库。
5. 协议、接口或硬件行为不清楚，或者需要改动范围外的内容时，停下提问。
6. 受阻时写明卡在哪一步、试过什么、需要什么才能继续。不受影响的部分继续完成。

## 验收

1. 能在主机上运行的测试，由验收方重新运行。
2. 逐条对照完成定义和范围，每条结论指向具体证据。编译通过和主机测试不能代替实板结果。
3. 核对实现与协议、接口一致，寄存器、时序和容量等数值有来源，没有加入无依据的限制。
4. 一次查完全部内容，再提出修改意见。自动审查的意见先核实，再决定是否修改。
5. 结论为通过、不通过或有条件通过，有条件通过写明限制和确认人。证据不足时写明缺什么，不下结论。
