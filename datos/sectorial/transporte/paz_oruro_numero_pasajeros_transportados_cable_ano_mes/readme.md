# La Paz - Oruro: número de pasajeros transportados por cable, por año según mes

## Qué es

Datos mensuales de 2014 a 2025, en número de personas, por ciudad.

|  |  |
| --- | --- |
| Periodo | 2014–2025, mensual |
| Unidad | En número de personas |
| Territorio más detallado | ciudad |
| Filas | 260 |
| Tema | sectorial / transporte / actividad transporte |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `ciudad` | string | Ciudad a la que se refieren los datos (figura en el título del cuadro). |
| `valor` | integer | Valor publicado (en número de personas). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `mes`, `ciudad`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «La Paz» (LA PAZ: NÚMERO DE PASAJEROS TRANSPORTADOS POR CABLE, POR AÑO…):

```sql
select anio, mes, valor
from 'datos/sectorial/transporte/paz_oruro_numero_pasajeros_transportados_cable_ano_mes/datos.parquet'
where seccion = 'LA PAZ: NÚMERO DE PASAJEROS TRANSPORTADOS POR CABLE, POR AÑO SEGÚN MES'
  and ciudad = 'La Paz'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

## Categorías

### `seccion`

- LA PAZ: NÚMERO DE PASAJEROS TRANSPORTADOS POR CABLE, POR AÑO SEGÚN MES
- ORURO: NÚMERO DE PASAJEROS TRANSPORTADOS POR CABLE, POR AÑO SEGÚN MES

## De dónde viene

Cuadro `c02070108` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02070108.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Empresa Estatal de Transporte por Cable "Mi Teleférico".

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
