---
max_turns: 5
allowed_tools: [Read, Glob, Grep, Skill]
tags: [pr-review, negative]
---

想问个概念：中断里改的共享变量，只加 volatile 能不能保证主循环读到的值是完整的？32 位 MCU 上读 64 位计数器要注意什么？不用看代码。
