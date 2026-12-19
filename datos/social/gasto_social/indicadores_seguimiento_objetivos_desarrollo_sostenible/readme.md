# Indicadores de seguimiento de los objetivos de desarrollo sostenible

## Qué es

Datos de 2011 a 2030. Cuadro contable en una tabla, con partidas y relaciones comprobadas con los valores publicados.

|  |  |
| --- | --- |
| Periodo | 2011–2030, anual |
| Unidad | No declarada por la fuente |
| Territorio más detallado | nacional |
| Tema | social / gasto social / objetivos de desarrollo sostenible |

### Tablas

- **Indicadores de seguimiento de los Objetivos de Desarrollo Sostenible** ([`indicadores.parquet`](indicadores.parquet), 2011–2030). Indicadores seleccionados por Bolivia para seguir los Objetivos de Desarrollo Sostenible: línea base, dato más reciente y meta, cada uno con su año. Algunos indicadores tienen desgloses (cultivos, sexo, razones mujer/hombre y rural/urbano).

### Notas de la fuente

- MDS: Meta de Desarrollo Sostenible.

## Cómo usarlo

- Cuadro contable: sus partidas no forman un árbol de sumas. Hay saldos con signo, resultados en cadena y detalles parciales; use las relaciones declaradas en cada tabla.
- Cada tabla tiene su propio archivo parquet. No combine tablas distintas: usan metodologías o estructuras diferentes.
- Cada fila es un valor identificado por `anio`, `variable` y las demás columnas de `primaryKey`. Fije o agrupe todas esas columnas en cada consulta.
- Para sumar o descomponer, use las relaciones de la tabla (expresiones SQL válidas sobre la tabla pivotada por `variable`, como muestran las consultas de ejemplo).
- Tipo de cada variable: «partida» no se descompone en el cuadro; «total o saldo» se obtiene de otras partidas (el paquete guarda el valor publicado); «detalle parcial» cubre solo parte de su total; «indicador» es un cociente o porcentaje y no se suma.

### Advertencias

- En «Indicadores de seguimiento de los Objetivos de Desarrollo Sostenible»: Cada indicador tiene su propia unidad, que va en su nombre. Las cifras de un mismo indicador son comparables entre sí; las de indicadores distintos, no.
- En «Indicadores de seguimiento de los Objetivos de Desarrollo Sostenible»: El año de la meta es el que indica la hoja; si no indica ninguno, es 2030.
- En «Indicadores de seguimiento de los Objetivos de Desarrollo Sostenible»: Dos celdas no son cifras y no están en el paquete: la meta del indicador 15 («<2,0») y la línea base del indicador 40 («Se encuentra en el documento»).

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «1. Proporción de la población que vive por debajo del umbral nacional de pobreza extrema» en la tabla «Indicadores de seguimiento de los Objetivos de Desarrollo Sostenible»:

```sql
select anio, desglose, referencia, valor, preliminar
from 'datos/social/gasto_social/indicadores_seguimiento_objetivos_desarrollo_sostenible/indicadores.parquet'
where variable = 'i001'
order by all;
```

## Contenido de las tablas

### Indicadores de seguimiento de los Objetivos de Desarrollo Sostenible

Archivo [`indicadores.parquet`](indicadores.parquet), con 284 valores de 2011 a 2030. Cada valor se identifica por `anio`, `variable`, `desglose`, `referencia`.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año. |
| `variable` | string | Partida del cuadro. Su nombre y tipo están en la lista de partidas (`x-variables`). |
| `desglose` | string | Desglose de la partida por `desglose`. Sus valores se listan debajo. |
| `referencia` | string | Desglose por `referencia`, que en la hoja va en las columnas. Sus valores se listan debajo. |
| `valor` | number | Valor publicado en la unidad del paquete. |
| `preliminar` | boolean | La fuente marca el año como preliminar. |

Valores de `desglose`: `total` (Total), `papa` (Papa), `maiz` (Maíz), `quinua` (Quinua), `trigo` (Trigo), `haba` (Haba), `cebolla` (Cebolla), `tomate` (Tomate), `banano` (Banano), `mujer_hombre` (Razón mujer/hombre), `rural_urbano` (Razón rural/urbano), `hombre` (Hombre), `mujer` (Mujer).

Valores de `referencia`: `dato_actual` (Dato actual), `linea_base` (Línea base), `meta_2030` (Meta al año indicado (2030 si la hoja no dice otro)).

Notas de la fuente:

