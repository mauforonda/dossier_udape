# Montos negociados en bolsa - compraventa

## Qué es

Datos anuales de 1992 a 2025, en dólares. Las categorías del cuadro están en `instrumento`.

|  |  |
| --- | --- |
| Periodo | 1992–2025, anual (sin datos: 2000, 2001, 2002, 2003) |
| Unidad | En dólares |
| Territorio más detallado | nacional |
| Filas | 612 |
| Tema | macroeconómico / financiero / valores |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `instrumento` | string | Instrumento de la fila. |
| `instrumento_ruta` | string | Ruta completa de `instrumento` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (en dólares). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `instrumento`, `instrumento_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `instrumento_ruta` para filtrar sin ambigüedad cuando `instrumento` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Advertencias

- El primer bloque de la fuente tiene dos columnas rotuladas «1999» con cifras distintas (el total consolidado de la segunda empieza por 6, el de la primera es 503.302.904). El paquete guarda la primera, que es la que corresponde al rango 1992-1999 del título, y descarta la segunda. En ese bloque, 1994 y 1995 tienen cifras idénticas en la fuente.
- 17 números de la hoja no tienen encabezado de columna y no se incluyen.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total Consolidado»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/montos_negociados_bolsa_compraventa/datos.parquet'
where instrumento_ruta = 'MESA DE NEGOCIACIÓN > Pagarés > Total Consolidado'
  and es_agregado = true
order by anio;
```

Comparar por `instrumento_ruta` en 2025:

```sql
select instrumento_ruta, valor
from 'datos/macroeconomico/financiero/montos_negociados_bolsa_compraventa/datos.parquet'
where not es_agregado
  and instrumento_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `instrumento_ruta`:

```sql
select distinct instrumento_ruta, nivel
from 'datos/macroeconomico/financiero/montos_negociados_bolsa_compraventa/datos.parquet'
order by 1;
```

## Categorías

### `instrumento` y su jerarquía (`instrumento_ruta`)

160 categorías. Se muestran 93 de 160; consulte los datos para ver el resto.

- RUEDO
  - Bonos Bancarios Bursátiles
    - BBB
  - Bonos Convertibles en Acciones
    - BBC
  - Bonos del BCB
    - BCB
  - Bonos a Corto Plazo
    - BCP
  - Bonos a Largo Plazo
    - BLP
  - Bonos Municipales
    - BMS
  - Bonos del Tesoro General de la Nación
    - BTS
  - Certificados de Depósito Bancarios
    - CDB
  - Certificados de Devolución de Depósitos
    - CDD
  - Certificados de Depósitos emitidos por el BCB
    - CDS
  - Certificado de Nota de Crédito Negociable
    - CNC
  - Depósitos a Plazo Fijo
    - DPF
  - Letras del Tesoro General de la Nación
    - LTS
  - Pagarés
    - PGS
  - Valores de Titulación de Contenido Crediticio
    - Subtotal Renta Fija
    - VTD
  - Acciones
    - ACC
  - Cuotas de Participación en Fondo
    - Subtotal Renta Variable
    - Total Ruedo
    - CFC
  - Cupones
    - CUP
  - Letras del Banco Central de Bolivia
    - LTB
  - Letras BCB pre pagables
    - LRS
  - Pagarés Bursátiles
    - PGB
  - Cupones de Bonos
    - CUP
  - Cuotas de Participación en Fondo Inv. Cerrado
    - CFC
    - Subtotal Renta Variable
    - Total Ruedo
- SUBASTA DE ACCIONES NO REGISTRADAS
  - Acciones no registradas
    - ANR
    - Total Subasta
- MESA DE NEGOCIACIÓN
  - Letras de Cambio
    - LCB
  - Pagarés
    - PGS
    - Total Mesa
    - Total Consolidado
- MERCADO PRIMARIO EN RUEDO
  - Bonos Bancarios Bursátiles
    - BBB
  - Bonos a Largo Plazo
    - BLP
  - Bonos Participativos
    - BPB
  - Bonos Municipales
    - BMS
  - Pagarés Bursátiles
    - PGB
  - Valores de Titulación de Contenido Crediticio
    - VTD
  - Cuotas de Participación en Fondo Inv. Cerrado
    - CFC
- I. PISO DE NEGOCIACIÓN
  - RENTA FIJA
    - COLOCACIÓN PRIMARIA ESPECIAL
    - OPERACIONES DE RUEDO
    - MERCADO PRIMARIO EN RUEDO
- II. MERCADO ELECTRÓNICO
  - RENTA FIJA
    - SDC RENTA FIJA GENERICOS
    - SDC SERIADOS
    - SS COLOCACIÓN PRIMARIA RF
    - MESA DE NEGOCIACIÓN
  - RENTA VARIABLE
    - SDC RENTA VARIABLE
    - SS COLOCACIÓN PRIMARIA RV
    - SUBASTA DE ACCIONES

## De dónde viene

Cuadro `c01060802` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060802.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Bolsa Boliviana de Valores (BBV).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
