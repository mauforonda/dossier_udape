# Vacuna pentavalente 3ra. dosis aplicadas a menores de 1 año, según municipio y autonomía indígena originario campesina

## Qué es

Datos anuales de 2007 a 2025, por departamento, provincia y municipio.

|  |  |
| --- | --- |
| Periodo | 2007–2025, anual |
| Unidad | No declarada por la fuente; vea el título |
| Territorio más detallado | municipio |
| Filas | 6536 |
| Tema | social / salud / enfermedades transmisibles |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `departamento` | string | Departamento de Bolivia. |
| `provincia` | string | Provincia, con el nombre que usa la fuente. |
| `municipio` | string | Municipio o autonomía indígena, con el nombre que usa la fuente. |
| `valor` | integer | Valor publicado. Nulo si la fuente no da un número. |
| `dato_faltante` | string | Por qué no hay número (según el símbolo de la fuente). Nulo cuando hay valor. |
| `preliminar` | boolean | Verdadero si la fuente marca el dato como preliminar y puede revisarlo. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `departamento`, `provincia`, `municipio`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Para sumar, filtre `es_agregado = false`.
- Las filas con `departamento` nulo son del ámbito nacional (total o promedio publicado por la fuente); no las sume con las de los departamentos.
- No hay filas de total departamental: se obtienen sumando los municipios.

### Advertencias

- Algunos totales nacionales no coinciden con la suma de los departamentos; esos se conservan como filas con `departamento` nulo.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- (1) Territorio Indígena Originario Campesino - TIOC.

### Definiciones y notas generales

- El indicador considera las proyecciones de población de grupos especiales (Mujeres en edad fértil, embarazos, abortos, partos y nacimientos) y de grupos de edad en salud, de acuerdo a la Revisión 2020 (2012 al 2023) y Revisión 2025 (2024 al 2025), realizadas por el INE. El Ministerio de Salud y Deportes a través de su página web, actualizó y publicó las proyecciones de población de grupos especiales y de grupos de edad en salud para las gestiones 2024 y 2025. (https://snis.minsalud.gob.bo/poblacion)
- La Pentavalente es una vacuna combinada que protege a las niñas y niños menores de 1 año de cinco enfermedades:
- • Tosferina: enfermedad grave en las vías respiratorias y muy contagiosas;
- • Difteria: infección grave producida por una bacteria que afecta a la nariz y la garganta;
- • Tétanos: enfermedad bacteriana que afecta al sistema nervioso central y entra en el organismo por heridas o cortes en el cuerpo;
- • Haemophilus influenzae del tipo B: esta bacteria ocasiona diferentes enfermedades, desde problemas cutáneos hasta infecciones graves como meninguitis;
- • Hepaptitis B: infección vírica que afecta al hígado y se transmite por fluidos corporales o por la sangre de personas infectadas.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie del total nacional:

```sql
select anio, valor, preliminar
from 'datos/social/salud/vacuna_pentavalente_3ra_dosis_aplicadas_menores_1_ano_municipio/datos.parquet'
where departamento is null
  and provincia is null
  and municipio is null
  and es_agregado = true
order by anio;
```

Total por departamento en 2025 (suma de municipios):

```sql
select departamento, sum(valor) as valor
from 'datos/social/salud/vacuna_pentavalente_3ra_dosis_aplicadas_menores_1_ano_municipio/datos.parquet'
where municipio is not null
  and anio = 2025
group by departamento
order by valor desc;
```

## De dónde viene

Cuadro `c03040301` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03040301.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Ministerio de Salud y Deportes (MSyD).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
