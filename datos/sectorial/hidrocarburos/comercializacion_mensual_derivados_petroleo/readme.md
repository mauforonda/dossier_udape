# Comercialización mensual de derivados de petróleo

## Qué es

Datos mensuales de 1997 a 2025, en metros cúbicos; en MPC. Las categorías del cuadro están en `producto`.

|  |  |
| --- | --- |
| Periodo | 1997–2025, mensual |
| Unidad | En metros cúbicos; En MPC |
| Territorio más detallado | nacional |
| Filas | 2574 |
| Tema | sectorial / hidrocarburos / actividad hidrocarburos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `producto` | string | producto |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `unidad` | string | Unidad del valor de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `producto`, `anio`, `mes`, `unidad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- El cuadro mezcla unidades: filtre por `unidad` antes de comparar o sumar.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Incluye Gasolina Especial, Gasolina Especial+, Super Etanol 92, Gasolina 91, Gasolina Premium, Gasolina Premium+ y Gasolina Ultra Premium 100.
- Incluye Diesel Oil, Diesel+, Diesel ULS, Diesel ULS+ y desde 2017 Gas Oil.
- Solo considera la comercializacion en el mercado interno.
- Se contabiliza las categorías: Industrial, GNV, Comercial y Doméstico.
- (**) Solamente se comercializó Gasolina 91 en las gestiones 2017 y 2018.
- (***) A partir de noviembre 2018, se incluye la gasolina Super Etanol 92.
- (****) A partir de mayo 2019, se incluye la Gasolina Especial+.

### Definiciones y notas generales

- (*****) A partir de enero 2024, se incluye la Gasolina Premium+ y desde septiembre 2024, se incluye Gasolina Ultra Premium 100.
- MPC: Miles de Pies Cúbicos.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie temporal:

```sql
select anio, mes, valor, preliminar
from 'datos/sectorial/hidrocarburos/comercializacion_mensual_derivados_petroleo/datos.parquet'
where producto = 'DIÉSEL OIL'
  and unidad = 'En metros cúbicos'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

## Categorías

### `producto`

- GASOLINAS AUTOMOTRICES
- DIÉSEL OIL
- JET FUEL
- GASOLINA DE AVIACIÓN
- GAS LICUADO DE PETRÓLEO - GLP
- KEROSENE
- GAS NATURAL EN MPC

### `unidad`

- En metros cúbicos
- En MPC

## De dónde viene

Cuadro `c02020104` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02020104.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Yacimientos Petrolíferos Fiscales Bolivianos (YPFB) hasta 2016. Instituto Nacional de Estadistica (INE) desde 2017.
- Fuente: Ministerio de Hidrocarburos y Energías (MHE) hasta 2016. Instituto Nacional de Estadistica (INE) desde 2017.
- Fuente 1997 a 2000: Instituto Nacional de Estadistica (INE).
- Fuente: Ministerio de Hidrocarburos y Energías (MHE) desde 2001 hasta 2016. Instituto Nacional de Estadistica (INE) desde 2017.
- Fuente 1997 a 2009 y desde 2017 : Instituto Nacional de Estadistica (INE).
- Fuente: Ministerio de Hidrocarburos y Energías (MHE) desde 2010 hasta 2016.
- Fuente: Instituto Nacional de Estadisticas (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
