# Número de docentes universitarios, según universidad y sexo

## Qué es

Datos anuales de 2001 a 2024, en número (según el título), por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2001–2024, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 1080 |
| Tema | social / educación / educación superior |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- La información corresponde a las universidades adscritas al Comité Ejecutivo de la Universidad Boliviana.

### Definiciones y notas generales

- Nota: Información actualizada a julio de 2024.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Escuela Militar de Ingeniería»:

```sql
select anio, valor, preliminar
from 'datos/social/educacion/numero_docentes_universitarios_universidad_sexo/datos.parquet'
where sexo is null
  and concepto = 'Escuela Militar de Ingeniería'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/educacion/numero_docentes_universitarios_universidad_sexo/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Universidad Mayor, Real y Pontificia de San Francisco Xavier
- Universidad Mayor de San Andrés
- Universidad Mayor de San Simón
- Universidad Autónoma Gabriel René Moreno
- Universidad Autónoma Tomas Frías
- Universidad Técnica de Oruro
- Universidad Autónoma Juan Misael Saracho
- Universidad Autónoma del Beni Mcal. José Ballivián
- Universidad Nacional de Siglo XX
- Universidad Amazónica de Pando
- Universidad Pública de El Alto
- Universidad Católica de Bolivia
- Escuela Militar de Ingeniería
- Universidad Policial Mcal. Antonio José de Sucre

## De dónde viene

Cuadro `c03030507` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03030507.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Comité Ejecutivo de la Universidad Boliviana (CEUB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
