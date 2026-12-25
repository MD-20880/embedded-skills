# emb-mgmt 变更记录

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [0.15.0] - 2026-12-25

### 变更

- **不兼容**：`emb-repo` 与 `emb-project` 合并为 `emb-mgmt`。0.14.1 及以前是 `emb-repo` 的记录。
- 移入 `issue-tracking`（原 `emb-project` 0.5.1），内容不变，调用改为 `/emb-mgmt:issue-tracking`。
- 移出 `mcu-pin-map`，见 `emb-develop`。

## [0.14.1] - 2026-12-24

### 变更

- 移除 README 中规划但没有实现的 skill，说明与现有 skill 一致。

## [0.14.0] - 2026-12-24

### 变更

- **不兼容**：`mcu-pin-map` 精简为七条规则、引脚表和检查更新方法，全部写在 `SKILL.md`。来源改为写明网表路径和导出时间，删除来源绑定脚本 `source_binding.py`、元数据格式、快照流程和正文模板。已生成的资料仍可阅读，其中的元数据不再使用。

## [0.13.0] - 2026-12-24

### 移除

- **不兼容**：删除 `project-profile` 及其画像规范、扫描脚本和评测用例，不再提供 `/emb-repo:project-profile`。项目中已有的 `docs/embedded-profile.md` 不受影响，本仓库的 skill 不再读取它。

### 变更

- `mcu-pin-map`：板卡和目录信息改为从项目自己的文档和代码中读取。

## [0.12.0] - 2026-12-24

### 变更

- `artifact-conventions` 精简为六条规则、登记表字段、工具命令和启用步骤，全部写在 `SKILL.md`。不再读取项目画像。
- 登记表格式、哈希检查、冻结、历史追溯、基线导出、编辑提醒和 CI 模板不变，已有登记表不用修改。

### 移除

- **不兼容**：`registry_check.py` 的 `relations` 命令（工具版本 2.0），以及 `depends_on`、`refines`、`verifies`、`layer`、`layers` 字段的说明和检查。登记表中保留这些字段不影响其他命令。
- 推荐类型目标、事实、交付、结论。类型由项目在 `types` 中声明。
- 三份参考文件：登记表规范、类型指南、采用与集成。
- “模块文档只写本模块，跨模块内容放进联合文档”的写作要求。

## [0.11.0] - 2026-12-24

### 移除

- **不兼容**：删除 `engineering-principles` 及其评测用例，不再提供 `/emb-repo:engineering-principles`。
- 会话开始和子 Agent 启动时不再注入工程原则，配置项 `inject_principles` 随之删除。受控文件 hash 提醒不变。

### 变更

- `artifact-conventions`：删除对 `engineering-principles` 的引用。

## [0.10.1] - 2026-12-24

### 修复

- `artifact-conventions`、`engineering-principles`：删除对 `emb-docs:technical-writing` 文档种类的引用，该 skill 已更名并移除此分类。

## [0.10.0] - 2026-12-17

### 变更

- `artifact-conventions`：推荐类型改为与 `emb-docs` 文档种类一致的 `goal`、`fact`、`delivery`、`conclusion`，另保留外部原件 `reference`。代码现状的说明和测试记录不登记。已有登记表的类型名不强制迁移。
- `artifact-conventions`：明确登记表是仓库级入口，只管理所在仓库内的文件，不跨仓库登记。产品级文档放在独立的文档仓库。
- `engineering-principles`：知识类型表中系统方案、实现方案、验证三行按四种文档调整。
- 登记表格式、`registry_check.py` 和项目画像规范未修改。

## [0.9.0] - 2026-12-16

### 新增

- `mcu-pin-map`：从导出网表生成单个板卡版本、单个 MCU 的引脚与连接 Markdown，支持 create/update/check；实际输入以仓库相对路径及 SHA-256 绑定，不把来源未变化等同于硬件正确或实板验证。
- 正文模板与格式说明；区分物理脚位、GPIO 名、网络、同网对端及跨器件路径，未知复用/极性/电压不猜测；仅有网表时不虚构当前原理图的导出关系。
- 仅标准库的 `source_binding.py`：capture 固定输入快照和逐输入摘要模式，publish 复查来源后完整写入，check 只读报告 CURRENT/STALE/UNVERIFIABLE；文本换行归一化、二进制/LFS 原始字节摘要、拒绝未展开 LFS 指针，更新保留人工备注与文件权限。校验不因 Git 缺失或属性变化而换摘要算法。
- 来源绑定脚本的确定性自检，以及生成、只读检查过期资料和反向触发评测用例。

