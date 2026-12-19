# Tráfico internacional de pasajeros origen/destino por empresa aérea

## Qué es

Datos anuales de 2002 a 2025, en número de personas. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2002–2025, anual |
| Unidad | En número de personas |
| Territorio más detallado | nacional |
| Filas | 648 |
| Tema | sectorial / transporte / actividad transporte |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | integer | Valor publicado (en número de personas). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/sectorial/transporte/trafico_internacional_pasajeros_origen_destino_empresa_aerea/datos.parquet'
where concepto = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/sectorial/transporte/trafico_internacional_pasajeros_origen_destino_empresa_aerea/datos.parquet'
where not es_agregado
  and concepto is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/sectorial/transporte/trafico_internacional_pasajeros_origen_destino_empresa_aerea/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Total
- AVIANCA ECUADOR
- AEROSUR
- ECOJET
- AIR COMET
- AMERICAN AIRLINES
- AEROLINEAS ARGENTINAS
- AUSTRAL
- AVIANCA
- COPA AIRLINES
- VRG LINHAS AEREAS
- SKY AIRLINES
- LAN AIRLINES
- LLOYD AEREO BOLIVIANO
- LAN PERU
- AERO CONTINENTE
- BOLIVIANA DE AVIACION
- PERUVIAN
- TAM MERCOSUR
- VARIG
- TACA PERU
- AIR EUROPA
- AMASZONAS
- AMASZONAS URUGUAY
- TAM BRASIL
- CONVIASA
- PARANAIR

## De dónde viene

Cuadro `c02070104` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c02070104.htm). Actualizado en la fuente el 2026-10-19; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Dirección General de Aeronáutica Civil (DGAC).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
