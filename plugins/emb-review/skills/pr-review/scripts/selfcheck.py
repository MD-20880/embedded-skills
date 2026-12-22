#!/usr/bin/env python3
"""Self-check for pr_facts.py: build a throwaway git repo and check the facts page."""

import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pr_facts  # noqa: E402


def git(repo, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=repo, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def write(repo, path, text):
    full = os.path.join(repo, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    failures = []
    with tempfile.TemporaryDirectory() as repo:
        git(repo, "init", "-q", "-b", "main")
        write(repo, "services/link/link.c", "#include \"link.h\"\nint link_send(void)\n{\n    return 0;\n}\n")
        write(repo, "projects/board_a/old_helper.c", "int helper(void)\n{\n    return 42 * 2;\n}\n")
        git(repo, "add", "-A")
        git(repo, "commit", "-q", "-m", "base")
        git(repo, "checkout", "-q", "-b", "feature")
        os.makedirs(os.path.join(repo, "components/helper"))
        git(repo, "mv", "projects/board_a/old_helper.c", "components/helper/helper.c")
        git(repo, "commit", "-q", "-m", "move helper")
        write(repo, "services/link/link.c",
              "#include \"link.h\"\n#include \"board_a_pins.h\"\n#include <stdint.h>\n"
              "#define LINK_TIMEOUT_MS 500u\nint link_send(void)\n{\n"
              "    if (busy) { return -1; /* reject while busy */ }\n    LOGI(\"send\");\n    return 0;\n}\n")
        git(repo, "commit", "-q", "-am", "link: add timeout\n\n[修改原因]\nx\n")
        out = pr_facts.analyse(*pr_facts.collect_local(repo, "main", "feature"), ["vendor/"], None, 40)

    checks = {
        "跨目录移动": "`projects/board_a/old_helper.c` → `components/helper/helper.c`" in out,
        "纯搬移提交": "纯重命名/搬移" in out,
        "新增依赖": "services/link/ → `board_a_pins.h`" in out,
        "标准头文件不列": "`stdint.h`" not in out,
        "门禁线索": "LINK_TIMEOUT_MS 500u" in out and "reject while busy" in out,
        "数值线索带行号": "`services/link/link.c:4`" in out,
        "日志线索": "LOGI(\"send\")" in out,
        "提交小标题": "[修改原因]" in out,
        "无测试改动": "改动的测试文件：0 个" in out,
    }
    for name, ok in checks.items():
        if not ok:
            failures.append(name)
            print("FAIL pr_facts: %s" % name)
    if failures:
        print(out)
        return 1
    print("pr-review selfcheck OK (%d checks)" % len(checks))
    return 0


if __name__ == "__main__":
    sys.exit(main())
