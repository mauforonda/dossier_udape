"""Captura cómo se ve un cuadro en el navegador, para comparar con los datos extraídos.

Uso: python codigo/evaluacion/capturar.py c01010101 [c...] --destino /ruta [--alto 1400] [--y 0]
Escribe <destino>/<codigo>.png con la ventana que empieza en el píxel --y.
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))

from playwright.sync_api import sync_playwright

from comun import HTM


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("codigos", nargs="+")
    ap.add_argument("--destino", required=True, type=Path)
    ap.add_argument("--ancho", type=int, default=1500)
    ap.add_argument("--alto", type=int, default=1100)
    ap.add_argument("--y", type=int, default=0)
    a = ap.parse_args()
    a.destino.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        navegador = p.chromium.launch()
        # El HTML es contenido descargado: sin JavaScript ni red.
        contexto = navegador.new_context(
            viewport={"width": a.ancho, "height": a.alto}, java_script_enabled=False
        )
        contexto.route("http*://**", lambda ruta: ruta.abort())
        pagina = contexto.new_page()
        for codigo in a.codigos:
            pagina.goto((HTM / f"{codigo}.htm").as_uri())
            total = pagina.evaluate("document.documentElement.scrollHeight")
            y = min(a.y if a.y >= 0 else total + a.y, max(total - a.alto, 0))
            pagina.screenshot(
                path=a.destino / f"{codigo}.png",
                full_page=True,
                clip={"x": 0, "y": y, "width": a.ancho, "height": min(a.alto, total - y)},
            )
            print(a.destino / f"{codigo}.png", f"(alto total {total}px)")
        navegador.close()


if __name__ == "__main__":
    main()
