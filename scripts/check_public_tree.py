#!/usr/bin/env python3
"""公开树体检：运维 / 私有库文件不得出现在公开仓库。

红线五（Jun 2026-12-20 192032337，见私有库 AGENTS.md）：规范文档、AGENTS.md、
一切运维文件不得出现在公开仓库与站点根目录；「隐藏路径」不算数，因为仓库本身可浏览。

为什么单独一个脚本：2026-12-20 删过一次 AGENTS.md / CLAUDE.md，10 分钟后被一次
内容推送（整树覆盖）带回来，直到 2026-12-25 才被发现——期间一直公开可读。
所以这道检查必须进发布链，且**文件存在即失败**，不是警告。

用法：
    python3 scripts/check_public_tree.py              # 查当前仓库的提交树 HEAD
    python3 scripts/check_public_tree.py --root DIR   # 查任意目录（自查 / 回归用）
    python3 scripts/check_public_tree.py --list       # 顺便打印被检查的文件数

退出码：命中禁止文件 = 1；干净 = 0。
"""
from __future__ import annotations

import argparse
import fnmatch
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 文件名（任意层级）一律禁止出现在公开仓库
FORBIDDEN_NAMES = (
    "AGENTS.md",
    "CLAUDE.md",
    "MEMORY.md",
    "handoff.md",
    "decisions.md",
    "private-ops.md",
    "manifest.json",
)

# 路径模式（相对仓库根，fnmatch 语法）——私有库 / 运维产物的常见落点
FORBIDDEN_PATTERNS = (
    "data/sources.json",
    "sources.json",
    "runbook*",
    "*runbook*",
    "deals-kb*",
    "*deals-kb*",
    "site-specs*",
    "*site-specs*",
    "*.token",
    "secrets/*",
)

# 明确允许的公开文档（docs/ 下的读者文档不在此列，按白名单放行目录）
ALLOWED_DIRS = ("docs/", "content/", "src/", "assets/", "scripts/", ".github/", "build/")


def git_files(rev: str = "HEAD") -> list[str]:
    """提交树（默认 HEAD）里的全部文件——这才是「公开仓库里有什么」的判据；
    本地索引可能还留着已删文件的旧条目，不能用来下结论。"""
    out = subprocess.run(
        ["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", rev],
        capture_output=True, text=True, check=True,
    )
    return [line.strip() for line in out.stdout.splitlines() if line.strip()]


def walk_files(root: Path) -> list[str]:
    files = []
    for p in root.rglob("*"):
        if p.is_file() and ".git/" not in str(p.relative_to(root)):
            files.append(str(p.relative_to(root)).replace("\\", "/"))
    return sorted(files)


def violations(paths: list[str]) -> list[str]:
    bad = []
    for path in paths:
        name = path.rsplit("/", 1)[-1]
        if name in FORBIDDEN_NAMES:
            bad.append(f"{path}（文件名 {name} 属运维/私有文件）")
            continue
        for pat in FORBIDDEN_PATTERNS:
            if fnmatch.fnmatch(path, pat) or fnmatch.fnmatch(name, pat):
                bad.append(f"{path}（命中禁止模式 {pat}）")
                break
    return bad


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", help="要检查的目录（默认查本仓库提交树 HEAD）")
    ap.add_argument("--rev", default="HEAD", help="要检查的 git 提交（默认 HEAD）")
    ap.add_argument("--list", action="store_true", help="打印被检查的文件数")
    args = ap.parse_args()

    if args.root:
        root = Path(args.root)
        if not root.is_dir():
            print(f"✗ 目录不存在：{root}", file=sys.stderr)
            return 2
        paths = walk_files(root)
        where = str(root)
    else:
        paths = git_files(args.rev)
        where = f"git 提交树 {args.rev}"

    bad = violations(paths)
    if args.list:
        print(f"检查范围：{where}，共 {len(paths)} 个文件")

    if bad:
        print("✗ 公开树体检失败：发现不该出现在公开仓库的文件", file=sys.stderr)
        for b in bad:
            print(f"  - {b}", file=sys.stderr)
        print(
            "\n处理：用 base_tree 补丁（sha: null）单独提交删除这些文件；"
            "删完重跑本检查，并在下一次每日重建之后再查一次。",
            file=sys.stderr,
        )
        return 1

    print(f"公开树体检通过：{len(paths)} 个文件里没有 AGENTS/CLAUDE/运维/私有库文件")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
