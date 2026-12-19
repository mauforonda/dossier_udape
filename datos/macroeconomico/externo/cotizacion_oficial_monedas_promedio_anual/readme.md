# Cotización oficial de monedas - promedio anual

## Qué es

Datos anuales de 1990 a 2025, en bolivianos por unidad monetaria. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 1990–2025, anual |
| Unidad | Bolivianos por unidad monetaria |
| Territorio más detallado | nacional |
| Filas | 898 |
| Tema | macroeconómico / externo / tipo de cambio |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `valor` | number | Valor publicado (bolivianos por unidad monetaria). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) El Euro entró en circulación desde el 1 de enero de 2002, aunque las cotizaciones irrevocables de las monedas de los países miembros se fijaron el 1 de enero de 1999.
- (2) El Real entró en circulación el 1 de julio de 1994.
- (3) El dólar rige desde el 1 de enero de 2000; se utiliza el tipo de cambio Bs. por dólar venta promedio del periodo.
- (4) El Bolivar Fuerte entró en circulación a principios del 2008.

### Definiciones y notas generales

- Nota: Tipos de cambio promedio de periodo.
- n.d.: No disponible.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Argentina (Peso)»:

```sql
select anio, valor
from 'datos/macroeconomico/externo/cotizacion_oficial_monedas_promedio_anual/datos.parquet'
where concepto = 'Argentina (Peso)'
order by anio;
```

Comparar por `concepto` en 2025:

```sql
select concepto, valor
from 'datos/macroeconomico/externo/cotizacion_oficial_monedas_promedio_anual/datos.parquet'
where concepto is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto`:

```sql
select distinct concepto
from 'datos/macroeconomico/externo/cotizacion_oficial_monedas_promedio_anual/datos.parquet'
order by 1;
```

## Categorías

### `concepto`

- Argentina (Peso)
- Brasil (Real)
- Chile (Peso)
- Colombia (Peso)
- Ecuador (Sucre)
- México (Peso)
- Paraguay (Guaraní)
- Perú (Sol)
- Uruguay (Peso)
- Venezuela (Bolívar Fuerte)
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

Cuadro `c01020103` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020103.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: UDAPE, elaborado con base en información del Fondo Monetario Internacional (FMI) (FMI) y el Banco Central de Bolivia (BCB).
- Fuente: Fondo Monetario Internacional (FMI) (FMI) y el Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
