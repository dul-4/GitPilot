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
    rows = [f"╔{line}╗", _row("G I T P I L O T", True), 
            _row("Your Git Workflow Assistant", True), _row(), f"╠{line}╣", _row()]
rows += [_row(f"{n:>2}. {item}") for n, item in enumerate(MENU, 1)]
rows += [_row(" 0. " + _("Salir")), _row(), f"╠{line}╣"]
if status:
    rows += [_row(f"{_('Repositorio')}: {clean(status.name)}"),
             _row(f"{_('Rama')}: {clean(status.branch)}"),
             _row(f"{_('Archivos con cambios')}: {len(status.changes)}")]
else:
    rows.append(_row(_("Sin repositorio en esta carpeta")))
return "\n".join(rows + [f"╚{line}╝"])


def status_report(status: RepoStatus) -> str:
    branch = status.branch
    if branch == "(detached)":
        branch = "(HEAD separado)"
    lines = [f"{_('Repositorio')}: {clean(status.name)}",
             f"{_('Rama')}: {clean(branch)}"]
    if not status.changes:
        lines.append(_("Sin cambios pendientes."))
    else:
        lines.append(f"{_('Archivos con cambios')}: {len(status.changes)}")
        lines += [f" {_(LABELS[c.kind]):<24} {clean(c.path)}" for c in status.changes]
    return "\n".join(lines)