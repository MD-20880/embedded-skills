---
name: agent-tasks
description: 按仓库规定的流程，编写交给 AI agent 或同事执行的 issue，验收交回的 PR 和实板测试结果；仓库没有流程时帮助建立。Write execution issues for AI agents or colleagues and accept what they deliver, following the workflow defined in the repository; help set one up if it is missing.
when_to_use: 要把目标拆给 Codex、Claude 等 agent 或同事执行，或要验收他们交回的 PR、实板测试结果时使用。触发语如“把这个阶段拆成 agent 能做的 issue”“写一个给 Codex 的执行 issue”“验收这个 PR”“给这个仓库建一套 agent 执行流程”；"split this milestone into agent tasks", "write an execution issue for an agent", "review this agent PR for acceptance"。判断 issue 类型和能否关闭用 issue-tracking，记录架构决策用 adr-write。
argument-hint: "[阶段 issue、执行 issue 或 PR]"
allowed-tools: Read Glob Grep
---

# 交给他人执行的 issue

执行流程和规则由仓库规定，包括角色、状态、交付要求和验收标准。这样 Codex、Claude 等不同的执行方读到的是同一份规则。

## 编写和验收

1. 读取仓库的流程文档和 issue 模板。先看 `AGENTS.md` 或 `CLAUDE.md` 的指引，再找 `docs/` 和 `.github/ISSUE_TEMPLATE/`。
2. 按仓库的规定编写或验收。
3. 仓库没有流程文档时，按 [agent-workflow.md](assets/agent-workflow.md) 和 [execution-issue.md](assets/execution-issue.md) 完成这次工作，并建议用户建立流程。

## 建立流程

用户要求建立流程时：

1. 把 [agent-workflow.md](assets/agent-workflow.md) 复制到仓库的 `docs/`，把 [execution-issue.md](assets/execution-issue.md) 复制到 `.github/ISSUE_TEMPLATE/`，加上该平台要求的文件头。
2. 与用户确定决策人、统筹方、执行方，以及需要调整的规则。
3. 在 `AGENTS.md` 中加入流程文档的链接。
4. 确认流程用到的标签已经建好。

之后以仓库中的版本为准，修改也在仓库中进行。