- De acuerdo al Informe de Seguimiento de la Educación en el Mundo 2016. La educación al servicio de los pueblos y el planeta, de UNESCO (2017), sugiere que cuando se efectúe el seguimiento de las competencias básicas de los adultos, se debe separar la aritmética elemental de la alfabetización. Información disponible 2016 y 2019.
- Información disponible recién a partir del 2019.
- La suscripción de instrumentos internacionales, puede referirse a la firma de: Acuerdos, Convenios, Notas Revérsales, Memorándums, Protocolos y Comunicados Conjuntos que son la materialización de la voluntad de ambos Estados por estrechar sus lazos a través de compromisos específicos que permiten ejecutar las acciones establecidas en la Agenda Bilateral y los objetivos comunes.
- A marzo 2021

#### Partidas

| Nombre | Variable | Tipo | `desglose` | Notas |
| --- | --- | --- | --- | --- |
| 1. Proporción de la población que vive por debajo del umbral nacional de pobreza extrema | `i001` | indicador | Total |  |
| 2. Proporción de la población que vive por debajo del umbral nacional de pobreza moderada | `i002` | indicador | Total |  |
| 3. Porcentaje de niños menores de cinco años con desnutrición crónica | `i003` | indicador | Total |  |
| 4. Porcentaje de niños menores de cinco años con desnutrición aguda | `i004` | indicador | Total |  |
| 5. Rendimiento de los principales cultivos (kilogramos por hectárea): | `i005` | indicador | Papa, Maíz, Quinua, Trigo, Haba, Cebolla, Tomate, Banano |  |
| 6. Superficie cultivada (millones de hectáreas) | `i006` | indicador | Total |  |
| 7. Producción agrícola (millones de toneladas métricas) | `i007` | indicador | Total |  |
| 8. Cantidad total de accesiones caracterizadas fenotípicamente (miles de accesiones) | `i008` | indicador | Total |  |
| 9. Porcentaje de partos atendidos por personal calificado | `i009` | indicador | Total |  |
| 10. Tasa de Mortalidad de la Niñez (Por 1.000 nacidos vivos) | `i010` | indicador | Total |  |
| 11. Tasa de Mortalidad Infantil (Por 1.000 nacidos vivos) | `i011` | indicador | Total |  |
| 12. Tasa de Mortalidad Neonatal (Por 1.000 nacidos vivos) | `i012` | indicador | Total |  |
| 13. Incidencia de VIH/SIDA (Por mil habitantes) | `i013` | indicador | Total |  |
| 14. Tasa de Incidencia de Tuberculosis (Por 100.000 habitantes) | `i014` | indicador | Total |  |
| 15. Índice Parasitario Anual (IPA) (Por 1.000 habitantes) | `i015` | indicador | Total |  |
| 16. Prevalencia de consumo de alcohol de la población en general (Porcentaje) | `i016` | indicador | Total |  |
| 17. Porcentaje de mujeres de 15 a 49 años que usan algún método anticonceptivo moderno | `i017` | indicador | Total |  |
| 18. Tasa de Fecundidad de Adolescentes (Nacimientos por 1.000 mujeres) | `i018` | indicador | Total |  |
| 19. Tasa de embarazo en adolescentes (En Porcentaje) | `i019` | indicador | Total |  |
| 20. Densidad de recursos humanos en salud por cada 10.000 habitantes | `i020` | indicador | Total |  |
| 21. Tasa de asistencia de educación regular de 4 a 17 años | `i021` | indicador | Total |  |
| 22. Tasa de abandono escolar de 4 a 17 años | `i022` | indicador | Total |  |
| 23. Tasa de abandono del nivel inicial | `i023` | indicador | Total |  |
| 24. Tasa de participación en la enseñanza organizada (un año antes de la edad oficial de ingreso en la enseñanza primaria) | `i024` | indicador | Total |  |
| 25. Tasa de matriculación en la educación superior, población de 19 a 23 años | `i025` | indicador | Total |  |
| 26. Proporción de la población de 19 a 23 años con más de 12 años de estudio | `i026` | indicador | Total |  |
| 27. Personas matriculadas con 15 o más años de edad en educación alternativa técnica | `i027` | indicador | Total |  |
| 28. Porcentaje de la población joven y adulta que utiliza teléfono celular | `i028` | indicador | Total |  |
| 29. Porcentaje de la población joven y adulta que utiliza computadora | `i029` | indicador | Total |  |
| 30. Porcentaje de la población joven y adulta que utiliza internet | `i030` | indicador | Total |  |
| 31. Ratios en la tasa de asistencia de 4 a 17 años de edad | `i031` | indicador | Total, Razón mujer/hombre, Razón rural/urbano |  |
| 32. Ratios en la tasa de abandono de la población de 4 - 17 años de edad | `i032` | indicador | Total, Razón mujer/hombre, Razón rural/urbano |  |
| 33. Ratios en la tasa de abandono de nivel inicial | `i033` | indicador | Total, Razón mujer/hombre, Razón rural/urbano |  |
| 34. Ratios en la población matriculada en educación superior, de 19 a 23 años | `i034` | indicador | Total, Razón mujer/hombre, Razón rural/urbano |  |
| 35. Tasa de alfabetismo de 15 a 24 años | `i035` | indicador | Total |  |
| 36. Porcentaje de jóvenes de 15 a 24 años con nociones elementales de aritmética* | `i036` | indicador | Total |  |
| 37. Personas jóvenes y adultas que concluyen el programa post-alfabetización | `i037` | indicador | Total |  |
| 38. Porcentaje de docentes con formación Post-Gradual | `i038` | indicador | Total |  |
| 39. Porcentaje de maestros de secundaria con formación para el bachillerato técnico humanístico | `i039` | indicador | Total |  |
| 41. Porcentaje de mujeres casadas o en unión libre que han vivido o viven en situaciones de violencia en su relación de pareja | `i041` | indicador | Total |  |
| 42. Porcentaje de mujeres de 15 años o más de edad que ha vivido algún tipo de violencia en el ámbito social | `i042` | indicador | Total |  |
| 43. Porcentaje de mujeres de 15 años o más de edad que ha vivido algún tipo de violencia en el ámbito educativo | `i043` | indicador | Total |  |
| 44. Porcentaje de mujeres de 15 años o más de edad que ha vivido algún tipo de violencia en el ámbito laboral | `i044` | indicador | Total |  |
| 45. Número de delitos relacionados con la violencia hacia las mujeres | `i045` | indicador | Total |  |
| 46. Número de delitos relacionados con feminicidio | `i046` | indicador | Total |  |
| 47. Porcentaje de mujeres electas a la Asamblea Legislativa Plurinacional (ALP) | `i047` | indicador | Total |  |
| 48. Porcentaje de autoridades del Órgano Judicial que son mujeres | `i048` | indicador | Total |  |
| 49. Proporción de mujeres en cargos directivos | `i049` | indicador | Total |  |
| 50. Proporción de mujeres propietarias de la tierra (En porcentaje) | `i050` | indicador | Total |  |
| 51. Porcentaje de población con acceso a fuentes mejoradas de agua | `i051` | indicador | Total |  |
| 52. Porcentaje de población con acceso a saneamiento básico | `i052` | indicador | Total |  |
| 53. Porcentaje de puntos de monitoreo con calidad hídrica buena | `i053` | indicador | Total |  |
| 54. Cobertura del servicio básico de electricidad | `i054` | indicador | Total |  |
| 55. Porcentaje de potencia instalada con hidroeléctricas | `i055` | indicador | Total |  |
| 56. Porcentaje de potencia instalada con energías alternativas | `i056` | indicador | Total |  |
| 57. Potencia instalada en el Sistema Interconectado Nacional (SIN) | `i057` | indicador | Total |  |
| 58. Líneas de transmisión extendidas | `i058` | indicador | Total |  |
| 59. Tasa de crecimiento del PIB Real per cápita (En porcentaje) | `i059` | indicador | Total |  |
| 60. Tasa de crecimiento anual de PIB real por persona ocupada | `i060` | indicador | Total |  |
| 61. Proporción de empleo informal en el empleo total | `i061` | indicador | Total |  |
| 62. Ingreso medio por hora de empleadas y empleados (Bs/Hora) | `i062` | indicador | Hombre, Mujer |  |
| 63. Tasa de desocupación (En porcentaje) | `i063` | indicador | Total |  |
| 64. Proporción de jóvenes (entre 15 y 24 años) que no cursan estudios, no están empleados ni reciben capacitación | `i064` | indicador | Total |  |
| 65. Proporción de niños entre 5 y 17 años que realizan trabajo infantil. | `i065` | indicador | Total |  |
| 66. Porcentaje de municipios con atención de servicios financieros | `i066` | indicador | Total |  |
| 67. Kilómetros de carreteras y puentes construidos vinculados a la Red Vial Fundamental | `i067` | indicador | Total |  |
| 68. Producto Interno Bruto – PIB del sector agropecuario y agroindustrial (En millones de dólares) | `i068` | indicador | Total |  |
| 69. Porcentaje de participación de la industria manufacturera en el PIB | `i069` | indicador | Total |  |
| 70. Valor Bruto de Producción de las MyPES de la Industria Manufacturera (En millones de dólares) | `i070` | indicador | Total |  |
| 71. Número de Pequeñas y Medianas Empresas (PyMEs) que acceden a financiamiento | `i071` | indicador | Total |  |
| 72. Número de Micro y Pequeñas Empresas (MyPEs) que acceden a financiamiento | `i072` | indicador | Total |  |
| 73. Cumplimiento al nivel mínimo de Cartera Banco PYME (En porcentaje) | `i073` | indicador | Total |  |
| 74. Porcentaje de localidades con población mayor a 50 habitantes, con servicio de comunicación telefónica | `i074` | indicador | Total |  |
| 75. Porcentaje de localidades con población mayor a 50 habitantes, con servicio de Internet | `i075` | indicador | Total |  |
| 76. Tasa de crecimiento de gastos o ingresos per cápita entre el 40 por ciento más bajo de la población y el total de la población | `i076` | indicador | Total |  |
| 77. Coeficiente de Gini | `i077` | indicador | Total |  |
| 78. Porcentaje de población en estrato de ingresos medios | `i078` | indicador | Total |  |
| 79. Coeficiente de Adecuación Patrimonial (CAP) (En porcentaje) | `i079` | indicador | Total |  |
| 80. Índice de Mora del Sistema de Intermediación Financiera (En porcentaje) | `i080` | indicador | Total |  |
| 81. Déficit habitacional | `i081` | indicador | Total |  |
| 82. Porcentaje de hogares con vivienda propia | `i082` | indicador | Total |  |
| 83. Porcentaje de hogares con viviendas inadecuadas | `i083` | indicador | Total |  |
| 84. Población primaria afectada debido a desastres por cada 100.000 personas de la población total | `i084` | indicador | Total |  |
| 85. Pérdidas económicas por daños y pérdidas atribuidos a desastres en relación al PIB (En porcentaje) | `i085` | indicador | Total |  |
| 86. Porcentaje de municipios de la Red MoniCA que no superan el Índice de Contaminación Atmosférica (ICA) = 300 Riesgo Muy Alto | `i086` | indicador | Total |  |
| 87. Ratio de deforestación ilegal respecto a la deforestación total (En porcentaje) | `i087` | indicador | Total |  |
| 88. Superficie forestada y reforestada (Ha) | `i088` | indicador | Total |  |
| 89. Tasa de prevalencia delictiva (En porcentaje) | `i089` | indicador | Total |  |
| 90. Percepción de inseguridad (En porcentaje) | `i090` | indicador | Total |  |
| 91. Tasa de denuncias por delitos de violencia familiar y doméstica (Por cada 100.000 habitantes) | `i091` | indicador | Total |  |
| 92. Tasa de denuncias de trata de personas (Por cada 100.000 personas) | `i092` | indicador | Total |  |
| 93. Tasa de denuncia de tráfico de personas y delitos conexos (Por cada 100.000 personas) | `i093` | indicador | Total |  |
| 94. Tasa de denuncias de violación a infante, niña, niño o adolescente (Por cada 100.000 personas) | `i094` | indicador | Total |  |
| 95. Porcentaje de causas resueltas | `i095` | indicador | Total |  |
| 96. Porcentaje de privados de libertad con sentencia ejecutoriada | `i096` | indicador | Total |  |
| 97. Cantidad de entidades públicas que rinden cuentas | `i097` | indicador | Total |  |
| 98. Ingresos totales del Gobierno General como proporción del PIB | `i098` | indicador | Total |  |
| 99. Proporción del presupuesto nacional financiado por impuestos internos | `i099` | indicador | Total |  |
| 100. Inversión extranjera directa en proporción al PIB | `i100` | indicador | Total |  |
| 101. Volumen de remesas en proporción al PIB | `i101` | indicador | Total |  |
| 102. Servicio de la deuda externa pública en proporción a las exportaciones de bienes y servicios | `i102` | indicador | Total |  |
| 103. Número de instrumentos internacionales***, bilaterales, suscritos en materia de ciencia y tecnología. | `i103` | indicador | Total |  |
| 104. Número de programas de asistencia técnica ejecutados en el marco de la cooperación Sur – Sur. | `i104` | indicador | Total |  |

## De dónde viene

Es el cuadro `c03100201` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c03100201.htm). La fuente lo actualizó el 2024-10-30 y se descargó el 2026-11-29.

El cuadro cita:

- Fuente: Informe Nacional Voluntario 2021.

Las partidas, relaciones y notas están declaradas en `codigo/modelos/c03100201.yaml` y se leen con `codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
