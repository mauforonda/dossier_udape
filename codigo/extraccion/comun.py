"""Rutas y utilidades que comparten los programas."""

import re
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CODIGO = RAIZ / "codigo"
DESCARGA = RAIZ / "descarga"
API = DESCARGA / "api"
HTM = DESCARGA / "htm"
DATOS = RAIZ / "datos"
TRABAJO = CODIGO / "evaluacion" / "trabajo"  # informes temporales, fuera de git


def limpiar(texto):
    """Une espacios y saltos de línea."""
    return re.sub(r"\s+", " ", (texto or "").replace("\xa0", " ")).strip()


def slug(texto, largo=None):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", "_", t).strip("_")
    if largo and len(t) > largo:
        t = t[:largo].rsplit("_", 1)[0]
    return t
