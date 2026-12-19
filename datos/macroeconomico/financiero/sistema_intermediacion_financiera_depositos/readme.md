# Sistema de intermediación financiera - depósitos

## Qué es

Datos anuales de 2011 a 2025, en miles de bolivianos. Las categorías del cuadro están en `concepto`.

|  |  |
| --- | --- |
| Periodo | 2011–2025, anual |
| Unidad | En miles de bolivianos |
| Territorio más detallado | nacional |
| Filas | 1407 |
| Tema | macroeconómico / financiero / sistema de intermediación financiera regulado |

## Cómo usarlo

Los datos están en [`datos.parquet`](datos.parquet). Una fila por valor.

| Columna | Tipo | Descripción |
| --- | --- | --- |
| `anio` | integer | Año (gestión). |
| `concepto` | string | Categoría o concepto de la fila. |
| `concepto_ruta` | string | Ruta completa de `concepto` con los grupos que la contienen, separados por ' > '. Identifica la categoría sin ambigüedad cuando el nombre se repite. |
| `nivel` | integer | Nivel de profundidad en la jerarquía (1 = más general). |
| `valor` | number | Valor publicado (en miles de bolivianos). Nulo si la fuente no da un número. |
| `es_agregado` | boolean | Verdadero en totales, subtotales, resultados y desgloses parciales («del cual»). |
| `notas` | string | Identificadores de las notas al pie que se aplican a la fila, separados por comas. |

- Cada fila es un valor del cuadro, identificado por: `anio`, `concepto`, `concepto_ruta`. Fije o agrupe todas estas columnas en una consulta; si omite una, mezcla valores distintos.
- Use `concepto_ruta` para filtrar sin ambigüedad cuando `concepto` se repite en distintos grupos.
- Para sumar, filtre `es_agregado = false`.

### Advertencias

- En «COOPERATIVAS DE AHORRO Y CRÉDITO ABIERTAS > SUB-TOTAL» el valor publicado difiere de la suma de su detalle en: 2020.

### Notas al pie

La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro.

- Depósitos en cuenta corriente, caja de ahorros, a plazo fijo del público y de empresas públicas
- (2) Hasta el 20.07.2014 bancos, a partir del 21.07.2014 bancos múltiples, excepción BFS y BPR.
- (3) Hasta el 20.07.2014 Banco Los Andes Procredit S.A. (BLA), a partir del 21.07.2014, Banco PYME Los Andes Procredit (PLA). Con Resolución ASFI/129/2017 de 31 .01.17 se revocó la licencia de funcionamiento de PLA como efecto de la fusión por absorción con el BME.
- (4) Hasta el 20.07.2014 fondos financieros privados, excepción PLA.
- (5) A partir de 05.2016 no se incluye la información de VPZ, debido a su intervención, en cumplimiento de la Resolución ASFI/302/2016 de 11.05.16.
- (6) Con Resolución ASFI/414/2017 de 30.03.17 se revocó la licencia de funcionamiento como efecto de la fusión por absorción con “La Primera” Entidad Financiera de Vivienda.
- (7) Con Resoluciones ASFI/1552/2018, ASFI/1553/2018 y ASFI/1554/2018 de 03.12.2018 se revocaron las licencias de funcionamiento como efecto de la fusión por absorción con “La Promotora” EFV.
- (8) A partir del 23.11.2015 se transformaron de mutuales de ahorro y préstamo a entidades financieras de vivienda.
- (9) A partir del 30.12.2019 obtiene la autorización para la disolución y liquidación voluntaria.
- (10) A partir del 7.01.2020 inició operaciones.
- (11) A partir de 11.2020 se incluye las captaciones de depósitos de la institución financiera de desarrollo CIDRE.
- (12) A partir de 02.2021 se incluye las captaciones de depósitos de la institución financiera de desarrollo DIACONÍA.
- (13) A partir de 05.2021 se incluye información de depósitos del público de las instituciones financieras de desarrollo fundación PRO MUJER y CRECER.
- (14) A partir del 1.07.2021 inició operaciones.
- (15) A partir del 20.09.2021 inició operaciones.
- (16) A partir del 29.11.2021 inició operaciones.
- (17) A partir del 21.03.2022 inició operaciones.
- (18) A partir de 09.2022 se incluye las captaciones de depósitos de la institución financiera de desarrollo FUBODE.
- (19) A partir de 12.2022 se incluye las captaciones de depósitos de la institución financiera de desarrollo IDEPRO.
- (20) A partir del 23.01.2023 inició operaciones.
- (21) A partir del 24.04.2023 inició operaciones.

