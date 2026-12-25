# emb-common · 通用

多种职责都会用到的 skill。

## 收录标准

多种职责都会用到的 skill 放在这里；只属于一种职责的，放到对应的 `emb-design`、`emb-review`、`emb-develop` 或 `emb-mgmt`。

## Skills

| Skill | 调用方式 | 状态 | 作用 |
| --- | --- | --- | --- |
| [writing-style](skills/writing-style/SKILL.md) | `/emb-common:writing-style` | 🚧 开发中 | 编写、改写或只读审查工程文档，保留原始约束和证据范围 |

> 状态说明：✅ 已发布（含评测用例）；🚧 开发中（已提供用例，行为评测待运行）。新增 skill 的流程见仓库根目录 [CONTRIBUTING.md](../../CONTRIBUTING.md)。

## writing-style 用法

| 调用示例 | 交付内容 |
| --- | --- |
| `/emb-common:writing-style write 根据设计记录编写接口说明` | 按职责、交互和异常路径组织的正文 |
| `/emb-common:writing-style rewrite 将以下草稿改成正式规范` | 保留数值边界、例外和约束强度的修订稿 |
| `/emb-common:writing-style review docs/update.md` | 按位置列出问题、影响和建议，不修改文件 |

可直接用自然语言指定任务。普通技术问答、代码审查和方案选型不触发。

## 安装

```text
/plugin marketplace add MD-20880/embedded-skills
/plugin install emb-common@embedded-skills
```

## 版本

当前版本见 [.claude-plugin/plugin.json](.claude-plugin/plugin.json)，变更记录见 [CHANGELOG.md](CHANGELOG.md)。
