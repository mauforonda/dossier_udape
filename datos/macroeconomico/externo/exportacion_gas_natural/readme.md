# Exportación de gas natural

## Qué es

Datos mensuales de 1987 a 2025, en volumen MMmc y MMPC. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1987–2025, mensual |
| Unidad | Volumen en MMmc y MMPC |
| Territorio más detallado | nacional |
| Filas | 2028 |
| Tema | macroeconómico / externo / balanza comercial |
| Detalle que declara la fuente | (Volumen en MMmc y MMPC) (Precios dólares por MPC) (Valor en miles de dólares) (1987 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (volumen en MMmc y MMPC). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (*.1) El precio fue calculado como un promedio del valor del mes y las respectivas correcciones. Para Agosto de 2000 el precio original es 1,667 y el de la corrección es 1,374. Para septiembre del mismo año el valor original es 1,667 y el de la corrección es 1,553. Para junio de 2001 el valor original es 1,750 y el de la correción es 1,899.
- Precio calculado por el BCB de manera implícita. El promedio anual corresponde al promedio ponderado por el volumen en MMPC. No corresponde a información oficial de YPFB
- (**) Datos incluyen corrección de GTB de los días 19 y 20 de junio de 2002.
- (***) A partir de 2003 se considera las EXPORTACIÓNes a Argentina y Brasil.
- (****) Los precios a partir del año 2003 son el precio promedio ponderado de los contratos de exportación a Brasil y a la Argentina.

### Definiciones y notas generales

- MMmc=Millones de metros cúbicos.
- MPC=Miles de Pies Cúbicos.
- MMPC= Millones de Pies Cúbicos.
- El VOLUMEN y el valor es la suma de la cifra calculada para este mes más la corrección.
- MPC=Miles de Pies Cúbicos .
- MMPC= Millones de Pies Cúbicos .

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «PRECIO(*) ($us/MPC)»:

```sql
select anio, mes, valor, preliminar
from 'datos/macroeconomico/externo/exportacion_gas_natural/datos.parquet'
where medida = 'PRECIO(*) ($us/MPC)'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/externo/exportacion_gas_natural/datos.parquet'
where es_agregado = false
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- VOLUMEN (MMmc)
- VOLUMEN (MMPC)
- PRECIO(*) ($us/MPC)
- VALOR (Miles $us)

## De dónde viene

Cuadro `c01020209` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020209.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Yacimientos Petrolíferos Fiscales Bolivianos, Gerencia de Planificación.
- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
