# Casos ingresados a la fiscalía por delitos cometidos por niñas, niños y adolescentes, según tipo de delito

## Qué es

Datos anuales de 2020 a 2025. Las categorías del cuadro están en `delito`.

|  |  |
| --- | --- |
| Periodo | 2020–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 96 |
| Tema | social / justicia y seguridad / seguridad ciudadana |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `delito` | string | Delito de la fila. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `delito`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Definiciones y notas generales

- nd: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/social/justicia_y_seguridad/casos_ingresados_fiscalia_delitos_cometidos_ninas_ninos_adolescentes/datos.parquet'
where delito = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `delito` en 2023:

```sql
select delito, valor
from 'datos/social/justicia_y_seguridad/casos_ingresados_fiscalia_delitos_cometidos_ninas_ninos_adolescentes/datos.parquet'
where not es_agregado
  and delito is not null
  and anio = 2023
order by valor desc;
```

Listar valores de `delito`:

```sql
select distinct delito
from 'datos/social/justicia_y_seguridad/casos_ingresados_fiscalia_delitos_cometidos_ninas_ninos_adolescentes/datos.parquet'
order by 1;
```

## Categorías

### `delito`

- Total
- Abuso sexual (Art. 312)
- Allanamiento de domicilio o sus dependencias (Art. 298)
- Amenazas (Art. 293)
- Asesinato (Art. 252)
- Evasión (Art. 180)
- Homicidio (Art. 251)
- Homicidio en Accidente de Tránsito (Art. 261)
- Hurto (Art. 326)
- Lesiones graves y leves (Art. 271)
- Robo (Art.331)
- Robo agravado (Art. 332)
- Violación (Art.308)
- Violación de infante, niña, niño o adolescente (Art. 308 bis)
- Violencia familiar o doméstica (Art. 272 bis)
- Resto Delitos

## De dónde viene

Cuadro `c03080213` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03080213.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Fiscalía General del Estado (FGE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
