# Conurbación Santa Cruz: inflación mensual general y por división

## Qué es

Datos mensuales de 2018 a 2025, en porcentaje, por ciudad. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2018–2025, mensual |
| Unidad | En porcentaje |
| Territorio más detallado | ciudad |
| Filas | 1248 |
| Tema | macroeconómico / precios / índice de precios al consumidor base 2016 |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `ciudad` | string | Ciudad a la que se refieren los datos (figura en el título del cuadro). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `ciudad`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Conurbación Santa Cruz incluye los municipios de Santa Cruz de la Sierra, La Guardia, Cotoca y Warnes.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ALIMENTOS Y BEBIDAS CONS.FUERA DEL HOGAR» (Conurbación Santa Cruz (1)):

```sql
select anio, mes, valor
from 'datos/macroeconomico/precios/conurbacion_santa_cruz_inflacion_mensual_general_division/datos.parquet'
where ciudad = 'Conurbación Santa Cruz (1)'
  and medida = 'ALIMENTOS Y BEBIDAS CONS.FUERA DEL HOGAR'
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/precios/conurbacion_santa_cruz_inflacion_mensual_general_division/datos.parquet'
where ciudad = 'Conurbación Santa Cruz (1)'
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- GENERAL
- ALIMENTOS Y BEBIDAS NO ALCOHÓLICAS
- BEBIDAS ALCOHÓLICAS Y TABACO
- PRENDAS DE VESTIR Y CALZADO
- VIVIENDA Y SERV. BÁSICOS
- MUEBLES, ART. Y SERV. DOMÉSTICOS
- SALUD
- TRANSPORTE
- COMUNICACIONES
- RECREACIÓN Y CULTURA
- EDUCACIÓN
- ALIMENTOS Y BEBIDAS CONS.FUERA DEL HOGAR
- BIENES Y SERV. DIVERSOS

## De dónde viene

Cuadro `c01050320` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01050320.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
