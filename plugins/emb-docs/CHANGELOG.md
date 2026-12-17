# emb-docs 变更记录

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [0.3.0] - 2026-12-17

### 新增

- `technical-writing` 新增[文档种类](skills/technical-writing/references/document-kinds.md)：正式文档固定为决策、定义、交付三大类共八种，并列出不写成文档的内容和归属层级（产品级文档放在独立的文档仓库）。

### 变更

- `technical-writing` 流程第 2 步先确定文档种类。现状和实现说明改为一次性快照，标注日期和提交，不作为长期维护的文档。
- 叙述与用词改为引用现有标准：条款用词按 GB/T 1.1—2020 附录 C（应、宜、可、能），英文按 RFC 2119 和 RFC 8174；行为条款句式按 EARS；操作教程按 Diátaxis 和 Google developer documentation style guide。原自定义的“必须、不得、建议、允许”用词表删除。
- 信息组织表改为按八种文档给出主线，原“架构与设计”“测试报告”两行分别并入现状快照和阶段交付说明。

## [0.2.0] - 2026-12-17

### 新增

- `technical-writing` 支持编写、改写和只读审查，提供叙述、信息组织及改写示例。
- 新增设计说明编写、接口约束保留、验收证据审查和普通问答不触发四个评测用例。

## [0.1.0] - 2026-10-06

### 新增

- 插件骨架与 skill 规划清单（尚无已发布 skill）。
