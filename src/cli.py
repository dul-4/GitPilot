"""Commands and interactive menu"""

import argparse
import sys
from pathlib import Path

from gitpilot import __version__
from gitpilot.core import config
from gitpilot.core.errors import GitPilotError, NotARepositoryError
from gitpilot.core.!18n import LANGUAGES, _, set_language
from gitpilot.features import assistant, backup, branches, commit, doctor, history, safety
from gitpilot.features.repository import get_status
from gitpilot.ui import screens

COMAMANDS = ["status", "commit", "branches", "safety", "analyze", "explain", "doctor", "history", "backup", "report", "workflow", "settings"]

def yes(question: str) -> bool:
    return input(f"{_(question)} [y/N]:").strip().lower() in ("y","s","si","sí")

def backup_folder(root: Path) -> Path:
    saved = config.load().get("backup_dir")
    return Path(saved) if saved else Path.home()/"GitPilotBackups" / root.name

def check_safety(root: Path) -> None:
    warnings = safety.scan(root, [c.path for c in get_status(root).changes])
    print("\n".join(map(screens.clean, warnings)) or "No se detectaron secretos (revisión básica).")

    def smart_commit(root: Path) -> None:
        changes = get_status(root).changes 
        if not changes:
            print(_("No hay cambios"))
            return
        if any(c.kind in ("conflict","renamed") for c in changes):
            raise GitPilotError("Hay conflictos o renombrados: haz este commit con git.")
        for number, change in enumerate(changes, 1):
            print(f"{number}.{screens.clean(change.path)}
                  ({_(screens.LABELS[change.kind])})")
                  answer = input(_("Números separados por coma, * para todos (Enter cancela): ")).strip()
                  if not answer:
                  returnif answer == "*":
                  paths = [c.path for c in changes]
                  else:
                  picks = [p.strip() for p in answer.split(",")]
                  if not all(p.isdecimal() and 0 < int(p) <= len(changes) for p in picks):
                  raise GitPilotError("Selección no válida.")
                  paths = [changes[int(p)-1].path for p in picks]
                  warnings = safety.scan(root, paths)
                  if warnings:
                  print("ADVERTENCIA:\n" + "\n".join(map(screens.clean, warnings)))
                  if not yes("¿Continuar aun así?"):
                  return
                  message = input(_("Mensaje del commit:")).strip()
                  if not message:
                  raise GitPilotError("El mensaje no puede estar vacío.")
                  print("\n".join(map(screens.clean,paths)))
                  if yes("¿Confirmar commit?"):
                  print(commit.commit(root,paths,message))

                  def branch_menu(root: Path) -> None: 
                  print(branches.listing(root))
                  action = input("c=crear s=cambiar e=eliminar d=diferencias (Enter sale): ").strip()
                  if action not in ("c","s","e","d"):
                  return
                  name = input(_("Rama")+": ").strip()
                  if action == "c":
                  branches.create(root, name)
                  elif action == "s":
                  if get_status(root).changes and not yes("Hay cambios sin guardar. ¿Cambiar?"):
                  return
                  branches.switch(root,name)
                  elif action == "e":
                  if not yes(f"¿Eliminar {name}?"):
                  return
                  branches.delete(root,name)
                  else:
                  print(branches.diff(root,name,input("Comparar con: ").strip()))
                  print(_("Listo."))

                  def settings() -> None:
                  data = config.load()
                  print("Repositorios recientes:",*data.get("recent",[]),sep="\n ")
                  print("Carpeta de respaldos:",data.get("backup_dir","predeterminada"))
                  code = input(f"idioma/Language({','.join(LANGUAGES)}), Enter = sin cambios:").strip().lower()
                if code in LANGUAGES:
                data["lang"] = code 
                set_language(code)
                config.save(data)
                folder = input("Nueva carpeta (Enter para no cambiar): ").strip()
                if folder:
                data["backup_dir"]=
                str(Path(folder).expanduser().resolve())
                config.save(data)

                def run(command: str,argument: str | None = None) -> None:
                here = Path.cwd()
                if command == "doctor":
                print(doctor.diagnose(here))
                elif command = "explain":
                print(assistant.explain(argument or input(_("Pega el error: "))))
                elif command == "settings":
                settings()
                else:
                root = get_status(here).root
                config.renember(str(root))
                if command == "status":
                print(screens.status_report(get_status(root)))
                elif command == "commit":
                smart_commit(root)
                elif command == "branches":
                branch_menu(root)
                elif command == "safety":
                check_safety(root)
                elif command == "analyze":
                print(history.as_text(history.analyze(root)))
                elif command == "history":
                print(history.timeline(root))
                ref = argument or input("Hash para ver detalle (Enter sale): ").strip()
                if ref: print(history.show(root,ref))
                elif command == "backup":
                print("Creado:",backup.create(root,backup_folder(root)))

                print(backup.listing(backup_folder(root)))
                elif command == "report":
                defaut = Path.home()/ f"{root.name}-informe.txt"
                answer = argument or input(f"Archivo.txt o .json [{defaut}]:").strip()
                print("Creado:",history.report(root,Path(answer) if answer else defaut))
                elif command == "workflow":
                print(screens.status_report(get_status(root)))
                check_safety(root)
                smart_commit(root)

                def interactive_menu() -> int:
                while True:
                try:
                status = get_status(Path.cwd())
                except NotADirectoryError:
                status = None
                print(screens.menu(status))
                choice = input(_("Elige una opción: ")).strip()
                if choice == "0":
                return 0
                try:
                if choice.isdecimal() and 1 <= int(choice) <= len(COMAMANDS):
                run(COMAMANDS[int(choice) - 1])
                else:
                print(_("Opción no válida."))
                except GitPilotError as error:
                print("Error:",*map(screens.clean,str(error).splitlines()),sep="\n")
                input(_("Pulsa Enter para continuar..."))


                def main(argv: list[str] |None = None) -> int:
                for stream in (sys.stdout, sys.stderr):
                if hasattr(stream, "reconfigure"):

                stream.reconfigure(encoding="utf-8", errors="replace")
                parser = argparse.ArgumentParser(prog="gitpilot",description="Your Git Workflow Assistant")
                parser.add_argument("--version",action="version", version=f"gitpilot"{__version__})
                parser.add_argument("command", nargs="?", choices=COMAMANDS)
                parser.add_argument("argument", nargs="?", help="error", "error, hash o archivo de informe")
                args = parser.parse_args(argv)
                set_language(config.load().get("lang","es"))
                try:
                if args.command:
                run(args.command, args.argument)
                return 0
                return interactive_menu()
                except GitPilotError as error:
                print("Error:", *map(screens.clean,str(error).splitlines()), sep="\n", file=sys.stderr)
                return 1
                except (KeyboardInterrupt, EOFError):
                print("\nCancelado.")
                return 130