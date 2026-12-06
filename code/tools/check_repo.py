#!/usr/bin/env python3
"""repo-guard: keep raw data, large files, and secrets out of Git.

Usage:
    python code/tools/check_repo.py --staged   # pre-commit hook
    python code/tools/check_repo.py --all      # CI / manual check

Exit codes: 0 = pass, 1 = violations, 2 = usage/Git error.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MAX_MB = 5.0
DEFAULT_RESULTS_MAX_MB = 1.0
LFS_POINTER_PREFIX = b"version https://git-lfs.github.com/spec/v1"
SELF_EXCLUDE = {"code/tools/check_repo.py"}
APPROVED_ATTACHMENT_PREFIX = "data/knowledge-base/"

DATA_EXTS = {
    ".csv",
    ".tsv",
    ".xlsx",
    ".xls",
    ".parquet",
    ".feather",
    ".db",
    ".sqlite",
    ".sqlite3",
    ".zip",
    ".7z",
    ".rar",
    ".tar",
    ".gz",
    ".bz2",
    ".xz",
    ".h5",
    ".hdf5",
    ".nc",
    ".mat",
    ".pkl",
    ".joblib",
    ".npy",
    ".npz",
    ".pt",
    ".pth",
    ".onnx",
}

RESULTS_ALLOWED_EXTS = {".csv", ".tsv"}
GENERATED_PARTS = {"__pycache__", ".venv", "venv", ".pytest_cache", ".mypy_cache", ".ruff_cache"}
GENERATED_EXTS = {".log", ".tmp", ".pyc", ".pyo"}

# High-confidence patterns first; the generic assignment pattern is last.
SECRET_PATTERNS = [
    ("私钥", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("GitHub Token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{22,}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("API key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    (
        "通用密钥赋值",
        re.compile(
            r"(?i)\b(?:api[_-]?key|secret|token|password|passwd)\b"
            r"\s*[:=]\s*['\"]?([A-Za-z0-9_\-]{8,})"
        ),
    ),
]

PLACEHOLDER_RE = re.compile(
    r"(?i)(your|example|sample|dummy|fake|test|changeme|placeholder|xxx|<|\$\{|\.\.\.)"
)


class GuardError(RuntimeError):
    pass


def git(*args: str) -> bytes:
    try:
        return subprocess.check_output(
            ["git", *args],
            cwd=ROOT,
            stderr=subprocess.PIPE,
        )
    except FileNotFoundError as exc:
        raise GuardError("找不到 git 命令，请先安装 Git。") from exc
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", "replace").strip()
        raise GuardError(f"git {' '.join(args)} 失败：{detail}") from exc


def split_z(raw: bytes) -> list[str]:
    text = raw.decode("utf-8", "surrogateescape")
    return [item for item in text.split("\0") if item]


def normalize(path: str) -> str:
    return path.replace("\\", "/")


def is_lfs_pointer(content: bytes) -> bool:
    return content.startswith(LFS_POINTER_PREFIX)


def is_binary(content: bytes) -> bool:
    if is_lfs_pointer(content):
        return True
    return b"\0" in content[:8192]


def check_path(path: str) -> list[str]:
    p = normalize(path)
    name = Path(p).name
    approved_attachment = p.startswith(APPROVED_ATTACHMENT_PREFIX)
    problems: list[str] = []

    if name.startswith("附件") and not approved_attachment:
        problems.append("附件默认视为受限资料；已批准的附件只能放 data/knowledge-base/")

    if p.startswith("data/") and p not in {"data/README.md"} and not approved_attachment:
        problems.append("data/ 只允许 data/README.md 和 data/knowledge-base/ 下已批准的附件")

    if any(part in GENERATED_PARTS for part in p.split("/")):
        problems.append("生成物/缓存目录不应提交")

    if name == ".env" or (name.startswith(".env.") and name != ".env.example"):
        problems.append("环境变量文件不应提交；需要模板时用 .env.example")

    if name.startswith(("config.local.", "settings.local.")):
        problems.append("本地配置文件不应提交")

    if re.search(r"(^|/)(credentials|secrets)[^/]*\.(json|ya?ml)$", p, re.IGNORECASE):
        problems.append("凭据/密钥文件不应提交")

    suffix = Path(p).suffix.lower()
    if suffix in {".pem", ".key", ".p12", ".pfx"}:
        problems.append("证书/私钥文件不应提交")

    if suffix in GENERATED_EXTS:
        problems.append("日志/临时文件不应提交")

    if suffix in DATA_EXTS:
        if p.startswith("results/") and suffix in RESULTS_ALLOWED_EXTS:
            pass  # size limit is enforced separately
        elif approved_attachment:
            pass  # explicitly approved; size limit is enforced separately
        else:
            problems.append(f"数据/归档/模型文件（{suffix}）不应提交；见 docs/data-policy.md")

    return problems


def check_size(
    path: str,
    size: int,
    content_prefix: bytes,
    max_mb: float,
    results_max_mb: float,
) -> list[str]:
    p = normalize(path)
    if is_lfs_pointer(content_prefix):
        return []

    suffix = Path(p).suffix.lower()
    if p.startswith("results/") and suffix in RESULTS_ALLOWED_EXTS:
        limit_mb = results_max_mb
        label = "结果表"
    else:
        limit_mb = max_mb
        label = "文件"

    if size > limit_mb * 1024 * 1024:
        return [
            f"{label} {size / (1024 * 1024):.1f} MB，超过 {limit_mb:.1f} MB 限制；"
            "请用 Release/受控网盘，或拆成聚合结果"
        ]
    return []


def check_secrets(path: str, content: bytes) -> list[str]:
    p = normalize(path)
    if p in SELF_EXCLUDE or is_binary(content) or is_lfs_pointer(content):
        return []

    text = content.decode("utf-8", "replace")
    problems: list[str] = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for label, pattern in SECRET_PATTERNS:
            match = pattern.search(line)
            if not match:
                continue
            if label == "通用密钥赋值" and PLACEHOLDER_RE.search(match.group(1)):
                continue
            problems.append(f"疑似{label}（第 {lineno} 行）；确认后删除并轮换密钥")
            break
    return problems


def staged_files() -> list[str]:
    return split_z(git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z"))


def tracked_files() -> list[str]:
    return split_z(git("ls-files", "-z"))


def staged_blob(path: str) -> bytes:
    return git("show", f":{path}")


def staged_size(path: str) -> int:
    raw = git("cat-file", "-s", f":{path}").strip()
    return int(raw)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description="拦截数据文件、超大文件和疑似密钥")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--staged", action="store_true", help="只检查已暂存文件（pre-commit）")
    mode.add_argument("--all", action="store_true", help="检查所有已跟踪文件（CI/手动）")
    parser.add_argument("--max-mb", type=float, default=DEFAULT_MAX_MB, help="普通文件大小上限（MB）")
    parser.add_argument(
        "--results-max-mb",
        type=float,
        default=DEFAULT_RESULTS_MAX_MB,
        help="results/ 下聚合表大小上限（MB）",
    )
    args = parser.parse_args()

    if not args.staged and not args.all:
        args.all = True

    try:
        paths = staged_files() if args.staged else tracked_files()
    except GuardError as exc:
        print(f"repo-guard: {exc}", file=sys.stderr)
        return 2

    if not paths:
        print("repo-guard: 没有需要检查的文件。")
        return 0

    violations: list[str] = []
    for path in paths:
        try:
            if args.staged:
                size = staged_size(path)
                if size <= 20 * 1024 * 1024:
                    blob = staged_blob(path)
                    prefix = blob[:256]
                else:
                    blob = b""
                    prefix = b""
            else:
                file_path = ROOT / path
                if not file_path.exists():
                    continue
                size = file_path.stat().st_size
                with file_path.open("rb") as handle:
                    prefix = handle.read(256)
                blob = b""
                if size <= 20 * 1024 * 1024:
                    with file_path.open("rb") as handle:
                        blob = handle.read()
        except (OSError, GuardError) as exc:
            violations.append(f"{path}: 无法读取（{exc}）")
            continue

        for problem in check_path(path):
            violations.append(f"{path}: {problem}")
        for problem in check_size(path, size, prefix, args.max_mb, args.results_max_mb):
            violations.append(f"{path}: {problem}")
        for problem in check_secrets(path, blob):
            violations.append(f"{path}: {problem}")

    if violations:
        print(f"repo-guard: 发现 {len(violations)} 个问题，提交/合并已阻止：", file=sys.stderr)
        for item in violations:
            print(f"  - {item}", file=sys.stderr)
        print(
            "\n处理方式见 docs/data-policy.md。不要用 --no-verify 或 git add -f 绕过。",
            file=sys.stderr,
        )
        return 1

    print(f"repo-guard: 通过（检查 {len(paths)} 个文件）。")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except GuardError as exc:
        print(f"repo-guard: {exc}", file=sys.stderr)
        raise SystemExit(2)
