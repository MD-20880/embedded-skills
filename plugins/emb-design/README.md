# emb-design · 方案设计

记录架构决策：背景是什么、选了什么、带来什么影响。

## 适用场景

- 需要留下可追溯的架构决策记录（ADR）

## Skills

| Skill | 调用方式 | 状态 | 作用 |
| --- | --- | --- | --- |
| [adr-write](skills/adr-write/SKILL.md) | `/emb-design:adr-write` | ✅ 已发布 | 编写和维护架构决策记录，采用 Nygard 格式，用 adrs 命令新建、取代、改状态和链接 |

> 状态说明：✅ 已发布（含评测用例）。新增 skill 的流程见仓库根目录 [CONTRIBUTING.md](../../CONTRIBUTING.md)。

## 依赖的工具

`adr-write` 使用 [adrs](https://github.com/joshrotenberg/adrs) 命令行工具（`cargo install adrs` 或 `brew install adrs`）。没有安装时按同样的格式手写。

## 安装

```text
/plugin marketplace add MD-20880/embedded-skills
/plugin install emb-design@embedded-skills
```

## 版本

当前版本见 [.claude-plugin/plugin.json](.claude-plugin/plugin.json)，变更记录见 [CHANGELOG.md](CHANGELOG.md)。
