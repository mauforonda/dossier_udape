# Número de aportantes a la seguridad social de largo plazo por mes y dependencia

## Qué es

Datos mensuales de 1997 a 2025, en número (según el título). Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1997–2025, mensual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 3168 |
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

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Cotizante comprende al número de personas que efectivamente cotizaron en el mes del reporte.
- Aportantes comprende al número de personas que efectivamente cotizaron en el mes del reporte.

### Definiciones y notas generales

- Dependientes: Aportantes que cotizan únicamente como dependientes.
- Independientes: Aportantes que cotizan únicamente como independientes.
- Ambos: Aportantes que en el mismo periodo hubiesen cotizado como dependientes e independientes.
- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «AFP FUTURO DE BOLIVIA TIPO DE DEPENDENCIA» (NÚMERO DE COTIZANTES EN LAS ADMINISTRADORAS DE FONDOS DE…):

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/numero_aportantes_seguridad_social_largo_plazo_mes_dependencia/datos.parquet'
where seccion = 'NÚMERO DE COTIZANTES EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR MES Y SEGÚN DEPENDENCIA'
  and medida = 'AFP FUTURO DE BOLIVIA TIPO DE DEPENDENCIA'
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2010, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/financiero/numero_aportantes_seguridad_social_largo_plazo_mes_dependencia/datos.parquet'
where seccion = 'NÚMERO DE COTIZANTES EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR MES Y SEGÚN DEPENDENCIA'
  and es_agregado = true
  and medida is not null
  and anio = 2010
  and mes = 12
order by valor desc;
```

## Categorías

### `seccion`

- NÚMERO DE COTIZANTES EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR MES Y SEGÚN DEPENDENCIA
- NÚMERO DE APORTANTESEN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR MES Y SEGÚN DEPENDENCIA
- NÚMERO DE APORTANTES A LA SEGURIDAD SOCIAL DE LARGO PLAZO POR MES Y SEGÚN DEPENDENCIA

### `medida`

- AFP FUTURO DE BOLIVIA TIPO DE DEPENDENCIA > Dependientes
- AFP FUTURO DE BOLIVIA TIPO DE DEPENDENCIA > Independientes
- AFP FUTURO DE BOLIVIA TIPO DE DEPENDENCIA
- AFP PREVISIÓN BBVA TIPO DE DEPENDENCIA > Dependientes
- AFP PREVISIÓN BBVA TIPO DE DEPENDENCIA > Independientes
- AFP PREVISIÓN BBVA TIPO DE DEPENDENCIA
- TOTALES COTIZANTES REGISTRADOS TIPO DE DEPENDENCIA > Dependientes
- TOTALES COTIZANTES REGISTRADOS TIPO DE DEPENDENCIA > Independientes
- TOTALES COTIZANTES REGISTRADOS TIPO DE DEPENDENCIA
- AFP FUTURO DE BOLIVIA > TIPO DE DEPENDENCIA > Dependientes
- AFP FUTURO DE BOLIVIA > TIPO DE DEPENDENCIA > Independientes
- AFP FUTURO DE BOLIVIA > TIPO DE DEPENDENCIA > Ambos
- AFP FUTURO DE BOLIVIA
- AFP PREVISIÓN BBVA > TIPO DE DEPENDENCIA > Dependientes
- AFP PREVISIÓN BBVA > TIPO DE DEPENDENCIA > Independientes
- AFP PREVISIÓN BBVA > TIPO DE DEPENDENCIA > Ambos
- AFP PREVISIÓN BBVA
- TOTALES APORTANTES REGISTRADOS > TIPO DE DEPENDENCIA > Dependientes
- TOTALES APORTANTES REGISTRADOS > TIPO DE DEPENDENCIA > Independientes
- TOTALES APORTANTES REGISTRADOS > TIPO DE DEPENDENCIA > Ambos
- TOTALES APORTANTES REGISTRADOS
- TOTALES APORTANTES REGISTRADOS TIPO DE DEPENDENCIA > Dependientes
- TOTALES APORTANTES REGISTRADOS TIPO DE DEPENDENCIA > Independientes
- TOTALES APORTANTES REGISTRADOS TIPO DE DEPENDENCIA
- GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO TIPO DE DEPENDENCIA > Dependientes
- GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO TIPO DE DEPENDENCIA > Independientes
- GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO TIPO DE DEPENDENCIA

## De dónde viene

Cuadro `c01060903` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060903.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Fiscalización y Control Social de Pensiones (AP), ex-Intendencia de Pensiones.
- Fuente: Autoridad de Fiscalización y Control de Pensiones y Seguros (APS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
