# Tasas de interés anuales pasivas del sistema bancario

## Qué es

Datos mensuales de 1994 a 2025, en promedios mensuales; En porcentaje. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1994–2025, mensual |
| Unidad | Promedios mensuales; En porcentaje |
| Territorio más detallado | nacional |
| Filas | 9829 |
| Tema | macroeconómico / monetario / tasas de interés |
| Detalle que declara la fuente | (Promedios mensuales) (En porcentaje) (1994 - 2025) |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (promedios mensuales; En porcentaje). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Tasas negociadas, según información proporcionada por los bancos del sistema.
- (2) Incluye recargos y comisiones con anualización mediante fórmulas de interés compuesto.
- (3) Información clasificada por plazos, disponible a partir del 21 de marzo de 1994.

### Definiciones y notas generales

- s.m.: Sin movimiento.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «EFECTIVA»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/monetario/tasas_interes_anuales_pasivas_sistema_bancario/datos.parquet'
where medida = 'DEPÓSITOS A PLAZO FIJO > MONEDA EXTRANJERA (M.E.) > EFECTIVA'
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/monetario/tasas_interes_anuales_pasivas_sistema_bancario/datos.parquet'
where medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL (M.N.) > NOMINALES (PLAZOS EN DÍAS) > 1-30
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL (M.N.) > NOMINALES (PLAZOS EN DÍAS) > 31-60
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL (M.N.) > NOMINALES (PLAZOS EN DÍAS) > 61-90
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL (M.N.) > NOMINALES (PLAZOS EN DÍAS) > 91-180
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL (M.N.) > NOMINALES (PLAZOS EN DÍAS) > 181-360
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL (M.N.) > NOMINALES (PLAZOS EN DÍAS) > 361-más
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL (M.N.) > EFECTIVA
- DEPÓSITOS A PLAZO FIJO > MONEDA EXTRANJERA (M.E.) > NOMINALES (PLAZOS EN DÍAS) > 1-30
- DEPÓSITOS A PLAZO FIJO > MONEDA EXTRANJERA (M.E.) > NOMINALES (PLAZOS EN DÍAS) > 31-60
- DEPÓSITOS A PLAZO FIJO > MONEDA EXTRANJERA (M.E.) > NOMINALES (PLAZOS EN DÍAS) > 61-90
- DEPÓSITOS A PLAZO FIJO > MONEDA EXTRANJERA (M.E.) > NOMINALES (PLAZOS EN DÍAS) > 91-180
- DEPÓSITOS A PLAZO FIJO > MONEDA EXTRANJERA (M.E.) > NOMINALES (PLAZOS EN DÍAS) > 181-360
- DEPÓSITOS A PLAZO FIJO > MONEDA EXTRANJERA (M.E.) > NOMINALES (PLAZOS EN DÍAS) > 361-720
- DEPÓSITOS A PLAZO FIJO > MONEDA EXTRANJERA (M.E.) > NOMINALES (PLAZOS EN DÍAS) > 721-1080
- DEPÓSITOS A PLAZO FIJO > MONEDA EXTRANJERA (M.E.) > EFECTIVA
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL CON MANTENIMIENTO DE VALOR (CMV) > NOMINALES (PLAZOS EN DÍAS) > 1-30
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL CON MANTENIMIENTO DE VALOR (CMV) > NOMINALES (PLAZOS EN DÍAS) > 31-60
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL CON MANTENIMIENTO DE VALOR (CMV) > NOMINALES (PLAZOS EN DÍAS) > 61-90
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL CON MANTENIMIENTO DE VALOR (CMV) > NOMINALES (PLAZOS EN DÍAS) > 91-180
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL CON MANTENIMIENTO DE VALOR (CMV) > NOMINALES (PLAZOS EN DÍAS) > 181-360
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL CON MANTENIMIENTO DE VALOR (CMV) > NOMINALES (PLAZOS EN DÍAS) > 361-720
- DEPÓSITOS A PLAZO FIJO > MONEDA NACIONAL CON MANTENIMIENTO DE VALOR (CMV) > EFECTIVA
- CAJA DE AHORRO > MONEDA > NOMINAL
- CAJA DE AHORRO > MONEDA > EFECTIVA
- CAJA DE AHORRO > MONEDA EXTRANJERA NOMINAL
- EFECTIVA
- MONEDA NACIONAL INDEXADA A LA UNIDAD DE FOMENTO A LA VIVIENDA (UFV) > NOMINALES (PLAZOS EN DÍAS) > 31-60
- MONEDA NACIONAL INDEXADA A LA UNIDAD DE FOMENTO A LA VIVIENDA (UFV) > NOMINALES (PLAZOS EN DÍAS) > 91-180
- MONEDA NACIONAL INDEXADA A LA UNIDAD DE FOMENTO A LA VIVIENDA (UFV) > EFECTIVA
- MONEDA NACIONAL INDEXADA A LA UNIDAD DE FOMENTO A LA VIVIENDA (UFV) > NOMINALES (PLAZOS EN DÍAS) > 1-30
- MONEDA NACIONAL INDEXADA A LA UNIDAD DE FOMENTO A LA VIVIENDA (UFV) > NOMINALES (PLAZOS EN DÍAS) > 61-90
- MONEDA NACIONAL INDEXADA A LA UNIDAD DE FOMENTO A LA VIVIENDA (UFV) > NOMINALES (PLAZOS EN DÍAS) > 181-360
- MONEDA NACIONAL INDEXADA A LA UNIDAD DE FOMENTO A LA VIVIENDA (UFV) > NOMINALES (PLAZOS EN DÍAS) > 361-720
- CAJA DE AHORRO > MONEDA EXTRANJERA > NOMINAL
- MONEDA EXTRANJERA > EFECTIVA

## De dónde viene

Cuadro `c01040202` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01040202.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Banco Central de Bolivia (BCB).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
