# Pipeline de extracción y verificación

## Reproducir los datos

Desde la raíz del repositorio, con Python 3.12:

```bash
pip install -r requirements.txt
python codigo/descargar.py          # agrega --forzar para volver a bajar todo
python codigo/catalogo.py           # genera descarga/cuadros.csv
python codigo/construir.py          # reconstruye toda la carpeta datos/
```

Sin `--forzar`, `descargar.py` reutiliza los archivos ya descargados. `construir.py` reemplaza `datos/` por completo.

## Estructura de `codigo/`

| Ruta | Función |
| --- | --- |
| `descargar.py` | Descarga los JSON de la API y el HTML de cada cuadro en `descarga/`. |
| `catalogo.py` | Genera `descarga/cuadros.csv` y asigna la carpeta de cada paquete. |
| `construir.py` | Genera los 705 paquetes, `datos/catalogo.csv`, `datos/etiquetas.parquet` y los índices. |
| `ajustes.json` | Correcciones puntuales por cuadro, cada una con su motivo. |
| `extraccion/` | Módulos del extractor genérico, lector de modelos, generador de paquetes y readmes. |
| `modelos/` | 83 modelos YAML escritos a mano para cuadros contables y tablas complejas. |
| `plantillas/` | Herramientas auxiliares para redactar y depurar modelos YAML. |
| `evaluacion/` | Pruebas de referencia, verificación automática y rondas de evaluación con agente. |

### Módulos en `codigo/extraccion/`

| Archivo | Función |
| --- | --- |
| `comun.py` | Rutas del repositorio y normalización de texto. |
| `ajustes.py` | Carga y combina entradas de `codigo/ajustes.json`. |
| `rejilla.py` | Lee el HTML como una rejilla de celdas con su estilo y sangría. |
| `bloques.py` | Separa títulos, encabezados, filas de datos y notas. |
| `valores.py` | Reconoce números, fechas, departamentos, área geográfica y sexo. |
| `extraer.py` | Convierte cada número en un registro con sus etiquetas de fila y columna. |
| `jerarquia.py` | Reconstruye la jerarquía de filas a partir de las sumas. |
| `tabla.py` | Arma columnas, marca agregados, retira totales territoriales redundantes y ordena notas. |
| `modelo.py` | Lee cuadros con modelo en `codigo/modelos/` y comprueba sus identidades. |
| `paquete.py` | Escribe los parquet, `datapackage.json` y `readme.md` de un cuadro. |
| `readme.py` | Genera `readme.md` exclusivamente desde `datapackage.json`. |
| `indices.py` | Escribe `datos/catalogo.csv`, `datos/etiquetas.parquet` y los `README.md` de `datos/`. |

Para inspeccionar o reconstruir un solo cuadro:

```bash
python codigo/extraccion/rejilla.py c01010101
python codigo/extraccion/paquete.py c01010101
```

## Corregir un cuadro

### Extractor genérico (`ajustes.json`)

Si el patrón se repite en varios cuadros, corríjalo en `codigo/extraccion/`. Si es propio de un cuadro, agregue una entrada en `codigo/ajustes.json` (las claves admitidas están en `codigo/extraccion/ajustes.py`):

- `corregir_celdas` corrige erratas de la fuente, o rótulos que impiden leer la estructura del cuadro. Exige indicar el texto original; `motivo` dice cuál es el caso.
- `no_sumable` o `jerarquia_revisada` documentan grupos que no suman por diseño (tasas, promedios) o por diferencias de la fuente.
- `revisado` deja constancia de que un cuadro se comprobó a mano contra el HTML.

### Cuadros con modelo (`modelos/<codigo>.yaml`)

Use un modelo cuando las filas no formen un árbol simple de sumas (estados contables, balanza de pagos, operaciones fiscales, cuentas nacionales).

1. Inspeccione el HTML con `python codigo/extraccion/rejilla.py <codigo>`.
2. Cree `codigo/modelos/<codigo>.yaml` (formato en `codigo/extraccion/modelo.py`; ejemplo en [`c01020501.yaml`](modelos/c01020501.yaml)). Puede partir de un borrador de `codigo/plantillas/`:
   - `borrador.py`: borrador general a partir de la sangría.
   - `plantilla_fiscal.py`, `plantilla_financiera.py`, `plantilla_fondos.py`, `plantilla_municipal.py`: plantillas por familia de cuadros.
3. Verifique el modelo con `python codigo/extraccion/modelo.py <codigo>`. El programa falla si alguna fila de la hoja queda sin asignar y lista las identidades que no cuadran.
4. Para resolver discrepancias, compruebe la causa en el HTML: fórmula del modelo, ceros sin desglose (`sin_desglose.py`), cambio de signo (`signos.py`), detalles parciales (`parciales.py`) o error propio de la fuente (se documenta como advertencia). `notas.py` copia las notas al pie.
5. Reconstruya el paquete con `python codigo/extraccion/paquete.py <codigo>`.

## Verificar después de cada cambio

Los informes temporales se escriben en `codigo/evaluacion/trabajo/` (ignorado por git).

```bash
python codigo/construir.py
```

| Paso | Comando | Qué comprueba |
| --- | --- | --- |
| 1 | `python codigo/evaluacion/referencia.py` | Casos comprobados en pantalla (`referencia.json`). |
| 2 | `python codigo/evaluacion/diferencias.py` | Paquetes que cambiaron respecto al último commit. |
| 3 | `python codigo/evaluacion/verificar.py` | Cobertura numérica contra el HTML, hashes, esquemas, claves únicas y consultas de ejemplo. |
| 4 | `python codigo/evaluacion/reglas.py` | Coherencia entre los datos y las reglas que declara cada readme. |
| 5 | `python codigo/evaluacion/sospechas.py` | Indicios automáticos de error en paquetes sin modelo. |
| 6 | `python codigo/evaluacion/evaluacion.py` | Resumen por cuadro en `evaluacion_cuadros.csv` (requiere ejecutar `verificar.py` antes). |
| 7 | `python codigo/evaluacion/sumas.py <commit>` | Compara cuántos grupos suman su detalle respecto a otro commit. |

`navegador.py`, `capturar.py` y `ronda.py` preparan rondas de evaluación con un segundo agente (usando [`evaluador.md`](evaluacion/evaluador.md)) y requieren `playwright install chromium`.
