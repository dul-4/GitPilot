from pathlib import Path

from gitpilot.core.git import run_git


def commit(root: Path, paths: list[str], message: str) -> str:
    existing = [p for p in paths if (root / p).exists()]
    if existing:
        run_git(["--literal-pathspecs", "add", "-A", "--", *existing], root)
    return run_git(["--literal-pathspecs", "commit", "-m", message, "--", *paths], root)