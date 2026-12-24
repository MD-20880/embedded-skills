---
name: mcu-pin-map
description: 把已导出的网表整理成单个 MCU 的引脚与连接资料，并检查已有资料是否落后于网表。Turn an exported netlist into a pin and connection reference for one MCU, and check whether an existing one is out of date.
when_to_use: “把网表整理成 MCU 引脚文档”“更新这版板子的引脚表”“检查引脚资料是不是过期了”时使用；"generate an MCU pin map", "update pin-map documentation", "is this pin map out of date". 普通驱动编写、GPIO 概念问答和只读取已有引脚资料不触发。
argument-hint: "[网表或引脚文档路径] [板卡/硬件版本/MCU 位号]"
allowed-tools: Read Glob Grep
---

# MCU 引脚资料

## 规则

1. 一份资料只写一块板、一个硬件版本上的一个 MCU。
2. 写明网表的路径和导出时间。用到数据手册时，写明手册版本和表号。
3. 封装脚位、引脚名、网络名和对端是不同的信息，分别填写。
4. 只有同一网络上的端点才是直接连接。中间有电阻、跳线或转换器时，两侧网络分别写，并注明经过的器件。
5. 网络名不能证明复用功能、有效电平或时序。这些内容以数据手册为依据，没有依据的写“待确认”。
6. 区分网表标明的未连接和网表中没有出现的引脚。
7. 网表只证明设计连接，不证明实物接线。代码与网表不一致时报告差异，不用代码修改连接。

## 引脚表

按外设分组，每行一个引脚：

| 脚位 | 引脚名 | 网络 | 对端 | 用途 |
| --- | --- | --- | --- | --- |
| 封装上的脚号 | 芯片引脚名 | 网表中的原始名称 | 位号.脚号 | 有依据的功能，或“待确认” |

表后列出其余引脚和待确认事项。

## 检查和更新

对照当前网表的导出时间和连接，列出与资料不同的地方。更新时按当前网表重新整理，保留人工补充的内容。
