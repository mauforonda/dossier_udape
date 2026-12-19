# Total montos negociados en bolsa

## Qué es

Datos anuales de 1992 a 2025, en miles de dólares. Las categorías del cuadro están en `instrumento`.

|  |  |
| --- | --- |
| Periodo | 1992–2025, anual (sin datos: 2001, 2002, 2003) |
| Unidad | En miles de dólares |
| Territorio más detallado | nacional |
| Filas | 680 |
| Tema | macroeconómico / financiero / valores |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `instrumento` | string | Instrumento de la fila. |
| `instrumento_ruta` | string | Ruta completa de `instrumento` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (en miles de dólares). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `instrumento`, `instrumento_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `instrumento_ruta` para filtrar sin ambigüedad cuando `instrumento` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total Consolidado»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/total_montos_negociados_bolsa/datos.parquet'
where instrumento_ruta = 'MESA DE NEGOCIACIÓN > Pagarés > Total Consolidado'
  and es_agregado = true
order by anio;
```

Comparar por `instrumento_ruta` en 2025:

```sql
select instrumento_ruta, valor
from 'datos/macroeconomico/financiero/total_montos_negociados_bolsa/datos.parquet'
where not es_agregado
  and instrumento_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `instrumento_ruta`:

```sql
select distinct instrumento_ruta, nivel
from 'datos/macroeconomico/financiero/total_montos_negociados_bolsa/datos.parquet'
order by 1;
```

## Categorías

### `instrumento` y su jerarquía (`instrumento_ruta`)

233 categorías. Se muestran 50 de 233; consulte los datos para ver el resto.

- RUEDO
  - Bonos Bancarios Bursátiles
  - Bonos Convertibles en Acciones
  - Bonos del BCB
  - Bonos a Corto Plazo
  - Bonos a Largo Plazo
  - Bonos Municipales
  - Bonos del Tesoro General de la Nación
  - Certificados de Depósito Bancarios
  - Certificados de Devolución de Depósitos
  - Certificados de Depósitos emitidos por el BCB
  - Certificado de Nota de Crédito Negociable
  - Depósitos a Plazo Fijo
  - Letras del Tesoro General de la Nación
  - Pagarés
  - Valores de Titulación de Contenido Crediticio
  - Acciones
  - Cuotas de Participación en Fondo
  - Cupones
  - Letras del Banco Central de Bolivia
  - Letras pre pagables
  - Pagarés Bursátiles
  - Cupones de Bonos
  - Cuotas de Participación en Fondo Inv. Cerrado
- SUBASTA DE ACCIONES NO REGISTRADAS
  - Acciones No Registradas
- MESA DE NEGOCIACIÓN
  - Letras de Cambio
  - Pagarés
- MERCADO PRIMARIO EN RUEDO
  - Bonos Bancarios Bursátiles
  - Bonos a Largo Plazo
  - Bonos Participativos
  - Bonos Municipales
  - Pagarés Bursátiles
  - Valores de Titulación de Contenido Crediticio
  - Cuotas de Participación en Fondo Inv. Cerrado
- I. PISO DE NEGOCIACIÓN
  - COLOCACION PRIMARIA ESPECIAL
  - OPERACIONES DE RUEDO
  - REPORTO SUBASTA SIMPLE
- Renta Variable
  - MERCADO PRIMARIO EN RUEDO
- II. MERCADO ELECTRÓNICO
  - SDC RENTA FIJA GENERICOS
  - SDC REPORTO
  - SDC SERIADOS
  - SS COLOCACIÓN PRIMARIA RF
  - SS MESA DE NEGOCIACIÓN
  - SDC RENTA VARIABLE

## De dónde viene

Cuadro `c01060801` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060801.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Bolsa Boliviana de Valores (BBV).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