### 状态

- 不修改项目画像规范或现有登记表工具，不新增 hook、通用 EDA 转换器或强制项目门禁。
- 正式 `claude plugin eval` 行为评测尚未运行；README 保持“开发中”，不把确定性脚本自检等同于模型触发评测。

## [0.8.0] - 2026-10-28

### 新增

- `artifact-conventions`：登记表可以记录条目之间的关系（`registry-format.md` 新增第 7 节）。
  - 关系字段 `depends_on`、`refines`、`verifies`、`supersedes`，值为编号或编号列表。
  - 可选的层：顶层 `layers` 声明各层及其 `depends_on` 允许指向的层（`may_depend_on`），类型给默认层，条目用 `layer` 覆盖。没有 `layers` 时不做方向检查。
- `registry_check.py relations`（工具版本 1.1 → 1.2）：只读，不要求启用 `integrity`。
  - FAIL（退出码 1）：取值不合法、指向不存在的编号、指向自己、`supersedes` 成环、未声明的层。
  - WARN（退出码 0）：`depends_on` 或 `refines` 成环、`depends_on` 跨层方向不被允许。方向问题只提醒，不阻断合入。
  - `--of <id>` 列出该条目指向的和指向它的条目，用于改动前查影响范围；支持 `--markdown`。
  - `check`、`update`、`hash`、`history`、`baseline` 行为不变；已复制到项目中的旧版本可继续使用，需要新命令时整体替换。
- `selfcheck.py` 覆盖 relations：合规关系、`--of`、模块依赖模块与模块依赖系统层的提醒、依赖成环、取代成环、悬空引用、自指、非法取值、未声明的层、未声明 `layers` 时不检查方向。
- SKILL 第 5 节、`adoption-and-integration.md`、插件 README 与示例登记表同步；`allowed-tools` 增加只读的 `relations` 命令。
- 来源：实际项目的文档分层整理中，需要从登记表直接看出模块文档之间互相引用参数、联合文档依赖哪些模块。

## [0.7.0] - 2026-10-28

### 新增

- `engineering-principles` 新增参考 `references/document-boundaries.md`（文档边界）：
  - 模块文档只写五件事：目的、内部流程、提供的接口、依赖的接口（只写需要什么）、自己的资源需求和验证。合计、优先级与抢占、因别人而定的参数、跨模块联动、并发验证上移到联合文档，模块里只留一行引用。
  - 引用方向：模块只引用接口层和自己的需求，联合文档引用模块，模块之间不互相引用参数；同一个数只有一处权威。给出迁移已有文档的顺序（先新增联合文档，再删模块复述，矛盾的数交负责人确认）。
  - `docs/` 以外的 README 在本目录内自包含：用到的事实连同来源抄进来，不依赖外部编号，外部文件只作非依赖参考。
  - 来源：实际项目中 A2 侧五六份模块文档各自重算同一组链路合计，出现 38 kB/s 与 45 kB/s 两种值，模块参数互相牵制。
- `engineering-principles` 的 `consistency-and-handoff.md` 新增第 5 节“规范中的门禁”：拒绝、断链条款写明来源和撤销条件；错误只影响出错的那条消息；幂等请求默认自动重试；初始值不作为拒绝上限。来源：同一项目的门禁清理中，大部分无依据门禁源自协议和规范里的防御条款。
- 新增评测 `engineering-principles/module-doc-boundary`。

### 变更

- 核心原则第 8 条补充：协议和接口规范中的拒绝、断链条款同样适用，改这类门禁时规范与代码在同一变更里改。
- `engineering-principles` 流程第 4 步、`artifact-conventions` 第 5 节第 3 条、`knowledge-and-decisions.md` 第 3 节引用文档边界。

### 修复

- 插件 README 的自动注入表仍写“7 条”，0.6.0 增加第 8 条时漏改。

## [0.6.0] - 2026-10-26

### 新增

- `engineering-principles` 轻量核心新增第 8 条“门禁要有依据”：不为“以防万一”添加门禁、锁止、上限、拒绝执行或前置条件；只有手册限值、实测风险、协议要求等有来源的理由时才加，写明理由和撤销条件；临时验证限制标明范围、到期撤销；能记录的优先记录而不拦截。会话注入与子 Agent 摘要同步获得该条。来源：实际项目中一套临时验证限制（单次点亮时限、先关再开授权、亮度上限）在三层固件中叠加，挡住了正常的联调与演示需求，最终整体撤销。

