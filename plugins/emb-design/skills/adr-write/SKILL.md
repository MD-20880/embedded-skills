---
name: adr-write
description: 编写和维护架构决策记录（ADR），采用 Nygard 格式，用 adrs 命令新建、取代、改状态和链接。Write and maintain architecture decision records in Nygard format with the adrs CLI.
when_to_use: 用户要求记录、推翻或修改一个架构决定时使用。触发语如“把这个决定记下来”“写个 ADR”“之前那个决定作废”“改成 Accepted”；"write an ADR", "record this decision", "supersede ADR 3". 方案还在比较时不触发。
argument-hint: "[要记录的决定，或 ADR 编号与操作]"
allowed-tools: Read Glob Grep Bash(adrs *)
---

# 架构决策记录

## 规则

1. 只有决策人明确表态的内容才写进 Decision，未定的写进 Consequences。
2. 状态默认为 `Proposed`，决策人明确表态后为 `Accepted`。
3. Decision 写明被否决的方案及理由；材料中没有的，写明没有。
4. 推翻已有决定时，新建 ADR 取代旧的，不改旧 ADR 的 Context 和 Decision。
5. 目录、语言和附加章节遵循项目已有的 ADR。

## 工具

使用 [adrs](https://github.com/joshrotenberg/adrs)。没有安装时，按同样的格式手写。

| 操作 | 命令 |
| --- | --- |
| 新建 | `adrs new --no-edit "<标题>"` |
| 取代 | `adrs new --no-edit --supersedes <旧编号> "<标题>"` |
| 改状态 | `adrs status <编号> <状态>` |
| 链接 | `adrs link <源> "Amends" <目标>` |
| 检查 | `adrs doctor` |

## 注意事项

- 章节标题 `## Status`、`## Context`、`## Decision`、`## Consequences` 保留英文。
- `## Status` 改成中文后，`adrs status` 提示成功，但文件中的状态不变（adrs 0.15.0 实测）。

## 引用标准

- 格式和各章节内容：Michael Nygard，[Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions.html)。
