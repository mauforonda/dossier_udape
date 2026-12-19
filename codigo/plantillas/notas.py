"""Agrega las notas al pie del cuadro como notas de su primera tabla, si el modelo no tiene notas.

Uso: python codigo/plantillas/notas.py c01060201

Las marcas de las notas en la hoja son ambiguas; si una nota es de una variable concreta,
muévala a mano a {texto, variables}.
"""

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "codigo" / "extraccion"))
import yaml  # noqa: E402

import modelo  # noqa: E402
from tabla import construir  # noqa: E402


def main(codigo):
    ruta = modelo.MODELOS / f"{codigo}.yaml"
    texto = ruta.read_text(encoding="utf-8")
    notas = list(dict.fromkeys(n["texto"] for n in construir(codigo).notas if n["id"] != "p"))
    # Las tablas pueden ir con sangría de 2 («  - nombre») o de 0 («- nombre»).
    s = "    " if "\n    filas:\n" in texto else "  "
    if not notas or f"\n{s}notas:\n" in texto:
        return
    bloque = f"{s}notas:\n" + "".join(
        f"{s}  - {yaml.safe_dump(n, allow_unicode=True, width=1000).strip().removesuffix(chr(10) + '...')}\n" for n in notas
    )
    ancla = f"{s}avisos:\n" if f"\n{s}avisos:\n" in texto.split(f"\n{s}filas:\n")[0] else f"{s}filas:\n"
    ruta.write_text(texto.replace(ancla, bloque + ancla, 1), encoding="utf-8")
    modelo.cargar(codigo)
    print(f"{codigo}: {len(notas)} notas")


if __name__ == "__main__":
    for c in sys.argv[1:]:
        main(c)
