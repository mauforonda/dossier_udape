# Pretensión salarial (promedio mensual) de la oferta laboral registrada en el ministerio de trabajo, empleo y previsión social, según sexo y grupo ocupacional por trimestre

## Qué es

Datos trimestrales de 2006 a 2025, en pROMEDIO MENSUAL; En bolivianos corrientes, por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2006–2025, trimestral |
| Unidad | PROMEDIO MENSUAL; En bolivianos corrientes |
| Territorio más detallado | nacional |
| Filas | 2745 |
| Tema | social / empleo y salarios / trabajo empleo y previsión social |
| Detalle que declara la fuente | (En bolivianos corrientes) (2006 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (pROMEDIO MENSUAL; En bolivianos corrientes). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `trimestre`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.
- Una fila con `trimestre` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Empleados de oficina»:

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/pretension_salarial_promedio_mensual_oferta_laboral_registrada/datos.parquet'
where sexo is null
  and concepto = 'Empleados de oficina'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/empleo_y_salarios/pretension_salarial_promedio_mensual_oferta_laboral_registrada/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Directivos de la administración pública y empresas
- Profesionales científicos e intelectuales
- Técnicos y profesionales de apoyo
- Empleados de oficina
- Trabajadores de los servicios y vendedores del comercio
- Productores y trabajadores en la agricultura, pecuaria, agropecuaria y pesca
- Trabajadores de la industria extractiva, construcción, industria manufacturera y otros oficios
- Operadores de instalaciones y maquinarias
- Trabajadores no calificados
- Total

## De dónde viene

Cuadro `c03020404` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020404.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Trabajo, Empleo y Previsión Social (MTEPS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
