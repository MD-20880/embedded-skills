---
name: writing-style
description: 工程文档的写作风格，用于编写、改写和只读审查正式工程文档，保留技术约束和证据边界。Writing style for drafting, rewriting, and reviewing engineering documentation with fidelity to sources. Exclude casual explanations, code reviews, and standalone design decisions.
when_to_use: 用户要求“整理成维护文档”“把这段改成正式技术说明”“审查文档中的歧义”“根据测试记录写报告”时使用。英文如 "write a design document", "rewrite this specification", "review this document for ambiguity". 单纯询问机制、概述 PR、排查故障或评价方案时不触发。
argument-hint: "[write|rewrite|review] [材料或路径] [交付要求]"
allowed-tools: Read Glob Grep
---

# 写作风格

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

## 引用标准

- 文档类型：[Diátaxis 文档象限](https://diataxis.fr/)。
- 中文条款用词：GB/T 1.1—2020 附录 C。
- 英文条款用词：RFC 2119、RFC 8174。
- 行为条款句式：EARS（Easy Approach to Requirements Syntax）。
