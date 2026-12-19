# Distribución de las recaudaciones del SIP gestora pública de la seguridad social de largo plazo

## Qué es

Datos mensuales de 1997 a 2025, en miles de bolivianos. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1997–2025, mensual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Filas | 3744 |
| Tema | macroeconómico / financiero / pensiones - sistema integral de pensiones |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `seccion` | string | Sección de la hoja a la que pertenece la fila. Filtre por una sección en cada consulta. |
| `anio` | integer | Año (gestión). |
| `mes` | integer | Mes (1 = enero, 12 = diciembre). Nulo: la fila no es de un mes en particular. |
| `periodo` | string | Periodo tal como lo escribe la fuente cuando no es un año, mes o trimestre simple. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado (en miles de bolivianos). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `seccion`, `anio`, `mes`, `periodo`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Una fila con `mes` nulo es el valor del año (total, promedio o cierre, según el cuadro).

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1.1) Corresponde a cuotas del fondo de MVV y de RC, RP y RL.
- (1.2) En el marco de la Ley N°065 de Pensiones de 10/12/2010, se establece el Sistema Integral de Pensiones - SIP (ex-Seguro Social Obligatorio SSO).
- (1.3) En el marco de la Ley N°065 de Pensiones de 10/12/2010, se establece el Sistema Integral de Pensiones.
- Acumulado al último día de cada mes.
- (1.5) La Recaudación mensual es el total del patrimonio generado.
- (2.1) No se pudo contar con información desagregada para la gestión 2009.
- (2.2) Corresponde a cuotas del fondo de FCC, MVV, RC, RP, RL y CBP. No se registran datos en las gestiones 2016 y 2017
- (3) No se registran datos en las gestiones 2014, 2015, 2016 y 2017.

### Definiciones y notas generales

- (n.d.) No disponible.
- La información que, precede con el título "Recaudaciones de las Administradoras de Fondos Pensiones por tipo de Seguro", contiene información de las "Recaudaciones Acreditadas en las Cuentas Individuales de los Afiliados al SSO. La diferencia que existe con la "Recaudación Global" son los Rezagos y las Cuentas por Cobrar, entre los más relevantes. A partir del último trimestre del año 2001, se publicó esta recaudación con el nombre de "Distribución de las Recaudaciones del SSO".

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «TOTAL PATRIMONIO» (DISTRIBUCIÓN DE LAS RECAUDACIONES DEL SIP ADMINISTRADORAS DE…):

```sql
select anio, mes, periodo, valor
from 'datos/macroeconomico/financiero/distribucion_recaudaciones_sip_gestora_publica_seguridad_social_largo/datos.parquet'
where seccion = 'DISTRIBUCIÓN DE LAS RECAUDACIONES DEL SIP ADMINISTRADORAS DE FONDOS DE PENSIONES'
  and medida = 'TOTAL PATRIMONIO'
  and es_agregado = true
  and mes is not null
order by anio, mes, periodo;
```

Comparar por `medida` en 2023, mes 12:

```sql
select medida, valor
from 'datos/macroeconomico/financiero/distribucion_recaudaciones_sip_gestora_publica_seguridad_social_largo/datos.parquet'
where seccion = 'DISTRIBUCIÓN DE LAS RECAUDACIONES DEL SIP ADMINISTRADORAS DE FONDOS DE PENSIONES'
  and es_agregado = true
  and medida is not null
  and anio = 2023
  and mes = 12
  and periodo is null
order by valor desc;
```

## Categorías

### `seccion`

- DISTRIBUCIÓN DE LAS RECAUDACIONES DEL SSO POR AÑOS AFP FUTURO DE BOLIVIA
- DISTRIBUCIÓN DE LAS RECAUDACIONES DEL SIP POR AÑOS AFP FUTURO DE BOLIVIA
- DISTRIBUCIÓN DE LAS RECAUDACIONES DEL SSO POR AÑOS AFP PREVISIÓN BBVA
- DISTRIBUCIÓN DE LAS RECAUDACIONES DEL SIP POR AÑOS AFP PREVISIÓN BBVA
- DISTRIBUCIÓN DE LAS RECAUDACIONES DEL SSO POR AÑOS ADMINISTRADORAS DE FONDOS DE PENSIONES
- DISTRIBUCIÓN DE LAS RECAUDACIONES DEL SIP ADMINISTRADORAS DE FONDOS DE PENSIONES
- DISTRIBUCIÓN DE LAS RECAUDACIONES DEL SIP GESTORA PÚBLICA DE LA SEGURIDAD SOCIAL DE LARGO PLAZO

### `periodo`

86 valores. Para listarlos: `select distinct periodo from 'datos.parquet' order by 1;` (desde la carpeta del paquete).

### `medida`

- RECAUDOS EN PROCESO
- CUENTAS INDIVIDUALES
- REZAGOS
- TRASPASOS EN PROCESO
- CUOTAS DEL FCC
- CUOTAS OTROS FONDOS
- COTIZACIONES EN EXCESO
- DESCUADRATURAS MENORES
- TOTAL PATRIMONIO
- RECAUDACIÓN
- OTROS FONDOS
- COTIZACIONES EN EXCESOS

## De dónde viene

Cuadro `c01060908` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060908.htm). Actualizado en la fuente el 2026-11-18; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Fiscalización y Control de Pensiones y Seguros (APS).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
