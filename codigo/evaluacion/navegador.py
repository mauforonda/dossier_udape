"""Lee cada cuadro como lo muestra el navegador: referencia independiente del extractor.

Uso: python codigo/evaluacion/navegador.py [codigo ...]     (sin argumentos, todos)

Escribe codigo/evaluacion/trabajo/navegador/<codigo>.json: una lista de filas visibles;
cada fila, una lista de celdas con texto [x, ancho, texto] en píxeles. No usa
codigo/rejilla.py: la visibilidad y la posición las decide Chromium.
"""

import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "extraccion"))

from playwright.sync_api import sync_playwright

from comun import DESCARGA, HTM, TRABAJO

SALIDA = TRABAJO / "navegador"

_LEER = """() => Array.from(document.querySelectorAll('tr')).map(tr => {
  const celdas = [];
  for (const td of tr.cells) {
    const r = td.getBoundingClientRect();
    const s = getComputedStyle(td);
    if (r.width < 1 || r.height < 1 || s.visibility !== 'visible') continue;
    const texto = td.innerText.replace(/\\s+/g, ' ').trim();
    if (texto) celdas.push([Math.round(r.x), Math.round(r.width), texto]);
  }
  return celdas;
}).filter(f => f.length)"""


def _lote(codigos):
    with sync_playwright() as p:
        navegador = p.chromium.launch()
        # El HTML es contenido descargado: sin JavaScript propio ni red.
        contexto = navegador.new_context(viewport={"width": 1500, "height": 900}, java_script_enabled=False)
        contexto.route("http*://**", lambda ruta: ruta.abort())
        pagina = contexto.new_page()
        for codigo in codigos:
            pagina.goto((HTM / f"{codigo}.htm").as_uri())
            (SALIDA / f"{codigo}.json").write_text(
                json.dumps(pagina.evaluate(_LEER), ensure_ascii=False), encoding="utf-8"
            )
        navegador.close()
    return len(codigos)


def main(codigos):
    SALIDA.mkdir(parents=True, exist_ok=True)
    if not codigos:
        with (DESCARGA / "cuadros.csv").open(encoding="utf-8") as f:
            codigos = [r["codigo"] for r in csv.DictReader(f)]
    n = 6
    with ProcessPoolExecutor(n) as p:
        total = sum(p.map(_lote, [codigos[i::n] for i in range(n) if codigos[i::n]]))
    print(f"{total} cuadros leídos en {SALIDA}")


if __name__ == "__main__":
    main(sys.argv[1:])
