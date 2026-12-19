# Índice de salarios medios nominales y reales por trimestre

## Qué es

Datos anuales de 1996 a 2025. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1996–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 1110 |
| Tema | social / empleo y salarios / salarios y remuneraciones |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `serie` | string | Serie con cifras distintas para los mismos periodos (cambio de base o metodología). Elija una sola serie. serie 1: bloques de 1996-2023; serie 2: bloques de 2017-2025. |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |

- Cada fila es un valor del cuadro, identificado por: `serie`, `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Corresponde a la serie tomando como año base 1995.
- Corresponde a la serie tomando como año base 2017.

### Definiciones y notas generales

- n.d.: No disponible.
- Nota: La cobertura de información del Sector Privado corresponde a ciudades capitales del eje troncal La Paz, Cochabamba y Santa Cruz y la información del Sector Público corresponde al Gobierno Central, Prefecturas, Gobierno Municipal, Universidades e Instituciones Descentralizadas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Promedio»:

```sql
select anio, valor, preliminar
from 'datos/social/empleo_y_salarios/indice_salarios_medios_nominales_reales_trimestre/datos.parquet'
where serie = '1'
  and concepto_ruta = 'Índice de Salario Medio Nominal (1995=100) > Sector Privado > Promedio'
order by anio;
```

Comparar por `concepto_ruta` en 2023:

```sql
select concepto_ruta, valor
from 'datos/social/empleo_y_salarios/indice_salarios_medios_nominales_reales_trimestre/datos.parquet'
where serie = '1'
  and concepto_ruta is not null
  and anio = 2023
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/social/empleo_y_salarios/indice_salarios_medios_nominales_reales_trimestre/datos.parquet'
order by 1;
```

## Categorías

### `serie`

- 1
- 2

### `concepto` y su jerarquía (`concepto_ruta`)

90 categorías.

- Índice de Salario Medio Nominal (1995=100)
  - Sector Privado
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio
  - Sector Público
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio
- Índice de Salario Medio Real (en Bs de 1995)
  - Sector Privado
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio
  - Sector Público
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio
- Variación del Índice de Salario Medio Real (en porcentaje)
  - Sector Privado
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio
  - Sector Público
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio
- Variación del Índice de Salario Medio Real (en porcentaje) - respecto al periodo anterior
  - Sector Privado
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio
  - Sector Público
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio
- Índice de Salario Medio Nominal (Año de referencia 2017 base móvil)
  - Sector Privado
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio
  - Sector Público
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio
- Índice de Salario Medio Real (Año de referencia 2017 base mòvil)
  - Sector Privado
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio
  - Sector Público
    - Trimestre
      - I
      - II
      - III
      - IV
    - Promedio

## De dónde viene

Cuadro `c03020202` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03020202.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Instituto Nacional de Estadística (INE), Encuesta de Empleo, Salarios y Remuneraciones del Sector Público y Registros Administrativos del Sector Público y Privado.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