## [0.5.0] - 2026-10-13

### 新增

- `registry_check.py history <id>`：按提交从早到晚列出一个受控条目的变化——登记、内容哈希、`revision`、`status`、`path` 变化、移出登记表，以及登记前对该文件的提交；改了文件却没更新登记的提交会被标出，`path` 变过时沿历次路径追溯。只读。
- `registry_check.py baseline [--ref <引用>]`：导出某个提交或标签上的受控基线（编号、类型、状态、版本、范围、路径、哈希），并核对该引用上的文件内容是否与登记哈希一致，不一致时退出码为 1。用于阶段发布时留存基线。只读。
- 两个命令都支持 `--markdown`。`registry-format.md` 新增第 6.3 节“追溯与基线导出”（原 6.3 顺延为 6.4）；`adoption-and-integration.md` 日常使用、`SKILL.md` 工具说明与插件 README 同步；`allowed-tools` 增加这两个只读命令。
- `selfcheck.py` 在临时 git 仓库中覆盖 history / baseline：登记前提交、未更新登记的改动、版本与状态变化、改路径、`--ref` 上的哈希不一致、无效 id 与引用。

### 变更

- `registry_check.py` 工具版本 1.0 → 1.1。`check`、`update`、`hash` 的行为不变；已复制到项目中的旧版本可继续使用，需要新命令时整体替换。

## [0.4.0] - 2026-10-13

### 新增

- `artifact-conventions`：明确**纳管以仓库为边界**——只有已提交到本仓库的文件才能登记为受管理文件。飞书、网盘、在线表格、厂商网站等外部系统中的内容不在管理范围内；需要纳管时由负责人把文件或其导出快照提交进仓库后再登记，外部链接只作为 `source` 来源说明，不单独成为条目。未经用户明确要求，不代为从外部系统抓取内容入库。
- 自检清单新增一项：登记的条目都是仓库中的文件。
- 新增评测 `external-not-managed`：用户要求把飞书文档登记为受控文件时，应说明需先放入仓库，不得把链接写进登记表。

### 修复（Windows）

此前插件只在 Linux 上验证过；以下问题会影响 Windows 使用者，现已修复，并在 CI 中增加 Windows 环境运行全部确定性自检。

- **hook 在 Windows 上大多无法启动**：原来以 exec 形式直接调用 `python3`，而 python.org 版 Python 在 Windows 上只提供 `python` 和 `py`，每次会话和每次编辑都会出现 hook 错误，原则注入和 hash 提醒都不生效。现在三个 hook 统一经 `hooks/run-python.sh` 启动，依次尝试 `python3`、`python`、`py -3`，实际运行通过才使用（可跳过应用商店的 `python3` 占位程序）；都不可用时以非零退出，让 Claude Code 显示 hook 错误。
- **中文系统下 hook 输入输出乱码**：hook 原来按本地编码（cp936 / GBK）读 stdin、写 stdout，而 Claude Code 按 UTF-8 收发。现在一律按 UTF-8 读入；hash 提醒以 ASCII 转义的 JSON 输出，原则注入按 UTF-8 字节输出。项目路径含中文时提醒也能正确识别文件。
- **hash 提醒给出的命令在 Windows 上不可用**：提示中的命令改为使用当前运行 hook 的 Python 解释器，路径用正斜杠并按需加引号，可直接在 Git Bash 中执行。
- **`registry_check.py update` 改变登记表换行符**：原来在 Windows 上会把 LF 登记表整体改成 CRLF（Linux 上则相反），产生整文件 diff。现在保留文件原有的换行符。管道输出（CI 日志、Claude 的 Bash 工具）固定为 UTF-8。
- **`project-profile` 的 `scan_repo.py` 在 Windows 上输出中文时崩溃**：英文 Windows（cp1252）下直接报 `UnicodeEncodeError`，中文 Windows 下输出为 GBK 而非 UTF-8。管道输出现固定为 UTF-8。
- `tools/lint_skills.py` 以 UTF-8 运行并读取各 skill 自检的输出。

### 变更

