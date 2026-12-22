---
name: pr-review
description: 为审查人整理一个 PR 的审查视角：先用脚本收集确定性事实，再按十个固定角度列出相关代码位置、事实和可以问作者的问题，不给判断。Lay out review perspectives for a pull request (facts, code locations, questions per angle) for a human reviewer, without verdicts.
when_to_use: 审查人要审一个 PR、想先知道该从哪些角度看时使用。触发语如“帮我看看这个 PR 该怎么审”“整理一下 #123 的审查视角”“这个 PR 我审的时候该看哪些地方”“审查前给我列个视角”；"help me review PR 123", "what should I look at in this PR", "review perspectives for this pull request".
argument-hint: "[PR 链接或 OWNER/REPO#N，或本地 base 分支]"
allowed-tools: Read Glob Grep Bash(python3 *) Bash(git diff *) Bash(git log *) Bash(git show *) Bash(gh api *)
---

# PR 审查视角（pr-review）

审查人（通常是项目负责人）审 PR 前，用本 skill 把这个 PR 按固定角度摊开：每个角度下列出本 PR 中相关的文件和行号、相关事实、可以问作者的问题。**本 skill 只提供视角，不提供判断**：不给可合并与否的结论，不给问题分级，不写“应改为”，不替作者给方案。判断全部由审查人做。

不做的事：修改代码、在 GitHub 上发评论或 review、批准或合并 PR。嵌入式专项深挖（中断并发、栈与内存）不在本 skill 内。

- 角度与问题：[references/angles.md](references/angles.md)
- 输出格式：[references/output-format.md](references/output-format.md)

## 输入与产出

| 项 | 说明 |
| --- | --- |
| 输入 | PR 链接或 `OWNER/REPO#N`；或本地仓库的 base 与 head 分支 |
| 产出 | 回复中的一份审查视角（Markdown，按手机阅读排版）；用户要求保存时，写到用户指定的路径 |

## 流程

### 1. 读取项目画像

读取项目根目录 `docs/embedded-profile.md`。
- 存在：以其中事实为准；只读取本任务需要的章节（第 3 节软件栈、第 5 节目录约定、第 6 节编码约定、第 7 节测试与验证、第 8 节文档约定、第 9 节已知约束与坑）。若发现画像与代码不一致，以代码为准，并在结尾提示用户运行 `/emb-repo:project-profile update`。
- 不存在：按需最小化探索仓库获取本任务所需事实，并在结尾建议用户运行 `/emb-repo:project-profile` 建立画像。不要因为缺少画像而中止任务。

再读画像第 5、6、8 节指向的项目规则原文（例如编码规范中关于目录分工、门禁、提交说明的章节，AI 开发须知类文件）。视角中引用项目规则时，写出规则所在的文件和章节。

### 2. 收集事实

运行事实脚本，把输出作为后续各角度的依据：

```bash
# GitHub PR
python3 ${CLAUDE_SKILL_DIR}/scripts/pr_facts.py --pr OWNER/REPO#N [--registry <登记表路径>]
# 本地分支
python3 ${CLAUDE_SKILL_DIR}/scripts/pr_facts.py --repo <仓库路径> --base <base> --head <head> [--registry <登记表路径>]
```

- `--registry` 取画像第 8 节中的受控文件登记表路径；画像没有写时省略。
- 第三方和厂商目录默认不做行扫描（`--exclude`），项目目录名不同时按画像第 5 节调整。
- 脚本只列事实和线索。“门禁线索”“数值线索”是关键字匹配，逐条核对后才能写进视角；与角度无关的线索不写。

完成判据：拿到事实清单，并读完 PR 描述全文。

### 3. 定范围

1. 用一句话写出这个 PR 要解决的问题，取自描述和关联 issue。
2. 记下作者（人、Claude、Codex 等）、目标分支、是否叠在其他 PR 上。作者是 AI 时，按项目规则核对其描述中“已验证”的说法。
3. 文件很多时（例如数百个文件的整理类 PR），按提交逐个看：搬移类提交只核对“新写的行”，其余提交细看。

### 4. 逐个角度整理视角

按 [references/angles.md](references/angles.md) 的十个角度依次处理，**位置角度排第一**。每个角度：

1. 在 diff 中找到与该角度相关的文件和行号。只读需要的文件片段，不通读整个 PR。
2. 写出相关事实：这段代码做什么、在哪一层、依赖谁、描述怎么说、测试怎么测。事实要能在 diff、仓库文件或 PR 描述中找到出处。
3. 写出可以问作者的问题，从 angles.md 的问题中选与本 PR 相关的，必要时具体化到本 PR 的文件和符号。
4. 与本 PR 无关的角度只写一行“未涉及”。

把描述与 diff 不一致之处、描述中写明的未验证项，单独列在对应角度下。

### 5. 自检

- [ ] 位置角度排在第一，列出了每个新增、移动文件所在的层和依赖
- [ ] 每条事实都有出处（文件:行号、提交、描述原文或命令）
- [ ] 全文没有“可合并”“阻塞”“必须修改”“建议删除”“应改为”这类判断或方案
- [ ] 数值、寄存器、协议码的来源问题已列出，没有替作者猜来源
- [ ] 没有在 GitHub 上发评论，没有改代码
- [ ] 注明了整理所用的模型

### 6. 汇报

按 [references/output-format.md](references/output-format.md) 输出。结尾一行写整理所用的模型；画像缺失或过期时加一行提示。

## 约束

- 只提供视角，不提供判断。用户追问“能不能合并”时，回答事实和未回答的问题，判断交还用户。
- 只读：不改代码，不推送，不在 PR 上评论、提交 review 或请求修改。用户明确要求把视角发到 PR 时，先向用户确认要发的内容和位置。
- 寄存器、时序、容量、主频、协议码等数值，只记录 PR 给出的来源；没有来源时列为问题，禁止猜测。
- 同一账号下的评审可能来自 AI 工具，引用已有评论时注明作者和来源，不当作审查人本人的意见。
