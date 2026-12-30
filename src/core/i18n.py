"""Selección del idioma del usuario"""
from gitpilot.core.translations import T

LANGUAGES = ("es", "en", "pt", "fr", "de", "it", "ja", "zh", "ko", "ru", "tr", "ar")
_current = "es"


def set_language(code: str) -> None:
    global _current
    _current = code if code in LANGUAGES else "es"


def _(text: str) -> str:
    if _current == "es" or text not in T:
        return text
    return T[text].split("|")[LANGUAGES.index(_current) - 1]