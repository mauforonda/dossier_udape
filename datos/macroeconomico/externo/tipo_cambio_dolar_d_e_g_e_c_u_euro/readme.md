# Tipo de cambio del dólar por d.e.g. y e.c.u./euro

## Qué es

Datos mensuales de 1990 a 2025, en dólares por unidad monetaria. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, mensual |
| Unidad | Dólares por unidad monetaria |
| Territorio más detallado | nacional |
| Filas | 1872 |
| Tema | macroeconómico / externo / tipo de cambio |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (dólares por unidad monetaria). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Definiciones y notas generales

- D.E.G: Derecho Especial de Giro.
- E.C.U: European Currency Unit, que a partir de 1999 se convierte en Euro; es la moneda de uso legal y obligatorio en los países de la Unión Monetaria Europea.
- Nota: Los datos en negrilla para cada año representan el promedio de las cotizaciones a fin de mes y de las cotizaciones promedio de cada mes, según sea la columna.
- D.E.G.: Derecho Especial de Giro.
- E.C.U.: European Currency Unit, que a partir de 1999 se convierte en Euro; es la moneda de uso legal y obligatorio en los países de la Unión Monetaria Europea.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «FIN DE PERIODO» (TIPO DE CAMBIO DEL DÓLAR POR D.E.G. y E.C.U./EURO):

```sql
select anio, mes, valor
from 'datos/macroeconomico/externo/tipo_cambio_dolar_d_e_g_e_c_u_euro/datos.parquet'
where seccion = 'TIPO DE CAMBIO DEL DÓLAR POR D.E.G. y E.C.U./EURO'
  and medida = 'D. E. G. > FIN DE PERIODO'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2013, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/externo/tipo_cambio_dolar_d_e_g_e_c_u_euro/datos.parquet'
where seccion = 'TIPO DE CAMBIO DEL DÓLAR POR D.E.G. y E.C.U./EURO'
  and es_agregado = false
  and medida is not null
  and anio = 2013
  and mes = 12
order by valor desc;
```

## Categorías

### `seccion`

- TIPO DE CAMBIO DEL DÓLAR POR D.E.G. y E.C.U./EURO
- TIPO DE CAMBIO DEL DÓLAR POR D.E.G. y EURO

### `medida`

- D. E. G. > FIN DE PERIODO
- D. E. G. > PROM. DEL PERIODO
- E. C. U. > FIN DE PERIODO
- E. C. U. > PROM. DEL PERIODO
- E. C. U./EURO > FIN DE PERIODO
- E. C. U./EURO > PROM. DEL PERIODO
- EURO > FIN DE PERIODO
- EURO > PROM. DEL PERIODO

## De dónde viene

Cuadro `c01020106` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020106.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Fondo Monetario Internacional (FMI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
