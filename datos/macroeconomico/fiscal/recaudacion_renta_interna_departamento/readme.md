# Recaudación renta interna por departamento

## Qué es

Datos anuales de 1987 a 2025, en miles de bolivianos, por departamento. Las categorías del cuadro están en `concepto`, `medida`.

|  |  |
| --- | --- |
| Periodo | 1987–2025, anual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | departamento |
| Filas | 503 |
| Tema | macroeconómico / fiscal / recaudaciones renta interna |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `concepto` | string | Categoría o concepto de la fila. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (en miles de bolivianos). Nulo si la fuente no da un número. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `concepto`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- `departamento` nulo: con `es_agregado = true` es un total o promedio; con `es_agregado = false` es una partida sin departamento asignado, que forma parte de las sumas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Datos preliminares y no disponibles por departamentos.
- Incluyen recaudación en Efectivo y Valores, donde las recaudaciones en Efectivo corresponden a fecha de acreditación.
- (1) A partir del mes de junio no incluye el IRPPB de las Alcaldías Departamentales de Sucre, Potosí, Tarija y Cobija.
- (2) La dependencia de Tarija incluye el pago extraordinario por Bs. 501 millones.
- (3) Gerencia Sectorial de Hidrocarburos creada en la gestión 2006. Engloba la recaudación tributaria de mercado interno del sector hidrocarburos. Desde la gestión 2013, con Resolución Normativa de Directorio N° 10-0021-12, se suprime la Gerencia Sectorial de Hidrocarburos (GSH) y destina su recaudación por los domicilios fiscales correspondientes de cada empresa.
- (4) Las Recaudaciones Sin Dependencia corresponden a IDH e IEHD.
- (5) En la gestión 2009 se efectúa una acción de repetición en el pago por concepto de IUE de YPFB, por la cual, el SIN emitió valores CENOCREF-I (Pago Indebido) por Bs1.041,3 millones a la empresa. Posteriormente, YPFB realiza el pago concepto de IEHD por Bs436,6 millones de octubre a diciembre de 2009 y Bs605,0 millones de enero a mayo de 2010 con los mismos valores. Esta corrección estadística no se contempla en la Memoria de la Economía Boliviana de 2012.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor, preliminar
from 'datos/macroeconomico/fiscal/recaudacion_renta_interna_departamento/datos.parquet'
where departamento is null
  and concepto = 'Total'
  and medida = 'Total'
  and es_agregado = true
order by anio;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/fiscal/recaudacion_renta_interna_departamento/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- GSH
- SIN DEPENDENCIA
- IMPORTACIONES
- Total

### `medida`

- columna con nota 2
- Total

## De dónde viene

Cuadro `c01030402` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01030402.htm). Actualizado en la fuente el 2026-10-26; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado por UDAPE con datos del Servicio de Impuestos Nacionales (SIN) y Ministerio de Economía y Finanzas Públicas (MEFP).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
