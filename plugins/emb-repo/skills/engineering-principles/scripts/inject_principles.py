#!/usr/bin/env python3
"""Inject the shared engineering principles at Claude Code hook events.

Both SessionStart and SubagentStart get the body of SKILL.md (without frontmatter).
- Disabled when the plugin option `inject_principles` is off
  (exported by Claude Code as CLAUDE_PLUGIN_OPTION_INJECT_PRINCIPLES).

Only local plugin files are read. No repository writes, network calls or decisions.
"""
import json
import os
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "SKILL.md"
OPTION = "CLAUDE_PLUGIN_OPTION_INJECT_PRINCIPLES"
OFF_VALUES = {"false", "0", "no", "off"}


def enabled():
    return os.environ.get(OPTION, "true").strip().lower() not in OFF_VALUES


def principles():
    """Body of SKILL.md, without the YAML frontmatter."""
    text = SKILL.read_text(encoding="utf-8")
    return re.sub(r"\A---\r?\n.*?\r?\n---\r?\n", "", text, count=1, flags=re.DOTALL).strip()


def main():
    try:  # Claude Code sends UTF-8; do not decode with the locale (cp936 / GBK on Chinese Windows)
        event = json.loads(sys.stdin.buffer.read().decode("utf-8")).get("hook_event_name")
    except (ValueError, AttributeError):
        return 0
    if event not in ("SessionStart", "SubagentStart") or not enabled():
        return 0
    try:
        core = principles()
    except OSError:
        return 0
    if not core:
        return 0

    # Write bytes: print() would use the locale encoding on Windows, while Claude Code reads UTF-8.
    if event == "SessionStart":
        sys.stdout.buffer.write(core.encode("utf-8") + b"\n")
    else:
        sys.stdout.buffer.write(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "SubagentStart",
                "additionalContext": core,
            }
        }).encode("ascii") + b"\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
