# Número de asegurados registrados en la seguridad social de largo plazo por departamento según dependencia

## Qué es

Datos anuales de 2000 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2000–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 1971 |
| Tema | macroeconómico / financiero / pensiones - sistema integral de pensiones |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1.1) Se discrimina la desagregación de sectores a partir de enero de 2000.
- En el marco de la Ley N°065 de Pensiones, de 10/12/2010, se denomina "Asegurado", anteriormente "Afiliado", a las personas incorporadas al Sistema Integral de Pensiones, que poseen una Cuenta Personal Previsional y no necesariamente se encuentran cotizando.
- Afiliados comprende a todos los que tienen una Cuenta Individual y no necesariamente se encuentran cotizando.

### Definiciones y notas generales

- Nota: Datos a fin de periodo.
- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «AFP FUTURO DE BOLIVIA TIPO DE DEPENDENCIA» (Beni):

```sql
select anio, valor
from 'datos/macroeconomico/financiero/numero_asegurados_registrados_seguridad_social_largo_plazo/datos.parquet'
where seccion = 'NÚMERO DE AFILIADOS EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR DEPARTAMENTO Y SEGÚN DEPENDENCIA'
  and departamento = 'Beni'
  and medida = 'AFP FUTURO DE BOLIVIA TIPO DE DEPENDENCIA'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2010:

```sql
select departamento, valor
from 'datos/macroeconomico/financiero/numero_asegurados_registrados_seguridad_social_largo_plazo/datos.parquet'
where seccion = 'NÚMERO DE AFILIADOS EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR DEPARTAMENTO Y SEGÚN DEPENDENCIA'
  and medida = 'AFP FUTURO DE BOLIVIA TIPO DE DEPENDENCIA'
  and departamento is not null
  and anio = 2010
order by valor desc;
```

## Categorías

### `seccion`

- NÚMERO DE AFILIADOS EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR DEPARTAMENTO Y SEGÚN DEPENDENCIA
- NÚMERO DE ASEGURADOS REGISTRADOS EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR DEPARTAMENTO Y SEGÚN DEPENDENCIA
- NÚMERO DE ASEGURADOS REGISTRADOS EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES Y GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO POR DEPARTAMENTO Y SEGÚN DEPENDENCIA
- NÚMERO DE ASEGURADOS REGISTRADOS EN LA GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO POR DEPARTAMENTO Y SEGÚN DEPENDENCIA

### `medida`

- AFP FUTURO DE BOLIVIA TIPO DE DEPENDENCIA > Dependientes
- AFP FUTURO DE BOLIVIA TIPO DE DEPENDENCIA > Independientes
- AFP FUTURO DE BOLIVIA TIPO DE DEPENDENCIA
- AFP PREVISIÓN BBVA TIPO DE DEPENDENCIA > Dependientes
- AFP PREVISIÓN BBVA TIPO DE DEPENDENCIA > Independientes
- AFP PREVISIÓN BBVA TIPO DE DEPENDENCIA
- TOTAL AFILIADOS REGISTRADOS TIPO DE DEPENDENCIA > Dependientes
- TOTAL AFILIADOS REGISTRADOS TIPO DE DEPENDENCIA > Independientes
- TOTAL AFILIADOS REGISTRADOS TIPO DE DEPENDENCIA
- TOTAL ASEGURADOS REGISTRADOS TIPO DE DEPENDENCIA > Dependientes
- TOTAL ASEGURADOS REGISTRADOS TIPO DE DEPENDENCIA > Independientes
- TOTAL ASEGURADOS REGISTRADOS TIPO DE DEPENDENCIA
- GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO TIPO DE DEPENDENCIA > Dependientes
- GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO TIPO DE DEPENDENCIA > Independientes
- GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO TIPO DE DEPENDENCIA

## De dónde viene

Cuadro `c01060902` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060902.htm). Actualizado en la fuente el 2026-10-23; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Intendencia de Pensiones.
- Fuente: Autoridad de Fiscalización y Control Social de Pensiones (AP), ex-Intendencia de Pensiones.
- Fuente: Autoridad de Fiscalización y Control de Pensiones y Seguros (APS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
