# Ventas totales de electricidad a consumidor final

## Qué es

Datos mensuales de 2004 a 2025. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2004–2025, mensual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 2256 |
| Tema | sectorial / electricidad / actividad electricidad |
| Detalle que declara la fuente | (En Megawatts Hora) (2004 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Venta de electricidad en las ciudades capitales de departamento. La Paz-El Alto, Cochabamba, Santa Cruz, Oruro, Potosí y Sucre.
- Venta de electricidad en las ciudades capitales de departamento. La Paz-El Alto, Cochabamba, Santa Cruz, Oruro, Potosí, Sucre y Beni.
- (*) ENDE DEL BENI se conecta al SIN.
- Venta de electricidad en las ciudades capitales de departamento. La Paz-El Alto, Cochabamba, Santa Cruz, Oruro, Potosí, Sucre, Trinidad y Tarija.
- (**) SETAR se conecta al SIN.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL MWh»:

```sql
select anio, mes, valor, preliminar
from 'datos/sectorial/electricidad/ventas_totales_electricidad_consumidor_final/datos.parquet'
where medida = 'TOTAL MWh'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/sectorial/electricidad/ventas_totales_electricidad_consumidor_final/datos.parquet'
where es_agregado = true
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- ELECTROPAZ MWh
- ELFEO MWh
- ELFEC MWh
- CRE MWh
- SEPSA MWh
- CESSA MWh
- TOTAL MWh
- DELAPAZ MWh
- ENDE DEL BENI MWh
- SETAR MWh
- ENDE DE ORURO MWh

## De dónde viene

Cuadro `c02010104` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02010104.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Fiscalización y Control Social de Electricidad (AE).
- Fuente: Autoridad de Fiscalización de Electricidad y Tecnología Nuclear (AETN).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
