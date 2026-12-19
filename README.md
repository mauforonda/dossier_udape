# Dossier de estadísticas de UDAPE (Bolivia)

## Qué es

Los 705 cuadros del [Dossier de UDAPE](https://dossier.udape.gob.bo/) (Unidad de Análisis de Políticas Sociales y Económicas de Bolivia) convertidos en tablas parquet para análisis. Cubren tres áreas:

| Área | Subáreas |
| --- | --- |
| `macroeconomico` | `real` (PIB), `externo`, `fiscal`, `monetario`, `precios`, `financiero` |
| `sectorial` | `electricidad`, `hidrocarburos`, `industria`, `agropecuario_y_forestal`, `telecomunicaciones`, `turismo`, `transporte`, `minero`, `recursos_evaporiticos` |
| `social` | `demografia`, `empleo_y_salarios`, `educacion`, `salud`, `vivienda`, `pobreza_y_desigualdad`, `proteccion_social`, `justicia_y_seguridad`, `ciudadania`, `gasto_social` |

Cada cuadro es un paquete en `datos/<area>/<subarea>/<paquete>/` con tres tipos de archivo:

- `datapackage.json`: fuente única de metadatos (columnas, notas, reglas de uso, advertencias y consultas de ejemplo).
- `readme.md`: resumen del paquete generado desde `datapackage.json`.
- `datos.parquet`: una fila por valor. Los 83 cuadros con modelo tienen en su lugar una o más tablas `<tabla>.parquet`.

### Cuadros con modelo (83 cuadros)

Los estados contables y otros cuadros complejos (cuentas nacionales, balanza de pagos, deuda, operaciones fiscales, agregados monetarios, estados financieros y transferencias municipales) no forman un árbol simple de sumas: tienen saldos con signo, resultados en cadena y detalles parciales. Cada uno se extrae con un modelo YAML en `codigo/modelos/` y se publica como una o más tablas `<tabla>.parquet`.

En estas tablas, cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey` (por ejemplo, `asiento`, `sector`, `mes` o `trimestre`). Cada recurso documenta en `datapackage.json`:

- `x-variables`: nombre y tipo de cada variable (`basica`, `compuesta`, `parcial`, `indicador`).
- `x-identidades`: relaciones entre variables como fórmulas SQL (por ejemplo, `sup_def_global = ingresos_donaciones - egresos_totales`) y los periodos donde la fuente no cuadra.

## Cómo usarlo

Las consultas usan `duckdb` desde la raíz del repositorio.

### 1. Encontrar el paquete

Hay dos índices de búsqueda. Sus columnas `texto` están en minúsculas y sin tildes.

[`datos/catalogo.csv`](datos/catalogo.csv) tiene una fila por paquete (título, unidad, periodo, territorio y desglose). Busque ahí por tema:

```sql
select paquete, titulo, unidad, anio_inicial, anio_final, territorio, desglose
from 'datos/catalogo.csv'
where texto like '%mortalidad%';
```

`datos/etiquetas.parquet` lista las categorías y variables de cada paquete. Busque ahí un producto, municipio o indicador que no figure en el título:

```sql
select paquete, columna, etiqueta
from 'datos/etiquetas.parquet'
where texto like '%quinua%';
```

Para explorar por tema, empiece en [`datos/README.md`](datos/README.md). Si no encuentra el dato en la primera búsqueda, pruebe sinónimos antes de descartarlo.

### 2. Comprobar que el paquete sirve

Abra el `readme.md` del paquete. Revise la unidad, el periodo, el territorio más detallado, las categorías y las advertencias. Cuando varios paquetes cubren el mismo tema con distinta unidad, base o periodo, el nombre de la carpeta lo indica después de `__` (por ejemplo, `__miles_bs_1990` o `__variacion_pct`).

### 3. Consultar

Copie una consulta de ejemplo del `readme.md` y adáptela. Estas reglas aplican a los paquetes estándar:

| Columna | Regla |
| --- | --- |
| `valor` | En la unidad del paquete, o en la columna `unidad` si el cuadro mezcla unidades. Nulo si la fuente no da un número (`dato_faltante` indica el motivo). |
| dimensiones | Fije o agrupe todas (`medida`, `concepto`, `sexo`, etc.). Omitir una mezcla valores distintos. |
| `*_ruta`, `nivel` | Jerarquía de categorías separada por ` > `. Use la ruta para filtrar sin ambigüedad. |
| `es_agregado` | `true` en totales, subtotales, resultados y desgloses parciales («del cual»). Filtre `false` para sumar. |
| `departamento` nulo | Total nacional si `es_agregado` es `true`; partida sin departamento si es `false`. Cuando no hay filas de total, súmelas a partir de los departamentos. |
| `oculta_en_fuente` | `true` si la fila existe en el archivo pero la web no la muestra. Compruebe qué es antes de sumarla. |
| `serie` | Series con cifras distintas para los mismos periodos. Elija una. |
| `preliminar` | La fuente puede revisar la cifra. |
| `notas` | Identificadores de las notas al pie de esa fila; el texto figura en el `readme.md`. |

En los cuadros con modelo (`x-modelo`) no hay columna `es_agregado`. Use las relaciones declaradas en el `readme.md` o en `x-identidades` sobre la tabla pivotada por `variable`:

```sql
with t as (
  pivot (select anio, variable, valor
         from 'datos/macroeconomico/fiscal/operaciones_tgn__millones_bs__1990_2025/operaciones.parquet')
  on variable using first(valor)
)
select anio, sup_def_global, ingresos_donaciones - egresos_totales as calculado
from t order by anio;
```

Para inspeccionar las variables de un paquete con modelo desde SQL:

```sql
select unnest(r."x-variables", recursive := true)
from (select unnest(resources) r
      from read_json('datos/macroeconomico/fiscal/operaciones_tgn__millones_bs__1990_2025/datapackage.json'));
```

### Calidad

Los datos se extraen de hojas HTML exportadas desde Excel con formatos muy variados. La columna `revisar` de `datos/catalogo.csv` marca con `si` los paquetes con filas indistinguibles o números sin encabezado (actualmente 1 de 705). Para cifras críticas, compare con el HTML original enlazado en `sources`.

## Estructura del repositorio

| Carpeta | Contenido |
| --- | --- |
| [`datos/`](datos/README.md) | 705 paquetes publicados e índices de búsqueda. |
| `descarga/` | Respuestas de la API, HTML original de cada cuadro, `manifiesto.csv` y `cuadros.csv`. |
| [`codigo/`](codigo/README.md) | Pipeline de descarga, extracción, modelos YAML y verificación. |

## Licencia

El código y los paquetes se publican bajo [licencia MIT](LICENSE). Las cifras pertenecen a UDAPE y a las fuentes citadas en cada cuadro.
