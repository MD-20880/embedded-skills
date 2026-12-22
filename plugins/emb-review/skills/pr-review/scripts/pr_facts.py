#!/usr/bin/env python3
"""Collect deterministic facts about a pull request or a local branch diff.

The output is one Markdown page that the pr-review skill turns into review
perspectives. The script never judges: it groups, counts and lists lines that
match simple patterns, and says how many items it left out.

Usage:
    python3 pr_facts.py --pr OWNER/REPO#N            # GitHub PR via `gh api`
    python3 pr_facts.py --pr https://github.com/OWNER/REPO/pull/N
    python3 pr_facts.py --repo PATH --base REF [--head REF]   # local git diff base...head

Options:
    --exclude PREFIX[,PREFIX...]   path prefixes left out of line scans (default vendor/,third_party/)
    --registry PATH                controlled-file registry; reports whether the PR changes it
    --max-items N                  cap for each listed section (default 40)

Read-only: runs `gh api` GET requests or `git` read commands only. Standard library only.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter, OrderedDict

CODE_EXT = (".c", ".h", ".cc", ".cpp", ".hpp", ".s", ".S", ".py", ".rs", ".go", ".ts", ".js", ".swift", ".kt")
BUILD_NAMES = ("CMakeLists.txt",)
BUILD_EXT = (".cmake", ".mk", ".ld", ".lds", ".yaml", ".yml", ".json", ".toml")
DOC_EXT = (".md", ".rst", ".txt", ".adoc")
TEST_HINTS = ("tests/", "test/", "/tests/", "/test/")
TEST_NAME = re.compile(r"(^|/)(test_[^/]*|[^/]*_test\.[^/]+|[^/]*_tests?\.[^/]+)$")

INCLUDE_RE = re.compile(r'^\s*#\s*include\s*[<"]([^>"]+)[>"]')
PY_IMPORT_RE = re.compile(r"^\s*(?:from\s+(\S+)\s+import|import\s+(\S+))")
CMAKE_DEP_RE = re.compile(r"\b(target_link_libraries|add_subdirectory|include|target_include_directories|add_dependencies)\s*\(", re.I)
GATE_RE = re.compile(
    r"timeout|time_out|retr(y|ies)|reject|refus|deny|denied|forbid|not[_ ]allowed|"
    r"\blimit|guard|abort|whitelist|allowlist|"
    r"超时|拒绝|上限|禁止|门禁|锁止|不允许",
    re.I,
)
NUMBER_RE = re.compile(
    r"0x[0-9a-fA-F]{2,}|\b\d+(\.\d+)?\s*(ms|us|µs|ns|s|Hz|kHz|MHz|KB|KiB|MB|B|baud|bps|dBm|mA|mV|V)\b|"
    r"\b\d{3,}[uUlL]*\b"
)
LOG_RE = re.compile(r"\b(LOG[A-Z_]*|log_[a-z]+|printf|printk|ESP_LOG[A-Z]|SEGGER_RTT_printf|dlog[a-z_]*)\s*\(")
STD_HEADERS = {
    "assert.h", "ctype.h", "errno.h", "float.h", "inttypes.h", "limits.h", "math.h", "setjmp.h",
    "signal.h", "stdalign.h", "stdarg.h", "stdatomic.h", "stdbool.h", "stddef.h", "stdint.h",
    "stdio.h", "stdlib.h", "string.h", "time.h", "wchar.h",
}
COMMENT_ONLY_RE = re.compile(r"^\s*(//|/\*|\*|#(?!\s*(include|define|if|else|endif|pragma)))")
MARKER_RE = re.compile(r"^\s*(\[[^\]\n]{1,20}\]|#{1,4}\s+\S.*)$")


def run(cmd, cwd=None):
    proc = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode != 0:
        sys.exit("命令失败：%s\n%s" % (" ".join(cmd), proc.stderr.decode("utf-8", "replace")))
    return proc.stdout.decode("utf-8", "replace")


def gh_json(path):
    return json.loads(run(["gh", "api", path]))


def parse_pr_ref(ref):
    m = re.match(r"https?://github\.com/([^/]+)/([^/]+)/pull/(\d+)", ref)
    if not m:
        m = re.match(r"([^/\s]+)/([^#\s]+)#(\d+)$", ref)
    if not m:
        sys.exit("无法解析 --pr：%s（用 OWNER/REPO#N 或 PR 链接）" % ref)
    return m.group(1), m.group(2), int(m.group(3))


def hunk_added_lines(patch):
    """Yield (line_no, text) for each added line of a unified-diff patch body."""
    new_no = 0
    for line in patch.splitlines():
        if line.startswith("@@"):
            m = re.search(r"\+(\d+)", line)
            new_no = int(m.group(1)) if m else 0
            continue
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("+"):
            yield new_no, line[1:]
            new_no += 1
        elif line.startswith("-"):
            continue
        else:
            new_no += 1


def hunk_removed_lines(patch):
    for line in patch.splitlines():
        if line.startswith("-") and not line.startswith("---"):
            yield line[1:]


# ---------------------------------------------------------------- collectors

def collect_github(ref):
    owner, repo, num = parse_pr_ref(ref)
    base = "repos/%s/%s/pulls/%d" % (owner, repo, num)
    pr = gh_json(base)
    files = []
    for page in range(1, 31):
        batch = gh_json("%s/files?per_page=100&page=%d" % (base, page))
        for f in batch:
            files.append({
                "path": f["filename"],
                "old_path": f.get("previous_filename"),
                "status": f["status"],
                "additions": f.get("additions", 0),
                "deletions": f.get("deletions", 0),
                "patch": f.get("patch"),
            })
        if len(batch) < 100:
            break
    commits = []
    for page in range(1, 4):
        batch = gh_json("%s/commits?per_page=100&page=%d" % (base, page))
        for c in batch:
            msg = c["commit"]["message"]
            subject, _, body = msg.partition("\n")
            commits.append({"sha": c["sha"][:8], "full": c["sha"], "subject": subject,
                            "body": body.strip(), "kind": None})
        if len(batch) < 100:
            break
    if len(commits) <= 30:
        for c in commits:
            detail = gh_json("repos/%s/%s/commits/%s" % (owner, repo, c["full"]))
            cf = detail.get("files") or []
            c["nfiles"] = len(cf)
            c["dirs"] = [d for d, _ in Counter(dir_key(x["filename"]) for x in cf).most_common(3)]
            if cf and all(x["status"] == "renamed" and not x.get("changes") for x in cf):
                c["kind"] = "纯重命名/搬移"
            if len(cf) >= 300:
                c["nfiles"] = None
                c["dirs"].append("（GitHub 单个提交只列 300 个文件，计数不全）")
    meta = OrderedDict([
        ("来源", "%s/%s#%d" % (owner, repo, num)),
        ("标题", pr["title"]),
        ("作者", pr["user"]["login"]),
        ("分支", "%s → %s" % (pr["head"]["ref"], pr["base"]["ref"])),
        ("状态", "draft" if pr.get("draft") else pr["state"]),
        ("规模", "%d 个文件，+%d / -%d，%d 个提交" % (pr["changed_files"], pr["additions"], pr["deletions"], pr["commits"])),
    ])
    if pr["changed_files"] > len(files):
        meta["注意"] = "GitHub 只返回了 %d 个文件（上限 3000），其余未统计" % len(files)
    return meta, pr.get("body") or "", files, commits


def collect_local(repo, base, head):
    rng = "%s...%s" % (base, head)
    files = []
    status_map = {"A": "added", "D": "removed", "M": "modified", "R": "renamed", "C": "copied", "T": "modified"}
    for line in run(["git", "diff", "-M", "--name-status", rng], cwd=repo).splitlines():
        parts = line.split("\t")
        code = parts[0][0]
        files.append({"path": parts[-1], "old_path": parts[1] if code in "RC" else None,
                      "status": status_map.get(code, code), "additions": 0, "deletions": 0, "patch": None})
    patch_text = run(["git", "diff", "-M", "--no-color", "--unified=0", rng], cwd=repo)
    patches, cur, buf = {}, None, []
    for line in patch_text.splitlines():
        if line.startswith("diff --git "):
            if cur is not None:
                patches[cur] = "\n".join(buf)
            m = re.match(r"diff --git a/(.*) b/(.*)$", line)
            cur, buf = (m.group(2) if m else None), []
            continue
        buf.append(line)
    if cur is not None:
        patches[cur] = "\n".join(buf)
    for f in files:
        f["patch"] = patches.get(f["path"])
        lines = (f["patch"] or "").splitlines()
        f["additions"] = sum(1 for l in lines if l.startswith("+") and not l.startswith("+++"))
        f["deletions"] = sum(1 for l in lines if l.startswith("-") and not l.startswith("---"))
    commits = []
    log = run(["git", "log", "--reverse", "--format=%x1e%h%x1f%s%x1f%b%x1f", "-M", "--numstat",
               "%s..%s" % (base, head)], cwd=repo)
    for rec in log.split("\x1e")[1:]:
        sha, subject, body, stat = (rec.split("\x1f") + ["", "", "", ""])[:4]
        rows = [r.split("\t") for r in stat.strip().splitlines() if "\t" in r]
        kind = None
        if rows and all(r[0] == "0" and r[1] == "0" and "=>" in r[2] for r in rows):
            kind = "纯重命名/搬移"
        dirs = Counter(dir_key(r[2].split(" => ")[-1].replace("}", "")) for r in rows)
        commits.append({"sha": sha, "subject": subject, "body": body.strip(), "kind": kind,
                        "nfiles": len(rows), "dirs": [d for d, _ in dirs.most_common(3)]})
    adds = sum(f["additions"] for f in files)
    dels = sum(f["deletions"] for f in files)
    meta = OrderedDict([
        ("来源", "%s %s" % (os.path.abspath(repo), rng)),
        ("规模", "%d 个文件，+%d / -%d，%d 个提交" % (len(files), adds, dels, len(commits))),
    ])
    return meta, "", files, commits


# ---------------------------------------------------------------- analysis

def is_test(path):
    return path.startswith(TEST_HINTS[:2]) or any(h in path for h in TEST_HINTS[2:]) or bool(TEST_NAME.search(path))


def is_code(path):
    return path.endswith(CODE_EXT)


def is_build(path):
    return os.path.basename(path) in BUILD_NAMES or path.endswith(BUILD_EXT)


def is_doc(path):
    return path.endswith(DOC_EXT)


def dir_key(path):
    parts = path.split("/")
    if len(parts) <= 1:
        return "(根目录)"
    if len(parts) == 2:
        return parts[0] + "/"
    return parts[0] + "/" + parts[1] + "/"


def capped(items, cap):
    return items[:cap], max(0, len(items) - cap)


def emit_list(out, title, items, cap, empty="无"):
    out.append("## " + title)
    out.append("")
    shown, rest = capped(items, cap)
    if not shown:
        out.append(empty)
    for it in shown:
        out.append("- " + it)
    if rest:
        out.append("- ……另有 %d 条未列出" % rest)
    out.append("")


def analyse(meta, body, files, commits, excludes, registry, cap):
    out = ["# PR 事实清单", ""]
    for k, v in meta.items():
        out.append("- %s：%s" % (k, v))
    out.append("")

    # PR body structure
    if body:
        heads = [l.strip() for l in body.splitlines() if re.match(r"^\s*#{1,4}\s+\S", l)]
        out.append("## 描述结构")
        out.append("")
        out.append("- 小标题：" + ("、".join(h.lstrip("# ").strip() for h in heads) if heads else "无"))
        kw = [w for w in ("未验证", "未上板", "尚未", "not verified", "untested", "TODO") if w.lower() in body.lower()]
        out.append("- 提到未验证的字样：" + ("、".join(kw) if kw else "无"))
        out.append("")

    # commits
    rows = []
    for c in commits:
        markers = [m.group(1).strip() for m in (MARKER_RE.match(l) for l in c["body"].splitlines()) if m]
        mk = " ".join(markers[:6]) if markers else ("无正文" if not c["body"] else "正文无小标题")
        extra = ("；" + c["kind"]) if c.get("kind") else ""
        n = ("；%d 个文件" % c["nfiles"]) if c.get("nfiles") is not None else ""
        if c.get("dirs"):
            n += "；主要目录 " + "、".join(c["dirs"])
        rows.append("`%s` %s（%s%s%s）" % (c["sha"], c["subject"], mk, n, extra))
    emit_list(out, "提交（%d 个）" % len(commits), rows, cap)

    # directory distribution
    agg = OrderedDict()
    for f in sorted(files, key=lambda x: x["path"]):
        key = dir_key(f["path"])
        a = agg.setdefault(key, Counter())
        a[f["status"]] += 1
        a["+"] += f["additions"]
        a["-"] += f["deletions"]
        a["n"] += 1
        if f.get("old_path") and dir_key(f["old_path"]) != key:
            a["跨目录移入"] += 1
    out.append("## 目录分布")
    out.append("")
    out.append("| 目录 | 文件 | 新增 | 删除 | 修改 | 重命名 | 跨目录移入 | +行 | -行 |")
    out.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for key, a in agg.items():
        out.append("| %s | %d | %d | %d | %d | %d | %d | %d | %d |" % (
            key, a["n"], a["added"], a["removed"], a["modified"], a["renamed"],
            a["跨目录移入"], a["+"], a["-"]))
    out.append("")

    moves = ["`%s` → `%s`" % (f["old_path"], f["path"]) for f in files
             if f.get("old_path") and dir_key(f["old_path"]) != dir_key(f["path"])]
    emit_list(out, "跨目录移动的文件", moves, cap)

    def scanned(f):
        return f.get("patch") and not any(f["path"].startswith(p) for p in excludes)

    # new dependencies
    deps = Counter()
    removed_deps = Counter()
    for f in files:
        if not scanned(f):
            continue
        src = dir_key(f["path"])
        if is_code(f["path"]):
            for _, text in hunk_added_lines(f["patch"]):
                m = INCLUDE_RE.match(text)
                if m and m.group(1) in STD_HEADERS:
                    continue
                if m:
                    deps["%s → `%s`" % (src, m.group(1))] += 1
                elif f["path"].endswith(".py"):
                    m = PY_IMPORT_RE.match(text)
                    if m:
                        deps["%s → `%s`（import）" % (src, m.group(1) or m.group(2))] += 1
            for text in hunk_removed_lines(f["patch"]):
                m = INCLUDE_RE.match(text)
                if m and m.group(1) not in STD_HEADERS:
                    removed_deps["%s → `%s`" % (src, m.group(1))] += 1
        elif is_build(f["path"]):
            for _, text in hunk_added_lines(f["patch"]):
                if CMAKE_DEP_RE.search(text):
                    deps["%s → `%s`（构建）" % (src, text.strip()[:100])] += 1
    emit_list(out, "新增的依赖（按所在目录汇总）", ["%s ×%d" % (k, v) for k, v in deps.most_common()], cap)
    emit_list(out, "删除的 include", ["%s ×%d" % (k, v) for k, v in removed_deps.most_common()], cap)

    # moved lines: an added line whose text is deleted elsewhere in the same change
    removed_pool = Counter()
    for f in files:
        if scanned(f):
            for text in hunk_removed_lines(f["patch"]):
                if text.strip():
                    removed_pool[text.strip()] += 1
    fresh_by_file = Counter()
    moved_total = fresh_total = 0
    fresh_lines = {}
    for f in files:
        if not scanned(f):
            continue
        keep = []
        for no, text in hunk_added_lines(f["patch"]):
            t = text.strip()
            if not t:
                continue
            if removed_pool[t] > 0:
                removed_pool[t] -= 1
                moved_total += 1
                continue
            fresh_total += 1
            keep.append((no, text))
            if is_code(f["path"]) and not is_test(f["path"]):
                fresh_by_file[f["path"]] += 1
        fresh_lines[f["path"]] = keep
    out.append("## 新写的行与搬移的行")
    out.append("")
    out.append("- 新增的非空行 %d 行：%d 行的文本在本次改动别处被删除（按搬移计），%d 行是新写的"
               % (moved_total + fresh_total, moved_total, fresh_total))
    out.append("- 下面的门禁、数值、日志线索只扫描新写的行")
    for path, n in fresh_by_file.most_common(min(cap, 15)):
        out.append("- 新写代码行最多：`%s` %d 行" % (path, n))
    out.append("")

    # line hints
    gates, numbers, logs = [], [], []
    for f in files:
        if not scanned(f) or not (is_code(f["path"]) or is_build(f["path"])) or is_test(f["path"]):
            continue
        for no, text in fresh_lines.get(f["path"], []):
            t = text.strip()
            if not t or INCLUDE_RE.match(t):
                continue
            loc = "`%s:%d` %s" % (f["path"], no, t[:120])
            if GATE_RE.search(t):
                gates.append(loc)
            if is_code(f["path"]) and not COMMENT_ONLY_RE.match(t) and NUMBER_RE.search(t):
                numbers.append(loc)
            if LOG_RE.search(t):
                logs.append(loc)
    emit_list(out, "门禁线索（新增行含超时、重试、拒绝、上限等字样，%d 条）" % len(gates), gates, cap)
    emit_list(out, "数值线索（新增代码行含十六进制、带单位或三位以上数字，%d 条）" % len(numbers), numbers, cap)
    emit_list(out, "新增日志调用（%d 条）" % len(logs), logs, cap)

    # tests
    code_changed = [f for f in files if is_code(f["path"]) and not is_test(f["path"]) and f["status"] != "removed"]
    tests_changed = [f for f in files if is_test(f["path"])]
    out.append("## 测试")
    out.append("")
    out.append("- 改动的非测试代码文件：%d 个；改动的测试文件：%d 个" % (len(code_changed), len(tests_changed)))
    tdirs = Counter(dir_key(f["path"]) if not f["path"].startswith("tests/") else "/".join(f["path"].split("/")[:3]) + "/"
                    for f in tests_changed)
    for k, v in tdirs.most_common(cap):
        out.append("- 测试改动：%s ×%d" % (k, v))
    out.append("")

    # docs and registry
    docs = ["`%s`（%s）" % (f["path"], f["status"]) for f in files if is_doc(f["path"])]
    emit_list(out, "文档改动（%d 个）" % len(docs), docs, cap)
    if registry:
        hit = any(f["path"] == registry for f in files)
        out.append("## 受控文件登记表")
        out.append("")
        out.append("- `%s`：%s" % (registry, "本 PR 有改动" if hit else "本 PR 未改动"))
        out.append("")

    nopatch = [f["path"] for f in files if not f.get("patch") and f["status"] != "removed"
               and not any(f["path"].startswith(p) for p in excludes)
               and (is_code(f["path"]) or is_build(f["path"]))]
    emit_list(out, "没有拿到 diff 的代码文件（二进制、过大或纯重命名，行扫描未覆盖）", ["`%s`" % p for p in nopatch], cap)
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--pr")
    src.add_argument("--repo")
    ap.add_argument("--base")
    ap.add_argument("--head", default="HEAD")
    ap.add_argument("--exclude", default="vendor/,third_party/")
    ap.add_argument("--registry")
    ap.add_argument("--max-items", type=int, default=40)
    args = ap.parse_args(argv)
    if args.repo and not args.base:
        ap.error("--repo 需要同时给出 --base")
    excludes = [p for p in args.exclude.split(",") if p]
    if args.pr:
        meta, body, files, commits = collect_github(args.pr)
    else:
        meta, body, files, commits = collect_local(args.repo, args.base, args.head)
    sys.stdout.write(analyse(meta, body, files, commits, excludes, args.registry, args.max_items) + "\n")


if __name__ == "__main__":
    main()
