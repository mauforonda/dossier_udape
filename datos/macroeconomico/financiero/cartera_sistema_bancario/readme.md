# Cartera del sistema bancario

## Qué es

Datos anuales de 1997 a 2013, en miles de dólares. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1997–2013, anual |
| Unidad | En miles de dólares |
| Territorio más detallado | nacional |
| Filas | 225 |
| Tema | macroeconómico / financiero / sistema bancario |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (en miles de dólares). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1.1) No incluye BIN (en liquidación forzosa a partir del 12.12.97 según Resolución SB/143/97).
- (1.2) A partir de 01.97 incluye la cuenta "Fondos entregados en administración a otras entidades financieras vigentes".
- (2.1) A partir de 01.97 incluye la cuenta "Fondos entregados en administración a otras entidades financieras vigentes".
- (2.2) A partir de 01.1997 en forma desagregada, de acuerdo con el Manual de Cuentas
- (3.1) A partir de 01.1997 en forma desagregada, de acuerdo con el Manual de Cuentas
- (3.2) A partir de 31.01.2004 se expone en cuentas separadas la cartera reprogramada y reestructurada de acuerdo a Ley N° 2495 de 4.08.2003
- (3.3) A partir de 31.01.2004 se expone en cuentas separadas la cartera reprogramada y reestructurada de acuerdo a Ley N°2495 de 4.08.2003
- (4.1) A partir de 31.01.2004 se expone en cuentas separadas la cartera reprogramada y reestructurada de acuerdo a Ley N° 2495 de 4.08.2003
- (4.2) Incluye las partidas 139.00 más 251.00.
- (5.1) Incluye las partidas 139.00 más 251.00.
- (5.2) Incluye las partidas 130.00 más 600.00 menos 251.00.
- (6.1) Incluye las partidas 130.00 más 600.00 menos 251.00.
- (6.2) Para la gestión 2011 y 2012 se presenta la adición de las cuentas 131,28 y 131,29 del balance, debido a que el reporte de ASFI no considera estos montos en recursos propios para las gestiones mencionadas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «CARTERA Y CONTINGENTE»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/cartera_sistema_bancario/datos.parquet'
where concepto_ruta = 'CARTERA Y CONTINGENTE'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2013:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/financiero/cartera_sistema_bancario/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2013
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/financiero/cartera_sistema_bancario/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

34 categorías.

- CARTERA VIGENTE TOTAL
  - Con recursos propios
  - Con recursos propios con suspensión de cobro y préstamos vivienda sin garantía hip.
  - Con recursos del BCB
  - Con recursos de entidades financieras de segundo piso
  - Con recursos de otros financiamientos internos
  - Con recursos de entidades del exterior
  - Cartera Reprogramada o Restructurada Vigente
- CARTERA Y CONTINGENTE
  - Con recursos propios
  - Con recursos del BCB
  - Con recursos de entidades financieras de segundo piso
  - Con recursos de otros financiamientos internos
  - Con recursos de entidades del exterior
  - Cartera Reprogramada o Restructurada Vigente
  - CARTERA VENCIDA
  - CARTERA EN EJECUCIÓN
  - CONTINGENTES
  - PRODUCTOS DEVENGADOS POR COBRAR CARTERA
  - (PREV. PARA CARTERA INCOBRABLE Y CONTINGENTES)
  - Cartera Vigente
    - Con recursos propios
    - Con recursos propios con suspensión de cobro y préstamos vivienda sin garantía hip.
    - Con recursos del BCB
    - Con recursos de entidades financieras de segundo piso
    - Con recursos de otros financiamientos internos
    - Con recursos de entidades del exterior
  - CARTERA VENCIDA TOTAL
  - CARTERA EN EJECUCIÓN TOTAL
- CARTERA VENCIDA
- CARTERA EN EJECUCIÓN
- CONTINGENTES
- PRODUCTOS DEVENGADOS POR COBRAR CARTERA
- (PREV. PARA CARTERA INCOBRABLE Y CONTINGENTES)

## De dónde viene

Cuadro `c01060205` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060205.htm). Actualizado en la fuente el 2025-03-05; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI) ex Superintendencia de Bancos y Entidades Financieras (SBEF).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
