from dataclasses import dataclass, field
from pathlib import Path

from gitpilot.core.git import run_git


@dataclass
class FileChange:
    path: str
    kind: str

@dataclass
class RepoStatus:
    name: str
    root: Path
    branch: str = ""
    changes: list[FileChange] = field(default_factory=list)

def _kind(xy: str) -> str:
    if "D" in xy:
        return "deleted"
    if "R" in xy or "C" in xy:
        return "renamed"
    if "A" in xy:
        return "added"
    return "modified"


def parse_status(output: str, status: RepoStatus) -> RepoStatus:
    entries = iter(output.split("\0"))
    for entry in entries:
        if entry.startswith("# branch.head "):
            status.branch = entry.removeprefix("# branch.head ")
        elif entry.startswith("1 "):
            parts = entry.split(" ", 8)
            status.changes.append(FileChange(parts[8], _kind(parts[1])))
        elif entry.startswith("2 "):
            parts = entry.split(" ", 9)
            status.changes.append(FileChange(parts[9], _kind(parts[1])))
            next(entries, None)
        elif entry.startswith("u "):
            status.changes.append(FileChange(entry.split(" ", 10)[10], "conflict"))
        elif entry.startswith("? "):
            status.changes.append(FileChange(entry[2:], "untracked"))
    return status

def get_status(path: Path) -> RepoStatus:
    root = Path(run_git(["rev-parse", "--show-toplevel"], path).rstrip("\r\n"))
    output = run_git(
        ["status", "--porcelain=v2", "--branch", "-z", "--untracked-files=all"], root)
    return parse_status(output, RepoStatus(name=root.name, root=root))