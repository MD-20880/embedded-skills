# emb-docs 变更记录

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [0.3.0] - 2026-12-17

### 新增

- `technical-writing` 新增[文档种类](skills/technical-writing/references/document-kinds.md)：文档分为目标、事实、交付、结论四种。目标文档写规范句，事实文档只记录物理事实并带来源，交付和结论带日期并冻结。
- 叙述与用词新增原则“主题相关性”：每篇文档脱离产生它的语境后仍应成立，按主题、读者和阅读目的选择信息，主题纯度与主题覆盖率分别评估。流程、审查和自检随之调整。
- 新增脱离语境写作的评测用例 `context-free`。

### 变更

- `technical-writing` 流程第 2 步先确定文档种类。代码现状的说明改为一次性快照，标注日期和提交。
- 叙述与用词改为引用现有标准：条款用词按 GB/T 1.1—2020 附录 C（应、宜、可、能），英文按 RFC 2119 和 RFC 8174；行为条款句式按 EARS；操作教程按 Diátaxis 和 Google developer documentation style guide。原自定义的“必须、不得、建议、允许”用词表删除。

## [0.2.0] - 2026-12-17

### 新增

- `technical-writing` 支持编写、改写和只读审查，提供叙述、信息组织及改写示例。
- 新增设计说明编写、接口约束保留、验收证据审查和普通问答不触发四个评测用例。

## [0.1.0] - 2026-10-06

### 新增

- 插件骨架与 skill 规划清单（尚无已发布 skill）。
