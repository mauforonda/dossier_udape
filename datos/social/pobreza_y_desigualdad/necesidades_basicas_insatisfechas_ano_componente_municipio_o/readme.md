# Necesidades básicas insatisfechas, por año y componente, según municipio o territorio indígena originario campesino

## Qué es

Datos anuales de 2001 a 2024, en porcentaje, por departamento, provincia y municipio. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2001–2024, anual (sin datos: 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2013, 2014, 2015, 2016, 2017…) |
| Unidad | En porcentaje |
| Territorio más detallado | municipio |
| Filas | 6354 |
| Tema | social / pobreza y desigualdad / necesidades básicas insatisfechas a nivel municipal |
| Detalle que declara la fuente | (En porcentaje) (Censos 2001, 2012, 2024) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `departamento` | string | Departamento de Bolivia. |
| `provincia` | string | Provincia, con el nombre que usa la fuente. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en porcentaje). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `periodo`, `departamento`, `provincia`, `municipio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Definiciones y notas generales

- Nota: No incluye a las personas que residen en viviendas colectivas (cuarteles, hospitales y otros), las que residen habitualmente en el exterior, personas que el Día del Censo fueron empadronadas en la calle y aquellas que no proporcionaron información en alguna de las preguntas utilizadas en la metodología de medición.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Agua y Saneamiento Básico Inadecuados Servicios de Agua y…»:

```sql
select anio, periodo, valor
from 'datos/social/pobreza_y_desigualdad/necesidades_basicas_insatisfechas_ano_componente_municipio_o/datos.parquet'
where departamento is null
  and provincia is null
  and municipio is null
  and medida = 'Agua y Saneamiento Básico Inadecuados Servicios de Agua y Saneamiento'
  and es_agregado = true
order by anio, periodo;
```

Comparar por `departamento` en 2024:

```sql
select departamento, valor
from 'datos/social/pobreza_y_desigualdad/necesidades_basicas_insatisfechas_ano_componente_municipio_o/datos.parquet'
where medida = 'Agua y Saneamiento Básico Inadecuados Servicios de Agua y Saneamiento'
  and provincia is null
  and municipio is null
  and departamento is not null
  and anio = 2024
  and periodo is null
order by valor desc;
```

## Categorías

### `periodo`

- CENSO NACIONAL DE POBLACIÓN Y VIVIENDA 2001
- CENSO NACIONAL DE POBLACIÓN Y VIVIENDA 2012

### `medida`

- Vivienda > Inadecuados Materiales de la Vivienda
- Vivienda > Insuficientes Espacios en la Vivienda
- Agua y Saneamiento Básico Inadecuados Servicios de Agua y Saneamiento
- Servicio e Insumos Energéticos Inadecuados Insumos Energéticos
- Insuficiencia en Educación
- Inadecuada Atención en Salud

## De dónde viene

Cuadro `c03060802` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03060802.htm). Actualizado en la fuente el 2025-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE), Unidad de Análisis de Políticas Sociales y Económicas (UDAPE).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
