---
name: agent-tasks
description: 编写交给 AI agent 或同事执行的 issue，并验收交回的 PR 和实板测试结果。Write execution issues for AI agents or colleagues, and accept the PRs and board-test results they deliver.
when_to_use: 要把目标拆给 Codex、Claude 等 agent 或同事执行，或要验收他们交回的 PR、实板测试结果时使用。触发语如“把这个阶段拆成 agent 能做的 issue”“写一个给 Codex 的执行 issue”“验收这个 PR”；"split this milestone into agent tasks", "write an execution issue for an agent", "review this agent PR for acceptance"。判断 issue 类型和能否关闭用 issue-tracking，记录架构决策用 adr-write。
argument-hint: "[阶段 issue、执行 issue 或 PR]"
allowed-tools: Read Glob Grep
---

# 交给他人执行的 issue

项目已有执行流程和 issue 模板时，按项目的来。没有时用 [execution-issue.md](assets/execution-issue.md)。

## 编写

1. 一个执行 issue 只交给一个执行方，最多对应一个 PR。现有 issue 已经满足时直接使用，不另建。
2. 开发和实板测试分成两个 issue。
3. 执行方只能看到仓库和 issue。需要的数值和决定写进正文，并注明来源。
4. 范围写成目录，没有列出的都不改。
5. 完成定义可以直接检验，写明条件、单位和[证据等级](../issue-tracking/SKILL.md#证据等级)。
6. 停止条件只写确实无法继续的情况，并写明停止前怎样重试。

## 执行受阻

执行方在 issue 中写明卡在哪一步、试过什么、需要什么才能继续。不受影响的部分继续完成。

## 验收

1. 执行方不验收自己的交付。
2. 逐条对照完成定义和范围，每条结论指向具体证据。编译通过和主机测试不能代替实板结果。
3. 会影响以后构建、运行或判定的内容提交到仓库，包括可复用的测试源码和脚本。
4. 实板测试的结论和关键数据写在 issue 中，注明固件的提交和 SHA-256。原始日志不进仓库。
5. 结论为通过、不通过或有条件通过。证据不足时写明缺什么，不下结论。
6. 执行 issue 在验收后关闭，PR 用 `Refs` 引用它，不用 `Closes`。
