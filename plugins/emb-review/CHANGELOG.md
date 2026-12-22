# emb-review 变更记录

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [0.2.0] - 2026-12-22

### 新增

- `pr-review`：为审查人整理 PR 的审查视角。`scripts/pr_facts.py` 从 GitHub PR 或本地分支只读收集事实（目录分布、跨目录移动、新增依赖、提交说明小标题、新写与搬移的行、门禁/数值/日志线索、测试与文档改动），skill 按十个角度（位置排第一）列出相关代码、事实和可以问作者的问题，不给可合并与否的结论。

## [0.1.0] - 2026-10-06

### 新增

- 插件骨架与 skill 规划清单（尚无已发布 skill）。
