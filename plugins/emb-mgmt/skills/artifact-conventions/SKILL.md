---
name: artifact-conventions
description: 用 YAML 登记表管理仓库中的受控工程文件：登记身份、状态和适用范围，用 SHA-256 检查修改，冻结已取代的文件，追溯历史和导出基线。Manage controlled engineering files with a YAML registry, SHA-256 integrity checks, frozen revisions, history and baselines.
when_to_use: 项目有或要建立受控文件登记表，并需要登记、修改、移动、取代、归档受控文件，或检查登记表时使用；"把这个文件纳入文控" "登记这份协议" "登记表检查失败" "导出这个版本的受控基线"；"register a controlled document", "registry hash mismatch", "export a baseline". 普通源码、临时脚本和笔记不触发。
argument-hint: "[文件或登记表操作]"
allowed-tools: Read Glob Grep Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/registry_check.py check *) Bash(python3 tools/registry_check.py check *) Bash(python ${CLAUDE_SKILL_DIR}/scripts/registry_check.py check *) Bash(python tools/registry_check.py check *) Bash(py -3 ${CLAUDE_SKILL_DIR}/scripts/registry_check.py check *) Bash(py -3 tools/registry_check.py check *) Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/registry_check.py history *) Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/registry_check.py baseline *) Bash(python3 tools/registry_check.py history *) Bash(python3 tools/registry_check.py baseline *) Bash(python ${CLAUDE_SKILL_DIR}/scripts/registry_check.py history *) Bash(python ${CLAUDE_SKILL_DIR}/scripts/registry_check.py baseline *) Bash(python tools/registry_check.py history *) Bash(python tools/registry_check.py baseline *) Bash(py -3 ${CLAUDE_SKILL_DIR}/scripts/registry_check.py history *) Bash(py -3 ${CLAUDE_SKILL_DIR}/scripts/registry_check.py baseline *) Bash(py -3 tools/registry_check.py history *) Bash(py -3 tools/registry_check.py baseline *)
---

# 受控文件登记

登记表默认为 `docs/engineering-artifacts.yaml`，项目另有指定时按项目的。示例见 [engineering-artifacts.example.yaml](assets/engineering-artifacts.example.yaml)。

## 规则

1. 只登记本仓库中的文件。外部系统中的文档先导出并提交进仓库，原链接写在 `source`。
2. 哪些类型需要登记，以登记表的 `types` 为准。
3. 登记不等于批准。`active` 需要有批准依据，与正文状态冲突时报告，不自行改写任何一方。
4. 受控文件的新建、修改、移动、取代和归档，与登记表在同一变更中更新。
5. 只更新本次有意修改的文件的哈希，其他不一致报告给用户。
6. `superseded` 和 `archived` 的文件已冻结，不得修改；需要变更时新建文件，用 `supersedes` 取代。用户明确要求时才使用 `--allow-frozen`。

## 登记表

顶层字段：

| 字段 | 内容 |
| --- | --- |
| `schema_version` | 登记表结构版本，当前为 `1` |
| `integrity` | 设为 `sha256` 后启用哈希检查，可选 |
| `coverage` | 设为 `partial` 表示尚未登记全部受控文件，可选 |
| `types` | 受控文件的类型，每个类型用 `purpose` 说明用途 |
| `artifacts` | 条目列表 |

条目字段：

| 字段 | 内容 |
| --- | --- |
| `id` | 唯一编号，文件移动或改名时不变 |
| `type` | `types` 中声明的类型 |
| `path` | 仓库根目录起的相对路径 |
| `status` | `draft`、`active`、`superseded` 或 `archived` |
| `scope` | 适用范围列表，未确定时写 `["pending"]` |
| `sha256` | 启用哈希检查时必填，由工具写入 |
| `revision`、`source`、`supersedes` | 版本、来源、被取代的编号，可选 |

## 工具

项目中有 `tools/registry_check.py` 时用它，否则用 `${CLAUDE_SKILL_DIR}/scripts/registry_check.py`。需要 Python 3 和 PyYAML。

| 操作 | 命令 |
| --- | --- |
| 检查登记表和哈希 | `registry_check.py check [--base <目标分支>]` |
| 更新哈希 | `registry_check.py update <编号>` |
| 查看文件哈希 | `registry_check.py hash <路径>` |
| 追溯一个文件的历次改动 | `registry_check.py history <编号>` |
| 导出某个版本的受控基线 | `registry_check.py baseline --ref <标签>` |

`history` 和 `baseline` 加 `--markdown` 输出表格。

## 启用哈希检查

1. 把 `scripts/registry_check.py` 复制到项目的 `tools/`。升级时整体替换。
2. 在登记表顶层加入 `integrity: sha256`，运行 `update --all` 写入全部哈希。
3. 把 [artifact-integrity.yml](assets/ci/artifact-integrity.yml) 复制到 `.github/workflows/`。
4. 需要指定审核人时，参照 [CODEOWNERS.example](assets/ci/CODEOWNERS.example) 设置，可选。

## 注意事项

- 没有声明 `integrity` 时，`check` 直接跳过，不检查任何条目。
- `update` 只能改写每个字段一行的条目，单行的 `- {id: …}` 写法会报错。
- 文本文件的换行符统一为 LF 后再计算哈希，Git LFS 文件取指针中的 `oid`。
