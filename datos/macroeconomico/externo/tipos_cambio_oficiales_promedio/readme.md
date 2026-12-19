# Tipos de cambio oficiales promedio

## Qué es

Datos anuales de 1990 a 2025. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | nacional |
| Filas | 896 |
| Tema | macroeconómico / externo / tipo de cambio |
| Detalle que declara la fuente | (Unidades monetarias por dólar) (1990 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) El Euro entró en circulación desde el 1 de enero de 2002, aunque las cotizaciones irrevocables de las monedas de los países miembros se fijaron el 1 de enero de 1999.
- (2) El dólar rige desde el 1 de enero de 2000.
- (3) El Bolivar Fuerte entro en circulación a finales de 2007.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Argentina (Peso)»:

```sql
select anio, valor
from 'datos/macroeconomico/externo/tipos_cambio_oficiales_promedio/datos.parquet'
where concepto_ruta = 'PROMEDIO > Argentina (Peso)'
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/externo/tipos_cambio_oficiales_promedio/datos.parquet'
where concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/externo/tipos_cambio_oficiales_promedio/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

36 categorías.

- PROMEDIO
  - Argentina (Peso)
  - Brasil (Real)
  - Chile (Peso)
  - Colombia (Peso)
  - Ecuador (Sucre)
  - México (Peso)
  - Paraguay (Guaraní)
  - Perú (Sol)
  - Uruguay (Peso)
  - Venezuela (Bolívar)
  - Alemania (Marco)
  - Austria (Chelín)
  - Bélgica (Franco)
  - Canadá (Dólar)
  - Dinamarca (Corona)
  - España (Peseta)
  - Francia (Franco)
  - Holanda (Florín)
  - Inglaterra (Libra Esterlina)
  - Italia (Lira)
  - Noruega (Corona)
  - Suecia (Corona)
  - Suiza (Franco)
  - Australia (Dólar)
  - Japón (Yen)
  - Sudafrica (Rand)
  - Corea del Sur (Won)
  - Ecuador (Dólar)
  - Alemania (Euro)
  - Austria (Euro)
  - Bélgica (Euro)
  - España (Euro)
  - Francia (Euro)
  - Holanda (Euro)
  - Italia (Euro)

## De dónde viene

Cuadro `c01020105` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020105.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Fondo Monetario Internacional (FMI) y la Reserva Federal de los Estados Unidos de Norteamérica.
- Fuente: Fondo Monetario Internacional (FMI) n.d.: No disponible.

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
