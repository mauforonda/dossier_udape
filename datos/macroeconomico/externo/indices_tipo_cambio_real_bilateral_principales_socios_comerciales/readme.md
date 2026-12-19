# Índices de tipo de cambio real bilateral con los principales socios comerciales de Bolivia

## Qué es

Datos mensuales de 1957 a 2025, en base 2005. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1957–2025, mensual |
| Unidad | Base 2005 |
| Territorio más detallado | nacional |
| Filas | 20226 |
| Tema | macroeconómico / externo / tipo de cambio |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (base 2005). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `mes`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- La unidad es relativa (porcentaje, índice, tasa, precio o promedio): no sume los valores entre filas.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

Valen para todo el cuadro o para sus columnas.

- Calculado con base en la cesta de monedas de los principales países socios comerciales de Bolivia.

### Definiciones y notas generales

- Nota: El dato en negrilla para cada año representa el promedio de los índices mensuales.
- La fórmula utilizada es la siguiente:
- Donde: ITCRM : Índice del Tipo de Cambio Real Multilateral de Bolivia.
- ITCNi = ITCN (Bs/$us) / ITCNi (moneda país i/$us) ITCR : Índice del tipo de cambio real bilateral con el socio i wit : Ponderación correspondiente al país i, de acuerdo a su participación en el comercio de Bolivia en el periodo de observación. La ponderación está definida por:
- Los principales socios comerciales son: Estados Unidos, Inglaterra, Argentina, Brasil, Japón, Alemania, Perú, Chile, Suiza, Bélgica, Holanda, Colombia, Francia, Italia, Venezuela, Canadá, México, Uruguay, Corea del Sur, China, Dinamarca, España y Suecia.
- Nota: Los datos en negrilla para cada año representan el promedio de los índices mensuales.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «ALEMANIA»:

```sql
select anio, mes, valor
from 'datos/macroeconomico/externo/indices_tipo_cambio_real_bilateral_principales_socios_comerciales/datos.parquet'
where medida = 'ALEMANIA'
  and es_agregado = false
  and mes is not null
order by anio, mes;
```

Comparar por `medida` en 2025, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/externo/indices_tipo_cambio_real_bilateral_principales_socios_comerciales/datos.parquet'
where es_agregado = false
  and medida is not null
  and anio = 2025
  and mes = 12
order by valor desc;
```

## Categorías

### `medida`

- ESTADOS UNIDOS
- INGLATERRA
- ARGENTINA
- BRASIL
- JAPÓN
- ALEMANIA
- PERÚ
- CHILE
- SUIZA
- BÉLGICA
- HOLANDA
- COLOMBIA
- FRANCIA
- ITALIA
- VENEZUELA
- CANADÁ
- MÉXICO
- URUGUAY
- COREA DEL SUR
- CHINA
- DINAMARCA
- ESPAÑA
- SUECIA

## De dónde viene

Cuadro `c01020107` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01020107.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Elaborado por UDAPE con información del International Financial Statistics (IFS) del Fondo Monetario Internacional (FMI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
