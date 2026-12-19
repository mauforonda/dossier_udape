# Universidades - coparticipación tributaria

## Qué es

Datos anuales de 1994 a 2025, en millones de bolivianos. Las categorías del cuadro están en `entidad`.

|  |  |
| --- | --- |
| Periodo | 1994–2025, anual |
| Unidad | En millones de bolivianos |
| Territorio más detallado | nacional |
| Filas | 2304 |
| Tema | macroeconómico / fiscal / coparticipación tributaria |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `entidad` | string | Entidad de la fila. |
| `entidad_ruta` | string | Ruta completa de `entidad` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en millones de bolivianos). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `entidad`, `entidad_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `entidad_ruta` para filtrar sin ambigüedad cuando `entidad` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Advertencias

- En 2012 y 2013 la fuente publica el total de algunas universidades (Mayor de San Andrés, Pública de El Alto, Mayor de San Simón, San Francisco Xavier) con todo su detalle en 0,0. Use el total de la universidad para esos años.
- En «UNIVERSIDAD MAYOR SAN FRANCISCO XAVIER» el valor publicado difiere de la suma de su detalle en: 2013.
- En «UNIVERSIDAD MAYOR DE SAN ANDRÉS» el valor publicado difiere de la suma de su detalle en: 2012, 2013.
- En «UNIVERSIDAD PÚBLICA DE EL ALTO» el valor publicado difiere de la suma de su detalle en: 2012, 2013.
- En «UNIVERSIDAD MAYOR SAN SIMÓN» el valor publicado difiere de la suma de su detalle en: 2013.
- En «UNIVERSIDAD TÉCNICA DE ORURO» el valor publicado difiere de la suma de su detalle en: 2013.
- En «UNIVERSIDAD AUTÓNOMA TOMAS FRIAS» el valor publicado difiere de la suma de su detalle en: 2013.
- En «UNIVERSIDAD JUAN MISAEL SARACHO» el valor publicado difiere de la suma de su detalle en: 2013.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Los datos corresponden a julio-diciembre.

### Definiciones y notas generales

- n.d.: no disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL UNIVERSIDADES»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/universidades_coparticipacion_tributaria/datos.parquet'
where entidad_ruta = 'TOTAL UNIVERSIDADES'
  and es_agregado = true
order by anio;
```

Comparar por `entidad_ruta` en 2025:

```sql
select entidad_ruta, valor
from 'datos/macroeconomico/fiscal/universidades_coparticipacion_tributaria/datos.parquet'
where not es_agregado
  and entidad_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `entidad_ruta`:

```sql
select distinct entidad_ruta, nivel
from 'datos/macroeconomico/fiscal/universidades_coparticipacion_tributaria/datos.parquet'
order by 1;
```

## Categorías

### `entidad` y su jerarquía (`entidad_ruta`)

72 categorías.

- UNIVERSIDAD MAYOR SAN FRANCISCO XAVIER
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB
- UNIVERSIDAD MAYOR DE SAN ANDRÉS
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB
- UNIVERSIDAD PÚBLICA DE EL ALTO
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB
- UNIVERSIDAD MAYOR SAN SIMÓN
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB
- UNIVERSIDAD TÉCNICA DE ORURO
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB
- UNIVERSIDAD AUTÓNOMA TOMAS FRIAS
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB
- UNIVERSIDAD JUAN MISAEL SARACHO
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB
- UNIVERSIDAD GABRIEL RENE MORENO
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB
- UNIVERSIDAD TÉCNICA DEL BENI
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB
- UNIVERSIDAD DE PANDO
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB
- UNIVERSIDAD NACIONAL SIGLO XX
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB
- TOTAL UNIVERSIDADES
  - a) Transferencias
    - . Líquido remitido
    - . Comisiones bancarias
    - - IVA IT YPFB de la gestión
  - b) Deuda por IVA-IT YPFB

## De dónde viene

Cuadro `c01030803` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030803.htm). Actualizado en la fuente el 2026-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Economía y Finanzas Públicas (MEFP)

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
