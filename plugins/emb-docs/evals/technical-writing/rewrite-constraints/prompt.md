---
max_turns: 20
allowed_tools: [Read, Glob, Grep, Skill]
tags: [technical-writing, positive]
---

把这段改写成可入库的接口规范，只返回修订后的正文。

## 到底要等多久？

你可能想问，发出去就开始数吗？仅在 A 模式下，终端从最后一个字节发送完成时开始计时。等待超过 250 ms 仍未收到 ACK 才算超时。超时后建议重发一次，重发必须沿用原 request_id。B 模式不启用这个计时器。
