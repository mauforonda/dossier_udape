# Población desocupada cesante de 10 años o más, según sexo y situación del último empleo por trimestre en ciudades capitales

## Qué es

Datos trimestrales de 2009 a 2011, en porcentaje, por sexo. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2009–2011, trimestral |
| Unidad | En porcentaje |
| Territorio más detallado | ciudad |
| Filas | 240 |
| Tema | social / empleo y salarios / encuesta de hogares |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `trimestre` | integer | Trimestre (1 a 4). Nulo: la fila no es de un trimestre en particular. |
| `sexo` | string | Sexo: Hombres o Mujeres. |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `trimestre`, `sexo`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `sexo` nulo no distingue esa dimensión: es el total o el promedio de sus categorías.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Incluye las ciudades capitales de departamento y El Alto.

### Definiciones y notas generales

- Nota: En la Encuesta Continua de Empleo - ECE, no se cuenta con información de situación en el empleo de la población cesante.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Empleado»:

```sql
select anio, trimestre, valor
from 'datos/social/empleo_y_salarios/poblacion_desocupada_cesante_10_anos_o_mas_sexo_situacion_ultimo/datos.parquet'
where sexo is null
  and concepto = 'Empleado'
  and es_agregado = true
  and trimestre is not null
order by anio, trimestre;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/social/empleo_y_salarios/poblacion_desocupada_cesante_10_anos_o_mas_sexo_situacion_ultimo/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- Obrero
- Empleado
- Trabajador por cuenta propia
- Patrón, socio o empleador
- Trabajador familiar o aprendiz sin remuneración
- Empleado del hogar
- No sabe/No responde

## De dónde viene

Cuadro `c03020125` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020125.htm). Actualizado en la fuente el 2025-08-28; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado con datos del Instituto Nacional de Estadística (INE), Encuesta Trimestral de Empleo (ETE) 1er - 4to trimestre de 2009; 1er - 4to trimestre de 2010; 1er y 2do trimestre 2011.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
