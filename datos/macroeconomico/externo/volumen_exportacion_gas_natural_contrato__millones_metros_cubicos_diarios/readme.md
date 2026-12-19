# Volumen de exportación de gas natural por contrato

## Qué es

Datos anuales de 1992 a 2025, en millones de metros cúbicos diarios. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1992–2025, anual |
| Unidad | En millones de metros cúbicos diarios |
| Territorio más detallado | nacional |
| Filas | 359 |
| Tema | macroeconómico / externo / balanza comercial |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en millones de metros cúbicos diarios). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- ENARSA: Empresa Energía Argentina Sociedad Anónima.
- ENARSA: Empresa Energía Argentina Sociedad Anónima.Volumen a 60°F
- Incluye el combustible utilizado en el sistema GSA.
- Incluye el combustible utilizado en el sistema GSA.Volumen a 68°F
- (3) GSA: Contrato suscrito con Petrobras (Gas Supply Agreement, por sus siglas en inglés).
- (4.1) BG-COMGAS: Empresa creada por la fusión de British Group y la Compañía de Gas Sao Pablo.
- (4.2) MTGAS: Empresa Mato-grossense de Gas.
- (5.1) MTGAS: Empresa Mato-grossense de Gas.
- (5.2) Ambar energía Brasil.
- (6) Empresa Tradener Energía.
- (7) Empresa Delta Energía Brasil.
- (8) Empresa Mercurio cuenta con contrato en firme e interrumpible.

### Definiciones y notas generales

- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/macroeconomico/externo/volumen_exportacion_gas_natural_contrato__millones_metros_cubicos_diarios/datos.parquet'
where concepto_ruta = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/externo/volumen_exportacion_gas_natural_contrato__millones_metros_cubicos_diarios/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/externo/volumen_exportacion_gas_natural_contrato__millones_metros_cubicos_diarios/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

34 categorías.

- Exportación a la Argentina:
  - Contrato Compra y Venta YPFB-YPF
  - Punto de Entrega Bermejo
  - Contrato YPFB-ENARSA(1). Entrega Yacuiba
  - Contrato YPFB-ENARSA(1). Entrega Madrejones
  - Contrato YPFB-ENARSA(1). Entrega GIJA
  - MGAS COMERCIALIZADORA DE GAS NATURAL LTDA
  - TRAFIGURA PTE LIMITED
  - GAS MERIDIONAL S.A.
- Exportación al Brasil (2):
  - Contrato Compra y Venta GSA
  - Contrato Compra y Venta BG-COMGAS
  - Contrato Compra y Venta Entrega CUIABA
  - Contrato Compra y Venta MTGAS
  - Contrato PETROBRAS
  - Contrato AMBAR
  - Contrato TRADENER
  - Contrato DELTA
  - GSA
  - MTGAS
  - PETROBRAS
  - AMBAR
  - TRADENER
  - DELTA
  - Mercurio
  - BRIDGE
  - MTX
  - TRAFIGURA
  - J&F S.A
  - MGAS COMERCIALIZADORA DE GAS NATURAL LTDA
  - YPFB ENERGIA DO BRASIL LTDA.
  - ENEVA S.A.
  - EDGE COMERCIALIZAÇÃO S.A.
- Total

## De dónde viene

Cuadro `c01020212` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020212.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Yacimientos Petrolíferos Fiscales Bolivianos (YPFB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
