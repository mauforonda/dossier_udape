# Producción nacional de recursos evaporíticos, material catódico, celdas e hidróxido

## Qué es

Datos mensuales de 2017 a 2025. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2017–2025, mensual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 1871 |
| Tema | sectorial / recursos evaporíticos / recursos evaporíticos |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Definiciones y notas generales

- Tm: Tonelada métrica.
- LCO: Óxido de Cobalto Litio.
- LFP: Fosfato de Hierro Litio.
- LMO: Óxido Manganeso Litio.
- NMC: Óxido de Níquel Manganeso Cobalto Litio.
- Nota: Las diferencias entre los tipos de Cloruro de Potasio se basan en los niveles de concentración de los componentes del producto o sus propiedades físico químicas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «CARBONATO DE LITIO GRADO TÉCNICO (Tm)»:

```sql
select anio, mes, valor
from 'datos/sectorial/recursos_evaporiticos/produccion_nacional_recursos_evaporiticos_material_catodico_celdas_e/datos.parquet'
where medida = 'CARBONATO DE LITIO GRADO TÉCNICO (Tm)'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/sectorial/recursos_evaporiticos/produccion_nacional_recursos_evaporiticos_material_catodico_celdas_e/datos.parquet'
where es_agregado = false
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- CARBONATO DE LITIO GRADO TÉCNICO (Tm)
- CLORURO DE POTASIO (Tm)
- MATERIAL CATÓDICO > LMO Oxido de Manganeso Litio (Kg)
- MATERIAL CATÓDICO > NMC Oxido de Niquel Manganeso Cobalto Litio 622 (kg)
- MATERIAL CATÓDICO > NMC Oxido de Niquel Manganeso Cobalto Litio 111 (Kg)
- CELDAS > Celda cilíndrica LCO 18650 (Pza)
- CELDAS > Celda cilíndrica NMC 18650 (Pza)
- CELDAS > Celda cilíndrica NMC 21700 (Pza)
- CELDAS > Celda cilíndrica LCO 21700 (Pza)
- CELDAS > Celda cilíndrica LMO 21700 (Pza)
- CELDAS > Celda cilíndrica LFP21700 (Pza)
- CELDAS > Celda prismática LFP 1865130 (Pza)
- CELDAS > Celda prismática NMC 1865130 (Pza)
- CELDAS > Celda prismática LMO 1865130 (Pza)
- CELDAS > Celda prismática Pouch de LCO 478270 (Pza)
- HIDROXIDO DE LITIO MONOHIDRATADO (Kg)

## De dónde viene

Cuadro `c02090101` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02090101.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Yacimientos de Litio Bolivianos (YLB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
