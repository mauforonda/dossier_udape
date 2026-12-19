# Número de empleadores registrados en la gestora pública de la seguridad social de largo plazo por departamento y por sectores

## Qué es

Datos anuales de 1997 a 2025, en número (según el título), por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1997–2025, anual (sin datos: 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011) |
| Unidad | Número (según el título) |
| Territorio más detallado | departamento |
| Filas | 1134 |
| Tema | macroeconómico / financiero / pensiones - sistema integral de pensiones |
| Detalle que declara la fuente | (De 1997 - septiembre de 2003 y de 2012 a 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `periodo`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas de total de la fuente que coinciden con la suma de los departamentos se retiraron: obtenga el total sumando.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Comprende a afiliados que trabajan en: Asociaciones, Instituciones de la Iglesia, Colegios Profesionales, Embajadas, Fundaciones, Hogares de niños y ancianos, Institutos, ONGs, Agencias Internacionales, Agregadurías, Consulados, Cámaras Nacionales y Departamentales, Instituciones Militares y Sindicatos.
- (2) Los años 2002 y 2003, la Intendencia de Pensiones publicó un cuadro unificado de empleadores. Por tanto, la Intendencia de Pensiones con el objeto de evitar una duplicidad de empresas, optó por mostrar un cuadro concentrando los datos de todo el período.

### Definiciones y notas generales

- Nota: Datos a fin de periodo.
- n.d.: No disponible.
- Nota: Datos a fin de período para el cuadro anual. Los datos que se presentan al 31/12/2002, son el resultado de la depuración de las bases de datos individuales de las AFP Futuro y AFP Previsión.
- Nota: A partir de la gestión 2012, la APS pública información de empleadores registrados por AFP, departamento y sector.
- Aclaración: - Existe diferencia en el número de registros entre la gestión 2013 respecto a la gestión 2012, debido a que se depuró una cantidad considerable de registros que a la mencionada fecha de depuración se encontraban inactivos (con baja en el SIN y Fundempresa).
- - La información correspondiente a la gestión 2020 y 2021 fue reprocesada por la APS.
- Nota: A partir de septiembre de 2022, en cumplimiento al Decreto Supremo N° 4585, de 15/09/2021, la Gestora Pública de la Seguridad Social de Largo Plazo inició parcialmente operaciones en cuanto a la administración de los Regímenes Contributivo y Semicontributivo del Sistema Integral de Pensiones.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «AFP FUTURO DE BOLIVIA SECTORES» (Beni):

```sql
select anio, periodo, valor
from 'datos/macroeconomico/financiero/numero_empleadores_registrados_gestora_publica_seguridad_social_largo/datos.parquet'
where seccion = 'NÚMERO DE EMPLEADORES REGISTRADOS EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR DEPARTAMENTO Y SEGÚN SECTORES'
  and departamento = 'Beni'
  and medida = 'AFP FUTURO DE BOLIVIA SECTORES'
  and es_agregado = true
order by anio, periodo;
```

Comparar por `departamento` en 2021:

```sql
select departamento, valor
from 'datos/macroeconomico/financiero/numero_empleadores_registrados_gestora_publica_seguridad_social_largo/datos.parquet'
where seccion = 'NÚMERO DE EMPLEADORES REGISTRADOS EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR DEPARTAMENTO Y SEGÚN SECTORES'
  and medida = 'AFP FUTURO DE BOLIVIA SECTORES'
  and departamento is not null
  and anio = 2021
  and periodo is null
order by valor desc;
```

## Categorías

### `seccion`

- NÚMERO DE EMPLEADORES REGISTRADOS EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR DEPARTAMENTO Y SEGÚN SECTOR
- NÚMERO DE EMPLEADORES REGISTRADOS EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES POR DEPARTAMENTO Y SEGÚN SECTORES
- NÚMERO DE EMPLEADORES REGISTRADOS EN LAS ADMINISTRADORAS DE FONDOS DE PENSIONES Y GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO POR DEPARTAMENTO Y SEGÚN SECTORES
- NÚMERO DE EMPLEADORES REGISTRADOS EN LA GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO POR DEPARTAMENTO Y SEGÚN SECTORES

### `periodo`

- DEL 01/05/1997 AL 31/12/2002
- DEL 01/05/1997 AL 30/09/2003

### `medida`

- AFP FUTURO DE BOLIVIA > SECTORES > Público
- AFP FUTURO DE BOLIVIA > SECTORES > Privado
- AFP FUTURO DE BOLIVIA > Otros
- AFP FUTURO DE BOLIVIA
- AFP PREVISIÓN BBVA > SECTORES > Público
- AFP PREVISIÓN BBVA > SECTORES > Privado
- AFP PREVISIÓN BBVA > Otros
- AFP PREVISIÓN BBVA
- SECTORES > Público
- SECTORES > Privado
- Otros
- Total
- AFP FUTURO DE BOLIVIA SECTORES > Público
- AFP FUTURO DE BOLIVIA SECTORES > Privado
- AFP FUTURO DE BOLIVIA SECTORES
- AFP PREVISIÓN BBVA SECTORES > Público
- AFP PREVISIÓN BBVA SECTORES > Privado
- AFP PREVISIÓN BBVA SECTORES
- GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO SECTORES > Público
- GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO SECTORES > Privado
- GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO SECTORES

## De dónde viene

Cuadro `c01060904` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060904.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Superintendencia de Pensiones, Valores y Seguros.
- Fuente: Autoridad de Fiscalización y Control de Pensiones y Seguros (APS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
