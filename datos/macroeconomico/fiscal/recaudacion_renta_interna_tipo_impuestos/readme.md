# Recaudación renta interna por tipo de impuestos

## Qué es

Datos anuales de 1987 a 2025, en miles de bolivianos. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1987–2025, anual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Filas | 1053 |
| Tema | macroeconómico / fiscal / recaudaciones renta interna |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | integer | Valor publicado (en miles de bolivianos). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) A partir del mes de junio no incluye el IRPPB de las Alcaldías Departamentales de Sucre, Potosí, Tarija y Cobija.
- (2) En la gestión 2009 se efectúa una acción de repetición en el pago por concepto de IUE de YPFB, por la cual, el SIN emitió valores CENOCREF-I (Pago Indebido) por Bs1.041,3 millones a la empresa. Posteriormente, YPFB realiza el pago concepto de IEHD por Bs436,6 millones de octubre a diciembre de 2009 y Bs605,0 millones de enero a mayo de 2010 con los mismos valores. Esta corrección estadística no se contempla en la Memoria de la Economía Boliviana de 2012. Los totales se calculan tomando en cuenta solo ICE, IEHD e IVA
- El impuesto Viajes al Exterior (IVE), a partir de 1995, cambia de denominación a Impuesto Salidas al Exterior (ISAE)
- El Decreto Supremo N° 24463, de 27 de diciembre de 1996, establece un Régimen Agropecuario Unificado (RAU) para la liquidación y pago anual simplificado de los impuestos IVA, IT, IUE y RC-IVA.
- Según la Ley N° 1606 del 22 de diciembre de 1994, el IRPPB es sustituido por el Impuesto a la Propiedad de Bienes Inmuebles y de Vehículos Automotores, pasando a ser exclusivo de los Gobiernos Municipales a partir de la promulgación de la Ley de Participación Popular.
- Se recauda a partir de julio de 1995.
- (e) Se recauda a partir de junio de 2005.
- Desde 1992 se incluye Cenocren YPFB. En el 2001 se incluye el pago extraordinario por Bs.501 millones.
- A partir del año 2013 se incluye el IVME
- (*) A partir del año 2012 se incluyen los valores CENOCREF GTB. En la gestión 2009 se efectúa una acción de repetición en el pago por concepto de IUE de YPFB, por la cual, el SIN emitió valores CENOCREF-I (Pago Indebido) por Bs1.041,3 millones a la empresa. Posteriormente, YPFB realiza el pago concepto de IEHD por Bs436,6 millones de octubre a diciembre de 2009 y Bs605,0 millones de enero a mayo de 2010 con los mismos valores. Esta corrección estadística no se contempla en la Memoria de la Economía Boliviana de 2012. Los totales se calculan tomando en cuenta solo ICE, IEHD e IVA

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL IMPUESTOS LEY 843 (S/YPFB)»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/recaudacion_renta_interna_tipo_impuestos/datos.parquet'
where concepto_ruta = 'TOTAL IMPUESTOS LEY 843 (S/YPFB)'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/fiscal/recaudacion_renta_interna_tipo_impuestos/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/fiscal/recaudacion_renta_interna_tipo_impuestos/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

28 categorías.

- TOTAL IMPUESTOS LEY 843 (S/YPFB)
  - Transferencia Grat. de Bienes
  - Renta Presunta de Empresas
  - Consumo Específico (M.Int.)
  - Consumo Específico (Imp.)
  - Valor Agregado (M.Int.)
  - Valor Agregado (Imp.)
  - Reg. Complementario al IVA
  - Transacciones
  - Utilidades Mineras
  - Impuesto a las Salidas al Exterior
  - Reg. Tributario Simplificado
  - Sist. Tributario Integrado
  - Propiedad Rural
  - Regularización Impositiva
  - Renta Presunta a Propietarios de Bienes
  - Impuesto Especial a los Hidrocarburos y su Derivados
  - Impuesto Directo a los Hidrocarburos
  - Impuesto a las Utilidades de las Empresas
  - Impuesto a las Transacciones Financieras
  - Conceptos Varios
  - Impuesto al Juego/Impuesto a la Participación en Juegos
  - Impuesto a la venta de Moneda Extranjera
  - Impuesto a las Grandes Fortunas
- OTROS INGRESOS
- IVA-IT YPFB
- VALORES FISCALES
- Total

## De dónde viene

Cuadro `c01030401` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030401.htm). Actualizado en la fuente el 2026-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado por UDAPE con datos del Servicio de Impuestos Nacionales (SIN).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
