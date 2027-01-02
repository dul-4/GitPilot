from pathlib import Path

from gitpilot.core.errors import GitPilotError
from gitpilot.core.git import run_git


def _check(root: Path, name: str) -> str:
    if not name or name.startswith("-"):
        raise GitPilotError("Nombre de rama no válido.")
    run_git(["check-ref-format", "--branch", name], root)
    return name


def listing(root: Path) -> str:
    return run_git(["branch", "--list"], root) or "Aun no hay ramas con commits.\n"

def create(root: Path, name: str) -> None:
    run_git(["branch", _check(root, name)], root)

def switch(root: Path, name: str) -> None:
    run_git(["switch", "--no-guess", _check(root, name)], root)

def delete(root: Path, name: str) -> None:
    run_git(["branch", "-d", _check(root, name)], root)

def diff(root: Path, first: str, second: str) -> str:
    refs = f"{_check(root, first)}..{_check(root, second)}"
    return run_git(["diff", "--stat", refs, "--"], root) or "Sin diferencias.\n"