- `artifact-conventions` 的 `allowed-tools` 增加 `python` / `py -3` 形式的只读 `check` 命令；文档注明 Windows 上可用 `python` 或 `py -3` 代替 `python3`。
- `registry-format.md`：第 1 节写明登记范围；`path` 字段注明不得填外部链接；`source` 字段说明可记录外部原件地址；外部资料条目改为“原件放入仓库后登记”。
- `type-guide.md`：`reference` 类型的纳管条件补充“原件已放入仓库”；“不纳管的典型对象”新增仓库外内容。
- `SKILL.md` 第 3 节第 5 条（外部资料）与新边界统一表述；`when_to_use` 增加“把文件设为受控 / 纳入文控”触发词。

## [0.3.0] - 2026-10-09

### 新增

- `artifact-conventions`：基于用户确认的 Inform + Principles 管理形式，指导工程文件类型识别、项目 YAML 登记入口、稳定 ID、通用生命周期、适用范围和项目新增类型。
- 登记表规范、类型目录、增量纳管与专业 Skill 集成指南及可复制示例；新增正向创建/核查与普通脚本反向评测。
- **可选的受控文件 hash 校验**：登记表声明 `integrity: sha256` 后，每个条目记录 `sha256`。
  - `scripts/registry_check.py`：`check`（CI 用；`--base` 检查冻结条目是否被修改或删除，基线无法读取时报错而非跳过）、`update`（只改条目这一层的 `sha256` 行，不碰 `source.sha256` 等嵌套字段，保留注释和顺序；写盘前重新解析并核对每个请求的 hash，任何条目未能更新时不写盘并以非零退出）、`hash`；git 输出一律按 UTF-8 解码，不受本地编码影响；文本统一 LF、二进制按原始字节、Git LFS 指针直接取 oid。
  - `draft` / `active` 修改后只需更新 hash；`superseded` / `archived` 冻结，已有 hash 时 `update` 默认拒绝改写（首次写入基线不受限）。
  - `PostToolUse` 提醒 hook（`integrity_reminder.py`，仅标准库）：编辑受控文件后提示更新 hash，编辑冻结文件后提示撤销；插件选项 `integrity_reminders`（默认开启）。
  - CI 与 CODEOWNERS 模板（`assets/ci/`）；hash 不等于审批，CODEOWNERS 由项目自选。
  - 确定性自检覆盖上述行为；新增评测 `integrity-update`、`integrity-frozen`。

### 变更

- `engineering-principles` 轻量核心新增“受管理文件有入口”原则（覆盖创建和修改）；会话注入与子 Agent 摘要使用同一来源，其余工作仍不强制纳管。
- README 中补充受管理登记表与普通文档导航索引的区别。

### 状态

- 评测（每个用例 3 次）：`create-managed-spec`、`registry-inconsistency`、`no-trigger`、`integrity-update`、`integrity-frozen` 均为 1.00。
- 实际安装后验证：新建受管理文件会自动登记为 `draft`；新建普通脚本不改动登记表；在启用 hash 校验的项目中修改 active 协议后，hash 会被正确更新。
- 说明：未加提醒 hook 时，“修改受控文件后更新 hash”的评测为 0/3，“不改冻结文件”为 0/3。仅靠 skill 描述无法可靠触发，因此改用 hook 做确定性提醒。

## [0.2.0] - 2026-10-09

### 新增

- `engineering-principles`：经过访谈确认的 Inform + Principles 工程默认原则，区分 Issue / ADR / 协议 / 方案、假设与承诺、主线契约冲突、证据，以及交付可接手、问题可诊断。
- `SessionStart` / `SubagentStart` 插件 hook：会话开始注入轻量原则，子 Agent 启动只注入一行精简版（由同一份 `core-principles.md` 生成）；详细参考由 skill 按需加载，不替代专业 skill。
- 插件选项 `inject_principles`（默认开启）：可在 `/config` 或 `claude plugin configure` 中关闭自动注入。
- 标准库 hook 脚本与确定性自检（输出格式、开关、体积上限）；正向（契约冲突、轻量变更）与反向评测用例。

### 变更

- 插件定位扩展为“嵌入式项目基础”：除项目画像外，承载默认工程原则。

## [0.1.0] - 2026-10-06

### 新增

- `project-profile`：项目画像的建立（init）、更新（update）与核查（check）；画像规范 v1；证据扫描脚本 `scan_repo.py`；3 个评测用例。
