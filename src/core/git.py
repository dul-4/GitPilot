"""Módulo que ejecuta Git."""
import os
import subprocess
from pathlib import Path

from gitpilot.core.errors import GitCommandError, GitNotFoundError, NotARepositoryError


def run_git(args: list[str], cwd: Path) -> str:
    if not cwd.is_dir():
        raise GitCommandError("La carpeta no existe: {}".format(cwd))
    env = {**os.environ, "LC_ALL": "C", "GIT_OPTIONAL_LOCKS": "0"}
    try:
        result = subprocess.run(
            ["git", *args], cwd=cwd, env=env, capture_output=True,
            encoding="utf-8", errors="replace", timeout=30,
        )
    except FileNotFoundError:
        raise GitNotFoundError("Git no está instalado o no eatá en el PATH.") from None
    except subprocess.TimeoutExpired:
        raise GitCommandError("Git tardó demasiado en responder.") from None
    if result.returncode != 0:
        if "not a git repository" in result.stderr:
            raise NotARepositoryError(
                "Esta carpeta no está dentro de un repositorio Git: {}".format(cwd))
        raise GitCommandError(result.stderr.strip() or "Git falló.")
    return result.stdout