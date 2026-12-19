# Indicadores del tablero macroeconómico

## Qué es

Datos anuales de 2005 a 2020. Las categorías del cuadro están en `indicador`.

|  |  |
| --- | --- |
| Periodo | 2005–2020, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 458 |
| Tema | social / gasto social / objetivos de desarrollo sostenible |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `indicador` | string | Indicador de la fila. |
| `indicador_ruta` | string | Ruta completa de `indicador` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `indicador`, `indicador_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `indicador_ruta` para filtrar sin ambigüedad cuando `indicador` se repite en distintos grupos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) A partir del 2016 el Banco Central de Bolivia adopta los lineamientos del Sexto Manual de Balanza de Pagos y Posición de Inversión Internacional (MBP6) del FMI, para el registro de la Balanza de Pagos. La serie remitida por el BCB bajo esta nueva metodología inicia en el año 2014

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Aceite de soya ($us por TM)»:

```sql
select anio, valor
from 'datos/social/gasto_social/indicadores_tablero_macroeconomico/datos.parquet'
where indicador_ruta = 'Precios de Commodities (Exportación) > Aceite de soya ($us por TM)'
order by anio;
```

Comparar por `indicador_ruta` en 2020:

```sql
select indicador_ruta, valor
from 'datos/social/gasto_social/indicadores_tablero_macroeconomico/datos.parquet'
where indicador_ruta is not null
  and anio = 2020
order by valor desc;
```

Listar valores de `indicador_ruta`:

```sql
select distinct indicador_ruta, nivel
from 'datos/social/gasto_social/indicadores_tablero_macroeconomico/datos.parquet'
order by 1;
```

## Categorías

### `indicador` y su jerarquía (`indicador_ruta`)

35 categorías.

- Sector Externo
  - Comercio de bienes (% del PIB)
  - Balanza de cuenta corriente (% del PIB)
  - Inversión extranjera directa, flujos netos (% del PIB)
  - Reservas Internacionales en meses de importación de bienes y servicios
  - Servicio de la deuda externa pública (% exportaciones de bienes y servicios)
  - Deuda externa pública (% del PIB)
  - Tipo de cambio oficial (Bs por $us, promedio anual)
- Sector Financiero
  - Crecimiento del agregado monetario M'3 (%)
  - Ratio M'3/RIN
- Sector Fiscal
  - Recaudación de impuestos (% del PIB)
  - Resultado fiscal global (% del PIB)
- Sector Real y Precios
  - PIB (tasa de crecimiento anual, %)
  - Formación Bruta de Capital Fijo (tasa de crecimiento anual, %)
  - Consumo de los Hogares (tasa de crecimiento anual, %)
  - Consumo de gobierno (tasa de crecimiento anual, %)
  - Exportaciones de bienes y servicios (tasa de crecimiento anual, %)
  - Importaciones de bienes y servicios (tasa de crecimiento anual, %)
  - Inflación, Índice de Precios al Consumidor (variación % anual)
- Precios de Commodities (Exportación)
  - Gas Natural - Contrato a Brasil ($us por millón de BTU)
  - Gas Natural - Contrato a la Argentina ($us por millón de BTU)
  - Soya en grano ($us por TM)
  - Torta de soya ($us por TM)
  - Aceite de soya ($us por TM)
  - Zinc ($us por TM)
  - Estaño ($us por TM)
  - Plomo ($us por TM)
  - Oro ($us por onza troy)
  - Plata ($us por onza troy)
- Desempleo
  - Tasa de desocupación en el área urbana (%)

## De dónde viene

Cuadro `c03100202` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03100202.htm). Actualizado en la fuente el 2025-08-28; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP), Instituto Nacional de Estadística (INE), Banco Central de Bolivia (BCB), Servicio de Impuestos Nacionales (IN), Aduana Nacional, Yacimientos Petrolíferos Fiscales Bolivianos (YPFB) y Fondo Monetario Internacional (FMI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
