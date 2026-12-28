import unicodedata

from gitpilot.core.i18n import _
from gitpilot.features.repository import RepoStatus

WIDTH = 42
MENU = ["Repository Manager", "Smart Commit", "Branch Manager", "GitPilot Safety",
        "Analytics", "Assistant", "Doctor", "Timeline", "Backup", "Reports",
        "Workflows", "Settings"]
LABELS = {"modified": "modificado", "added": "nuevo (preparado)",
          "deleted": "eliminado", "renamed": "renombrado", "untracked": "nuevo (sin seguimiento)", "conflict": "conflicto"}

def clean(text: str) -> str:
    return "".join(c if c.isprintable() else "?" for c in text)


def _width(text: str) -> int:
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 0 if unicodedata.combining(c) else 1
               for c in text)


def _row(text: str = "", center: bool = False) -> str:
    if _width(text) > WIDTH - 2:
        while _width(text) >WIDTH - 5:
            text = text[:-1]
        text += "..."
    free = WIDTH - _width(text)
    left = free // 2 if center else 2
    body = " " * left + text + " " * (free - left)
    return f"||{body}||"


def menu(status: RepoStatus | None) -> str:
    line = "=" * WIDTH
    rows = [f]