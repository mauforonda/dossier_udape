# Precio internacional de gas licuado de petróleo

## Qué es

Datos mensuales de 1998 a 2018, en centavos de dólares por galón y dólares por barril. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1998–2018, mensual |
| Unidad | En centavos de dólares por galón y dólares por barril |
| Territorio más detallado | nacional |
| Filas | 2016 |
| Tema | sectorial / hidrocarburos / actividad hidrocarburos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en centavos de dólares por galón y dólares por barril). Nulo si la fuente no da un número. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Media mensual de las cotizaciones diarias promedio.

### Definiciones y notas generales

- $us/Bbl: Dólares por Barril.
- c$us/Gal: Centavos de Dólar por Galón.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «50%+50% $us/Bbl»:

```sql
select anio, mes, valor
from 'datos/sectorial/hidrocarburos/precio_internacional_gas_licuado_petroleo/datos.parquet'
where medida = 'GLP: 50% Propano + 50% Butano > 50%+50% $us/Bbl'
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2018, mes 12:

```sql
select medida, valor
from 'datos/sectorial/hidrocarburos/precio_internacional_gas_licuado_petroleo/datos.parquet'
where medida is not null
  and anio = 2018
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- PROPANO > Menor c$us/Gal
- PROPANO > Mayor c$us/Gal
- PROPANO > Media c$us/Gal
- BUTANO > Menor c$us/Gal
- BUTANO > Mayor c$us/Gal
- BUTANO > Media c$us/Gal
- GLP: 50% Propano + 50% Butano > 50%+50% c$us/Gal
- GLP: 50% Propano + 50% Butano > 50%+50% $us/Bbl
- PROPANO > Menor cUS$/Gal
- PROPANO > Mayor cUS$/Gal
- PROPANO > Media cUS$/Gal
- BUTANO > Menor cUS$/Gal
- BUTANO > Mayor cUS$/Gal
- BUTANO > Media cUS$/Gal
- GLP: 50% Propano + 50% Butano > 50%+50% cUS$/Gal

## De dónde viene

Cuadro `c02020110` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02020110.htm). Actualizado en la fuente el 2025-08-28; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Agencia Nacional de Hidrocarburos (ANH) en base al Platt's Oilgram Price Report.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
