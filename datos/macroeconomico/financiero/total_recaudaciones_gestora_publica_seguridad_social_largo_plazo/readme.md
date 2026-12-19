# Total recaudaciones de la gestora pública de la seguridad social de largo plazo por departamento

## Qué es

Datos mensuales de 1997 a 2025, en miles de bolivianos, por departamento.

|  |  |
| --- | --- |
| Periodo | 1997–2025, mensual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | departamento |
| Filas | 3850 |
| Tema | macroeconómico / financiero / pensiones - sistema integral de pensiones |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `departamento` | string | Departamento de Bolivia. |
| `valor` | number | Valor publicado (en miles de bolivianos). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `mes`, `departamento`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Corresponde al 14,5% del total ganado de los afiliados.
- Corresponde al 14,5% del total ganado de los afiliados hasta octubre de 2001, a partir de ese mes la prima en RC y RP disminuyó, estableciéndose el total en 13,92%.
- (1.3) El 10 de diciembre de 2010 se aprueba la Ley Nº065 de Pensiones, fijando nuevas tasas de cotización adicionales con destino al Fondo Solidario que se reflejan a partir de los datos de la gestión 2011.
- (2) Las recaudaciones hasta octubre/97 se ajustaron registrando los aportes del sector público en el mes que se realiza la recaudación.
- (3) La discrepancia con las cifras en las gestiones 1998 y 1999 del cuadro de recaudaciones se debe a que este no incluye la comisión de las AFP, además de problemas operativos.

### Definiciones y notas generales

- Nota: A partir del mes de mayo de 2023, las Administradoras de Fondos de Pensiones dejan de administrar el Sistema Integral de Pensiones. Inicia operaciones la Gestora Pública de la Seguridad Social de Largo Plazo.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL RECAUDACIONES DE LAS AFP POR DEPARTAMENTO»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/financiero/total_recaudaciones_gestora_publica_seguridad_social_largo_plazo/datos.parquet'
where seccion = 'TOTAL RECAUDACIONES DE LAS AFP POR DEPARTAMENTO'
  and departamento is null
  and es_agregado = true
  and mes is not null
order by anio, mes;
```

Comparar por `departamento` en 2023, mes 12:

```sql
select departamento, valor
from 'datos/macroeconomico/financiero/total_recaudaciones_gestora_publica_seguridad_social_largo_plazo/datos.parquet'
where seccion = 'TOTAL RECAUDACIONES DE LAS AFP POR DEPARTAMENTO'
  and departamento is not null
  and anio = 2023
  and mes = 12
order by valor desc;
```

## Categorías

### `seccion`

- TOTAL RECAUDACIONES DE LAS AFP POR DEPARTAMENTO
- TOTAL RECAUDACIONES DE LAS AFP´s POR DEPARTAMENTO
- TOTAL RECAUDACIÓN DE LA GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO POR DEPARTAMENTO

## De dónde viene

Cuadro `c01060907` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060907.htm). Actualizado en la fuente el 2026-11-18; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Intendencia de Pensiones.
- Fuente: Autoridad de Fiscalización y Control de Pensiones y Seguros (APS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
