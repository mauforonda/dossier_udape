# Notificación y resultados del tratamiento de casos de tuberculosis pulmonar y extrapulmonar (nuevos y recaidas), según departamento

## Qué es

Datos anuales de 2012 a 2025, por departamento. Las categorías del cuadro están en `medida`.

|  |  |
| --- | --- |
| Periodo | 2012–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | departamento |
| Filas | 1517 |
| Tema | social / salud / enfermedades transmisibles |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `medida` | string | Encabezado de columna del cuadro: qué mide el valor. Los niveles se separan con ' > '. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `medida`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.

### Definiciones y notas generales

- n.d.: No disponible
- En razón de que el tratamiento de la Tuberculosis dura mínimamente 6 meses, los resultados del tratamiento se miden con una gestión de retraso.
- La definición de curación fue modificada a partir de la gestión 2018, la cual señala "Paciente con TB pulmonar con bacteriología confirmada al inicio del tratamiento y que tiene baciloscopías negativas en los dos últimos meses de tratamiento y cultivo negativo al 4º mes (si se prolongó la fase intensiva deberá contar con cultivo negativo al 5º mes de tratamiento)".
- La información de resultados de tratamiento con las nuevas definiciones se empezó a captar a partir de la gestión 2018.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total» (Beni):

```sql
select anio, valor, preliminar
from 'datos/social/salud/notificacion_resultados_tratamiento_casos_tuberculosis_pulmonar/datos.parquet'
where departamento = 'Beni'
  and medida = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `departamento` en 2025:

```sql
select departamento, valor
from 'datos/social/salud/notificacion_resultados_tratamiento_casos_tuberculosis_pulmonar/datos.parquet'
where medida = 'Total'
  and departamento is not null
  and anio = 2025
order by valor desc;
```

## Categorías

### `medida`

- Notificados > Pulmonar > Diagnóstico laboratorial > Nuevos
- Notificados > Pulmonar > Diagnóstico laboratorial > Recaídas
- Notificados > Pulmonar > Diagnóstico clínico
- Notificados > Extrapulmonar > Nuevos
- Notificados > Extrapulmonar > Recaídas
- Total
- Resultados de tratamiento de casos de TB pulmonares y extrapulmonares (nuevos y recaídas) > Curado
- Resultados de tratamiento de casos de TB pulmonares y extrapulmonares (nuevos y recaídas) > Terminó el Tratamiento
- Resultados de tratamiento de casos de TB pulmonares y extrapulmonares (nuevos y recaídas) > Fallecido
- Resultados de tratamiento de casos de TB pulmonares y extrapulmonares (nuevos y recaídas) > Fracaso
- Resultados de tratamiento de casos de TB pulmonares y extrapulmonares (nuevos y recaídas) > Perdida
- Resultados de tratamiento de casos de TB pulmonares y extrapulmonares (nuevos y recaídas) > Transf. Desc

## De dónde viene

Cuadro `c03040312` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040312.htm). Actualizado en la fuente el 2026-10-01; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