### Consultas

Con `duckdb`, desde la raíz del repositorio.

Serie de «Total»:

```sql
select anio, valor
from 'datos/macroeconomico/financiero/sistema_intermediacion_financiera_depositos/datos.parquet'
where concepto_ruta = 'Total'
  and es_agregado = true
order by anio;
```

Comparar por `concepto_ruta` en 2025:

```sql
select concepto_ruta, valor
from 'datos/macroeconomico/financiero/sistema_intermediacion_financiera_depositos/datos.parquet'
where not es_agregado
  and concepto_ruta is not null
  and anio = 2025
order by valor desc;
```

Listar valores de `concepto_ruta`:

```sql
select distinct concepto_ruta, nivel
from 'datos/macroeconomico/financiero/sistema_intermediacion_financiera_depositos/datos.parquet'
order by 1;
```

## Categorías

### `concepto` y su jerarquía (`concepto_ruta`)

105 categorías.

- BANCOS MÚLTIPLES
  - SUB-TOTAL
    - BNB
    - BUN
    - BME
    - BIS
    - BCR
    - BGA
    - BEC
    - BSO
    - BNA
    - BDB
    - BLA
    - BIE
    - BFO
    - BFS
    - BPR
- BANCOS PYME
  - SUB-TOTAL
    - PLA
    - PEF
    - PCO
- MUTUALES DE AHORRO Y PRÉSTAMO
  - SUB-TOTAL
    - ML1
    - MLP
    - MPR
    - MPG
    - MPL
    - MPT
    - MPY
    - MPD
- BANCOS DE DESARROLLO PRODUCTIVO
  - BDR
  - SUB-TOTAL
- ENTIDADES FINANCIERAS DE VIVIENDA
  - SUB-TOTAL
    - VL1
    - VPZ
    - VPR
    - VPG
    - VPA
    - VPT
    - VPY
    - VPD
- FONDOS FINANCIEROS PRIVADOS
  - SUB-TOTAL
    - FSL
    - FCO
    - FPR
    - FEF
    - FFO
- COOPERATIVAS DE AHORRO Y CRÉDITO ABIERTAS
  - SUB-TOTAL
    - CJN
    - CSM
    - CFA
    - CSP
    - CLY
    - CCA
    - CSA
    - CPX
    - CIH
    - CQC
    - CJP
    - CTR
    - CCM
    - CSR
    - CST
    - CCR
    - CMG
    - CEC
    - CCP
    - CAS
    - CJB
    - CMR
    - CJO
    - CMM
    - CME
    - CCB
    - CCF
    - CPG
    - CLS
    - CMD
    - CSQ
    - CLO
    - CVE
    - COO
    - CLC
    - CSN
    - CEY
    - CPS
    - CHO
    - CAE
    - CUM
- INSTITUCIONES FINANCIERAS DE DESARROLLO
  - SUB-TOTAL
    - ICI
    - ICR
    - IDI
    - IPM
    - IFU
    - IID
    - IFO
- Total

## De dónde viene

Cuadro `c01060102` del [UDAPE, Dossier de Estadísticas Sociales y Económicas](https://dossier.udape.gob.bo/assets/htms/c01060102.htm). Actualizado en la fuente el 2026-09-30; descargado el 2026-11-29.

El cuadro cita:

- Fuente: Autoridad de Supervisión del Sistema Financiero (ASFI).

Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano.
