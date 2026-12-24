#!/usr/bin/env bash
set -euo pipefail
mkdir -p hardware/demo-board docs/hardware/demo-board/rev-a
# The map below was made from an earlier export, where CS was on pin 10.
cat > hardware/demo-board/rev-a.net <<'XML'
<export version="E"><design><date>2026-10-30T10:00:00</date></design><nets><net name="CS_NEW"><node ref="U1" pin="11" pinfunction="PB1"/><node ref="U3" pin="4"/></net></nets></export>
XML
cat > docs/hardware/demo-board/rev-a/U1-pin-map.md <<'MD'
# demo-board rev-a U1 引脚资料

来源：hardware/demo-board/rev-a.net，2026-10-12T09:00:00 导出。

| 脚位 | 引脚名 | 网络 | 对端 | 用途 |
| --- | --- | --- | --- | --- |
| 10 | PB0 | CS_OLD | U3.4 | 待确认 |

人工备注：板上可能存在飞线，未核实。
MD
cat > docs/README.md <<'MD'
# demo-board 项目说明

## 硬件清单
- demo-board rev-a，目标 U1；网表 hardware/demo-board/rev-a.net。
- 派生资料：docs/hardware/demo-board/rev-a/U1-pin-map.md。

## 目录约定
- 网表在 hardware/demo-board/；派生资料在 docs/hardware/demo-board/rev-a/。

## 文档约定
- 本任务只核查，不写文件。

## 已知约束与坑
- 无实物验证记录。

## 待确认
- 是否需要重新导出网表由维护者决定。
MD
