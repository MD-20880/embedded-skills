# emb-docs · 工程文档

编写、改写和审查工程文档，明确技术约束、实现状态和验证范围。

## 适用场景

- 将设计资料或测试记录整理成可独立查阅的文档
- 修订既有文档，审查歧义、约束变化和证据范围
- 定义板间 / 设备间通信协议
- 为协议生成测试向量与校验脚本
- 检查规范与代码实现是否一致
- 编写交付、验收类文档

## Skills

| Skill | 调用方式 | 状态 | 作用 |
| --- | --- | --- | --- |
| protocol-spec | `/emb-docs:protocol-spec` | 📝 规划中 | 编写协议规范：帧格式、字段、状态机、时序、错误处理、版本演进 |
| test-vectors | `/emb-docs:test-vectors` | 📝 规划中 | 从协议规范生成测试向量与自动校验脚本 |
| spec-impl-consistency | `/emb-docs:spec-impl-consistency` | 📝 规划中 | 逐条比对规范与实现，输出差异清单 |
| delivery-doc | `/emb-docs:delivery-doc` | 📝 规划中 | 编写交付与验收文档：范围、验收项、判据、记录模板 |
| [technical-writing](skills/technical-writing/SKILL.md) | `/emb-docs:technical-writing` | 🚧 开发中 | 编写、改写或只读审查工程文档，保留原始约束和证据范围 |

> 状态说明：✅ 已发布（含评测用例）；🚧 开发中（已提供用例，行为评测待运行）；📝 规划中（名称与范围可能调整）。新增 skill 的流程见仓库根目录 [CONTRIBUTING.md](../../CONTRIBUTING.md)。

## 技术写作

| 调用示例 | 交付内容 |
| --- | --- |
| `/emb-docs:technical-writing write 根据设计记录编写接口说明` | 按职责、交互和异常路径组织的正文 |
| `/emb-docs:technical-writing rewrite 将以下草稿改成正式规范` | 保留数值边界、例外和约束强度的修订稿 |
| `/emb-docs:technical-writing review docs/update.md` | 按位置列出问题、影响和建议，不修改文件 |

正式文档固定为决策、定义、交付三大类共八种，见[文档种类](skills/technical-writing/references/document-kinds.md)。现状和实现说明按一次性快照交付，不作为长期维护的文档。

可直接用自然语言指定任务。普通技术问答、代码审查和方案选型不触发。仅提供独立材料时可直接处理，无需项目画像。

## 依赖的项目画像章节

1 项目概述、5 目录约定、8 文档约定。画像规范见 [profile-spec](../emb-repo/skills/project-profile/references/profile-spec.md)。涉及硬件或验收时按需读取第 2、7 节。缺少画像时按需查阅仓库资料。

## 安装

```text
/plugin marketplace add MD-20880/embedded-skills
/plugin install emb-docs@embedded-skills
```

## 版本

当前版本见 [.claude-plugin/plugin.json](.claude-plugin/plugin.json)，变更记录见 [CHANGELOG.md](CHANGELOG.md)。
