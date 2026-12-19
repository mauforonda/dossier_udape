# Montos negociados en bolsa - reporto

## Qué es

Datos anuales de 1990 a 2025, en dólares. Las categorías del cuadro están en `instrumento`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | En dólares |
| Territorio más detallado | nacional |
| Filas | 454 |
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
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `instrumento`, `instrumento_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `instrumento_ruta` para filtrar sin ambigüedad cuando `instrumento` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Se reprocesó la información desde la gestión 2017 a la gestión 2020.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Subtotal RF»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/montos_negociados_bolsa_reporto/datos.parquet'
where instrumento_ruta = 'RUEDO > Valores de Titulación de Contenido Crediticio > Subtotal RF'
  and es_agregado = true
order by anio;
```

Comparar por `instrumento_ruta` en 2025:

```sql
select instrumento_ruta, valor
from 'datos/macroeconomico/financiero/montos_negociados_bolsa_reporto/datos.parquet'
where not es_agregado
  and instrumento_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `instrumento_ruta`:

```sql
select distinct instrumento_ruta, nivel
from 'datos/macroeconomico/financiero/montos_negociados_bolsa_reporto/datos.parquet'
order by 1;
```

## Categorías

### `instrumento` y su jerarquía (`instrumento_ruta`)

148 categorías. Se muestran 94 de 148; consulte los datos para ver el resto.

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
  - Depósitos a Plazo Fijo
    - DPF
  - Letras del Tesoro General de la Nación
    - LTS
  - Valores de Titulación de Contenido Crediticio
    - Subtotal RF
    - Total Ruedo
    - VTD
  - Cupones
    - CUP
  - Pagarés Bursátiles
    - PGB
  - Letras del Banco Central de Bolivia
    - LTB
  - Letras BCB Prepagables
    - LRS
- I. PISO DE NEGOCIACIÓN
  - COLOCACIÓN PRIMARIA ESPECIAL
    - Bonos a Largo Plazo
  - OPERACIONES DE RUEDO
    - Bonos Bancarios Bursátiles
    - Bonos Banco Central de Bolivia
    - Bonos a Largo Plazo
    - Bonos BCB Prepagables
    - Bonos del Tesoro General de la Nación
    - Bonos Verdes, Sociales y/o Sostenibles
    - Cupones de Bonos
    - Depósitos a Plazo Fijo
    - Letras Banco Central de Bolivia
    - Letras BCB Prepagables
    - Letras del Tesoro
    - Pagarés Bursátiles
    - Valores de Titulación de Contenido Crediticio
  - REPORTO SUBASTA SIMPLE
    - Bonos Bancarios Bursátiles
    - Bonos Banco Central de Bolivia
    - Bonos a Largo Plazo
    - Bonos BCB Prepagables
    - Bonos del Tesoro
    - Bonos Verdes, Sociales y/o Sostenibles
    - Depósitos a Plazo Fijo
    - Letras Banco Central de Bolivia
    - Letras del Tesoro
    - Letras BCB Prepagables
    - Pagarés Bursátiles
    - Valores de Titulación de Contenido Crediticio
  - MERCADO PRIMARIO EN RUEDO
    - Cuotas de Participación en Fondo Inv. Cerrado
- II. MERCADO ELECTRÓNICO
  - SDC REPORTO
    - Bonos Bancarios Bursátiles
    - Bonos Banco Central de Bolivia
    - Bonos a Largo Plazo
    - Bonos BCB Prepagables
    - Bonos Municipales
    - Bonos del Tesoro General de la Nación
    - Cupones de Bonos
    - Depósitos a Plazo Fijo
    - Letras Banco Central de Bolivia
    - Letras BCB Prepagables
    - Pagarés Bursátiles
    - Valores de Titulación de Contenido Crediticio
  - SDC SERIADOS
    - Bonos Bancarios Bursátiles
    - Bonos a Largo Plazo
    - Bonos del Tesoro General de la Nación
    - Cupones de Bonos
    - Depósitos a Plazo Fijo
    - Pagarés Bursátiles
    - Valores de Titulación de Contenido Crediticio
  - SDC RENTA VARIABLE
    - Acciones
    - Cuotas de Participación en Fondo Inv. Cerrado

## De dónde viene

Cuadro `c01060803` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060803.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Bolsa Boliviana de Valores (BBV). Continua….
- Fuente: Bolsa Boliviana de Valores (BBV).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
