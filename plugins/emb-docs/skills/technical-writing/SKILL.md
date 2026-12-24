---
name: technical-writing
description: 编写、改写或只读审查正式工程文档，按对象组织内容，保留技术约束和证据边界。Write, rewrite, or review engineering documentation for structure, precision, and fidelity to sources. Exclude casual explanations, code reviews, and standalone design decisions.
when_to_use: 用户要求“整理成维护文档”“把这段改成正式技术说明”“审查文档中的歧义”“根据测试记录写报告”时使用。英文如 "write a design document", "rewrite this specification", "review this document for ambiguity". 单纯询问机制、概述 PR、排查故障或评价方案时不触发。
argument-hint: "[write|rewrite|review] [材料或路径] [交付要求]"
allowed-tools: Read Glob Grep
---

# 工程文档编写与审查

## 原则

1. 文档主题明确。
2. 内容紧扣主题。
3. 脱离上下文仍成立。
4. 引入与主题关联度低的概念，需要有充分理由。

## 规则

1. 数值和结论有来源，未知的写明未知。
2. 要求、当前实现和实测结果分开写。
3. 改写保持原文的条件、边界、例外和约束强度。
4. 审查只读，每项给出位置、问题、影响和最小修订建议。
5. 编写和改写只交付正文。

## 文档种类

| 文档 | 写什么 | 生命周期 |
| --- | --- | --- |
| 目标 | 需求、规格、接口、设计 | 持续修订 |
| 事实 | 板卡、器件、引脚、连接、手册限值、实测约束 | 随实物更新 |
| 交付 | 某个节点交了什么，相对目标做到了哪些 | 写明日期，冻结 |
| 结论 | 某个问题的结论、依据和复现方法 | 写明日期，冻结 |

代码现状的说明标注日期和提交。

## 用词

目标文档的条款用词和句式见[条款写法](references/clauses.md)。项目另有规定时从其规定。
