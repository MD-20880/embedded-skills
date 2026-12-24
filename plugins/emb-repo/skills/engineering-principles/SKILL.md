---
name: engineering-principles
description: 嵌入式工程开发的默认原则和规则，用于判断需求、协议、ADR、Issue、实现与验证的关系，以及契约冲突、文档归属和交接。Default principles and rules for engineering decisions, contracts, document ownership, evidence and handoff.
when_to_use: 用户讨论“方案和协议什么关系”“两份协议冲突怎么办”“草案能不能当正式规范”“多个 Agent 并行开发的边界”“设计文档该怎么拆”“开发成果怎么交接”时使用；also for contract conflicts, document boundaries, change impact and handoff. 普通写代码或语法解释不触发。
allowed-tools: Read Glob Grep
---

# 工程默认原则

项目的正式约束和用户的明确要求优先。

## 原则

1. 需求、方案、协议、Issue、ADR、代码和测试各有角色，不互相代替。
2. 假设可以随时推翻，写明范围和版本的承诺才能作为其他工作的前提。
3. 以当前有效的版本为依据，历史记录和 Demo 只用于追溯。
4. 已写明、已实现、已验证分开陈述，主机测试不等于实板验证。
5. 接手的人不翻聊天记录和历史 PR 就能继续。
6. 不添加没有明确用处的流程和文档。

## 规则

1. 相互矛盾的契约不得合入主线；多版本并存时，写明各自的适用范围和兼容规则。
2. 门禁、上限和拒绝条款必须有具体来源，并写明撤销条件。
3. 模块文档只写本模块；跨模块的合计、优先级和取舍写进联合文档。
4. 同一个数值或同一条规则只在一处定义。
5. `docs/` 以外的 README 在本目录内自包含。
6. 项目声明了受管理文件类型的，按 `/emb-repo:artifact-conventions` 登记。
