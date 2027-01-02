"""Detección preventiva de secretos (no es una garantía)."""
import re
from pathlib import Path

NAMES = re.compile(r"(^|/)(\.env(\.(?!example)[\w-]+)?|id_rsa|id_ed25519|[^/]+\.(pem|key|pfx|p12))$", re.I)
SECRETS = re.compile()