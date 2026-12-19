# Obligaciones del sistema bancario

## Qué es

Datos anuales de 1997 a 2013, en miles de dólares. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1997–2013, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | nacional |
| Filas | 416 |
| Tema | macroeconómico / financiero / sistema bancario |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en miles de dólares). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Advertencias

- En «OBLIGACIONES CON EL PÚBLICO > Obligaciones con el público a la vista» el valor publicado difiere de la suma de su detalle en: 2003.
- En «OBLIGACIONES CON EL PÚBLICO > Obligaciones con el público a plazo > Depósitos a plazo fijo» el valor publicado difiere de la suma de su detalle en: 2008.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) No incluye BIN (en liquidación forzosa a partir del 12.12.9 según Resolución SB/143/97).
- (2) Contabilizados hasta el 31.12.97 en la cuenta 213.06 "Depósitos a plazo fijo por más de 360 días".
- (3) Desagregado de la cuenta "Obligaciones con el público" a partir de 1997.
- (4) Desagregado de la cuenta "Obligaciones con el público" a partir de 08.2009.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Obligaciones con el público a la vista»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/obligaciones_sistema_bancario/datos.parquet'
where concepto_ruta = 'OBLIGACIONES CON EL PÚBLICO > Obligaciones con el público a la vista'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2013:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/financiero/obligaciones_sistema_bancario/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2013
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/financiero/obligaciones_sistema_bancario/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

37 categorías.

- OBLIGACIONES CON EL PÚBLICO
  - Obligaciones con el público a la vista
    - Depósitos en cuenta corriente
    - Otras obligaciones con el público a la vista
  - Obligaciones con el público por cuentas de ahorros
    - Depósitos en caja de ahorros
    - Oblig. con participantes de planes de ahorro
    - Depósitos en caja de ahorros clausuradas por inactividad
    - Depósitos fiduciarios en caja de ahorros
  - Obligaciones con el público a plazo
    - Depósitos a plazo fijo
      - Depósitos a plazo fijo hasta 30 días
      - Depósitos a plazo fijo de 31 a 60 días
      - Depósitos a plazo fijo de 61 a 90 días
      - Depósitos a plazo fijo de 91 a 180 días
      - Depósitos a plazo fijo de 181 a 360 días
      - Depósitos a plazo fijo de 361 a 720 días
      - Depósitos a plazo fijo de 720 a 1080 días
      - Depósitos a plazo fijo mayor a 1080 días
      - Otras obligaciones con el público a plazo
  - Cargos devengados por pagar
  - Obligaciones con el público restringidas
  - Obligaciones con el público a plazo fijo con anotación en cuenta
- Depósitos en caja de ahorros clausuradas por inactividad
- Depósitos fiduciarios en caja de ahorros
- Depósitos a plazo fijo
  - Depósitos a plazo fijo hasta 30 días
  - Depósitos a plazo fijo de 31 a 60 días
  - Depósitos a plazo fijo de 61 a 90 días
  - Depósitos a plazo fijo de 91 a 180 días
  - Depósitos a plazo fijo de 181 a 360 días
  - Depósitos a plazo fijo de 361 a 720 días
  - Depósitos a plazo fijo de 720 a 1080 días
  - Depósitos a plazo fijo mayor a 1080 días
- Otras obligaciones con el público a plazo
- OBLIGACIONES CON INSTITUCIONES FISCALES
- OBLIGACIONES CON EMPRESAS CON PARTICIPACIÓN ESTATAL

## De dónde viene

Cuadro `c01060206` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060206.htm). Actualizado en la fuente el 2025-03-05; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI) ex Superintendencia de Bancos y Entidades Financieras (SBEF).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
