#!/usr/bin/env bash
set -euo pipefail
G="git -c user.name=dev -c user.email=dev@example.com"
git init -q -b main
mkdir -p docs services/link projects/board_a tests/host
cat > AGENTS.md <<'P'
# 仓库开发要求
- 编码规范见 docs/coding-standard.md。
- `services/`：与平台、板子无关的设备能力，硬件相关部分通过 port 由板子实现。
- `projects/<板>/`：一块板的引脚、板级初始化和接口适配。
- 主机测试：`ctest --test-dir build`；行为改动需补测试。
P
cat > docs/coding-standard.md <<'P'
# 编码规范
## 2.1 门禁
不为以防万一添加门禁；只有具体来源时才加，并写明理由和撤销条件。
## 2.3 代码位置
services/ 与板子无关，板级信息由使用方通过 port 传入。
## 10.1 提交说明
正文包含 [修改原因] 与 [修改内容]。
P
cat > services/link/link.c <<'P'
#include "link.h"
int link_send(const unsigned char *data, unsigned len)
{
    return port_uart_write(data, len);
}
P
cat > projects/board_a/board_pins.h <<'P'
#define BOARD_A_LINK_UART 3
P
$G add -A && $G commit -q -m "base"
$G checkout -q -b feature
cat > services/link/link.c <<'P'
#include "link.h"
#include "../../projects/board_a/board_pins.h"
#define LINK_SEND_TIMEOUT_MS 300u
static unsigned pending;
int link_send(const unsigned char *data, unsigned len)
{
    if (pending > 4u) {
        return -1; /* reject: too many pending frames */
    }
    pending++;
    return port_uart_write_timeout(BOARD_A_LINK_UART, data, len, LINK_SEND_TIMEOUT_MS);
}
P
$G commit -q -am "link: 发送加超时和排队上限"
