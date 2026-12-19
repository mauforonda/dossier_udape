# Número de aportantes a la seguridad social de largo plazo por mes

## Qué es

Datos mensuales de 1997 a 2025, en número (según el título). Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1997–2025, mensual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 3504 |
| Tema | macroeconómico / financiero / pensiones - sistema integral de pensiones |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Cotizante comprende al número de personas que efectivamente cotizaron en el mes del reporte.
- Aportantes comprende al número de personas que efectivamente cotizaron en el mes del reporte.
- (2) No se cuenta con información desagregada por sector público y privado desde la gestión 2012 n.d.: No disponible.

### Definiciones y notas generales

- n.d.: No disponible.
- Público: Aportantes que pertenecen únicamente al sector público.
- Privado: Aportantes que pertenecen únicamente al sector privado.
- Ambos: Aportantes que en el mismo periodo hubiesen cotizado en dos o más sectores.
- Nota: Información extraída por la APS de la base de datos de cotizantes remitida por las Administradoras de Fondos de Pensiones. No incluye aportantes militares.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «AFP FUTURO DE BOLIVIA SECTORES» (NÚMERO DE COTIZANTES EN LAS ADMINISTRADORAS DE FONDOS DE…):

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/numero_aportantes_seguridad_social_largo_plazo_mes/datos.parquet'
where seccion = 'NÚMERO DE COTIZANTES EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR MES Y SEGÚN SECTORES'
  and medida = 'AFP FUTURO DE BOLIVIA SECTORES'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2010, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/financiero/numero_aportantes_seguridad_social_largo_plazo_mes/datos.parquet'
where seccion = 'NÚMERO DE COTIZANTES EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR MES Y SEGÚN SECTORES'
  and es_agregado = true
  and medida is not null
  and anio = 2010
  and mes = 12
order by valor desc;
```

## Categorías

### `seccion`

- NÚMERO DE COTIZANTES EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR MES Y SEGÚN SECTORES
- NÚMERO DE APORTANTES A LA SEGURIDAD SOCIAL DE LARGO PLAZO POR MES Y SEGÚN SECTORES
- NÚMERO DE APORTANTES A LA SEGURIDAD SOCIAL DE LARGO PLAZO POR MES

### `medida`

- AFP FUTURO DE BOLIVIA SECTORES > Público
- AFP FUTURO DE BOLIVIA SECTORES > Privado
- AFP FUTURO DE BOLIVIA SECTORES > Otros
- AFP FUTURO DE BOLIVIA SECTORES > Indep.
- AFP FUTURO DE BOLIVIA SECTORES
- AFP PREVISIÓN BBVA SECTORES > Público
- AFP PREVISIÓN BBVA SECTORES > Privado
- AFP PREVISIÓN BBVA SECTORES > Otros
- AFP PREVISIÓN BBVA SECTORES > Indep.
- AFP PREVISIÓN BBVA SECTORES
- TOTAL REGISTRADOS SECTORES > Público
- TOTAL REGISTRADOS SECTORES > Privado
- TOTAL REGISTRADOS SECTORES > Otros
- TOTAL REGISTRADOS SECTORES > Indep.
- TOTAL REGISTRADOS SECTORES
- AFP FUTURO DE BOLIVIA > SECTORES > Público
- AFP FUTURO DE BOLIVIA > SECTORES > Privado
- AFP FUTURO DE BOLIVIA > SECTORES > Ambos
- AFP FUTURO DE BOLIVIA
- AFP PREVISIÓN BBVA > SECTORES > Público
- AFP PREVISIÓN BBVA > SECTORES > Privado
- AFP PREVISIÓN BBVA > SECTORES > Ambos
- AFP PREVISIÓN BBVA
- TOTAL REGISTRADOS > SECTORES > Público
- TOTAL REGISTRADOS > SECTORES > Privado
- TOTAL REGISTRADOS > SECTORES > Ambos
- TOTAL REGISTRADOS
- Total
- GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO

## De dónde viene

Cuadro `c01060901` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060901.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Fiscalización y Control Social de Pensiones (AP).
- Fuente: Autoridad de Fiscalización y Control de Pensiones y Seguros (APS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
