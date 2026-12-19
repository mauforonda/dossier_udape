# Número de casos y prevalencia de VIH, SIDA y VIH/SIDA

## Qué es

Datos anuales de 1984 a 2025, en número (según el título). Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 1984–2025, anual |
| Unidad | Número (según el título) |
| Territorio más detallado | nacional |
| Filas | 252 |
| Tema | social / salud / enfermedades transmisibles |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | number | Valor publicado (número (según el título)). Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.

### Definiciones y notas generales

- Nota: El indicador considera las proyecciones de población de acuerdo a la Revisión 2020 (2012 al 2023) y Revisión 2025 (2024 al 2025) realizadas por el INE. El Ministerio de Salud y Deportes a través de su página web, actualizó y publicó las proyecciones de población de grupos especiales y de grupos de edad en salud para las gestiones 2024 y 2025. (https://snis.minsalud.gob.bo/poblacion).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Casos SIDA»:

```sql
select anio, valor, preliminar
from 'datos/social/salud/numero_casos_prevalencia_vih_sida_vih_sida/datos.parquet'
where medida = 'Casos SIDA'
order by anio;
```

Comparar por `medida` en 2025:

```sql
select medida, valor
from 'datos/social/salud/numero_casos_prevalencia_vih_sida_vih_sida/datos.parquet'
where medida is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- Casos VIH
- Casos SIDA
- Casos de VIH/SIDA
- Población en Riesgo
- Prevalencia de VIH > (Por millón de habitantes)
- Prevalencia de SIDA > (Por millón de habitantes)

## De dónde viene

Cuadro `c03040314` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040314.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
