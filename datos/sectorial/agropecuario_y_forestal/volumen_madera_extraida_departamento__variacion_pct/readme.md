# Volumen de madera extraída, según departamento

## Qué es

Datos anuales de 1999 a 2025, en variación porcentual con relación al periodo anterior, por departamento.

|  |  |
| --- | --- |
| Periodo | 1999–2025, anual |
| Unidad | Variación porcentual con relación al periodo anterior |
| Territorio más detallado | departamento |
| Filas | 270 |
| Tema | sectorial / agropecuario y forestal / actividad agropecuario y forestal |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `valor` | number | Valor publicado (variación porcentual con relación al periodo anterior). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Definiciones y notas generales

- n.a.: No aplica.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie del total nacional:

```sql
select anio, valor, preliminar
from 'datos/sectorial/agropecuario_y_forestal/volumen_madera_extraida_departamento__variacion_pct/datos.parquet'
where departamento is null
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/sectorial/agropecuario_y_forestal/volumen_madera_extraida_departamento__variacion_pct/datos.parquet'
where departamento is not null
  and anio = 2025
order by valor desc;
```

## De dónde viene

Cuadro `c02040113` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02040113.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Fiscalización y Control Social de Bosques y Tierras (ABT) - Instituto Nacional de Estadística (INE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
