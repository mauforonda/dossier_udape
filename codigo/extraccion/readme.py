"""Genera el readme de un paquete usando únicamente su datapackage.json."""

import re
import unicodedata

MAX_VALORES = 40
EVIDENTES = {"anio", "mes", "trimestre", "semestre", "departamento", "provincia", "municipio", "ciudad", "sexo",
             "area_geografica", "preliminar", "es_agregado", "notas"}
LEGIBLE = {"departamento": "departamento", "provincia": "provincia", "municipio": "municipio", "ciudad": "ciudad",
           "sexo": "sexo", "area_geografica": "área urbana o rural", "mes": "mes", "trimestre": "trimestre",
           "semestre": "semestre"}


def _que_es(p, campos):
    """Una frase que dice qué mide el cuadro, en qué periodo, unidad y con qué desgloses, sin repetir el título."""
    per = p.get("x-periodo") or {}
    partes = []
    if per:
        frec = per.get("frecuencia", "anual")
        datos = "Datos anuales" if frec == "anual" else f"Datos {frec}es" if frec in ("mensual", "trimestral", "semestral") else f"Datos ({frec})"
        partes.append(f"{datos} de {per['inicio']} a {per['fin']}" if per["inicio"] != per["fin"] else f"Datos de {per['inicio']}")
    unidades = p.get("x-unidades") or []
    if unidades:
        partes.append("en " + "; ".join(u[:1].lower() + u[1:] for u in unidades).removeprefix("en ").replace("en en ", "en "))
    nombres = [f["name"] for f in campos]
    desg = [LEGIBLE[n] for n in nombres if n in LEGIBLE and n not in ("mes", "trimestre", "semestre")]
    otros = [n for n in nombres if n not in LEGIBLE and n not in EVIDENTES and not n.endswith("_ruta")
             and n not in ("valor", "dato_faltante", "nivel", "periodo", "unidad", "oculta_en_fuente", "seccion", "serie")]
    texto = ", ".join(partes)
    if desg:
        texto += (", " if texto else "") + "por " + " y ".join([", ".join(desg[:-1]), desg[-1]] if len(desg) > 1 else desg)
    if otros:
        texto += (". " if texto else "") + "Las categorías del cuadro están en " + ", ".join(f"`{n}`" for n in otros)
    return (texto[:1].upper() + texto[1:] + ".") if texto else ""
MAX_ARBOL = 120


def _celda(t):
    return str(t).replace("|", "\\|").replace("\n", " ")


def _tabla(cabeza, filas):
    r = ["| " + " | ".join(cabeza) + " |", "|" + " --- |" * len(cabeza)]
    r += ["| " + " | ".join(_celda(c) for c in f) + " |" for f in filas]
    return "\n".join(r)


def _periodo(p):
    if not p:
        return "Ver columnas"
    r = str(p["inicio"]) if p["inicio"] == p["fin"] else f"{p['inicio']}–{p['fin']}"
    r += f", {p['frecuencia']}"
    if p.get("anios_sin_datos"):
        faltan = p["anios_sin_datos"]
        r += f" (sin datos: {', '.join(map(str, faltan[:15]))}{'…' if len(faltan) > 15 else ''})"
    return r


def _valores(campos):
    """Lista los valores de las columnas categóricas; la jerarquía, como árbol."""
    r = []
    por_nombre = {c["name"]: c for c in campos}
    for c in campos:
        nombre, valores = c["name"], c.get("categories")
        if not valores or nombre == "dato_faltante" or f"{nombre.removesuffix('_ruta')}_ruta" == nombre:
            continue
        if nombre in EVIDENTES:
            continue  # valores conocidos (departamentos, municipios, sexo): se obtienen con una consulta
        ruta = por_nombre.get(f"{nombre}_ruta", {}).get("categories")
        if ruta:
            # Se incluyen los grupos intermedios, aunque no tengan fila propia, y cada rama queda junta.
            arbol = {}
            for x in ruta:
                nodo = arbol
                for parte in x.split(" > "):
                    nodo = nodo.setdefault(parte, {})

            def recorrer(nodo, camino):
                for parte, hijos in nodo.items():
                    yield [*camino, parte]
                    yield from recorrer(hijos, [*camino, parte])

            niveles = list(recorrer(arbol, []))
            profundidad = max(map(len, niveles))
            while len(niveles) > MAX_ARBOL and profundidad > 1:
                profundidad -= 1
                niveles = [n for n in niveles if len(n) <= profundidad]
            lineas = ["  " * (len(n) - 1) + "- " + n[-1] for n in niveles[:MAX_ARBOL]]
            total = len(list(recorrer(arbol, [])))
            nota = "" if len(niveles) == total else f" Se muestran {len(lineas)} de {total}; consulte los datos para ver el resto."
            r.append(f"### `{nombre}` y su jerarquía (`{nombre}_ruta`)\n\n{total} categorías.{nota}\n\n" + "\n".join(lineas))
        elif len(valores) <= MAX_VALORES:
            r.append(f"### `{nombre}`\n\n" + "\n".join(f"- {v}" for v in valores))
        else:
            r.append(f"### `{nombre}`\n\n{len(valores)} valores. Para listarlos: "
                     f"`select distinct {nombre} from 'datos.parquet' order by 1;` (desde la carpeta del paquete).")
    return "\n\n".join(r)


def _anios(a):
    if a[1] >= 2100:
        return f"Desde {a[0]}"
    return str(a[0]) if a[0] == a[1] else f"{a[0]}–{a[1]}"


def _numero(v):
    """Número con separadores en español: 14683.1 -> 14.683,1."""
    if v is None:
        return "—"
    dec = 0 if float(v).is_integer() else min(len(repr(float(v)).split(".")[1]), 2)
    return f"{v:,.{dec}f}".replace(",", "_").replace(".", ",").replace("_", ".")


TIPOS = {"basica": "partida", "compuesta": "total o saldo", "parcial": "detalle parcial", "indicador": "indicador"}


def _etiquetas(r):
    """Rótulo legible de cada variable y de cada valor de dimensión de una tabla."""
    rotulos = {v["nombre"]: v["rotulo"] for v in r["x-variables"]}
    for f in r["schema"]["fields"]:
        for c in f.get("categories") or []:
            if isinstance(c, dict):
                rotulos.setdefault(c["value"], c["label"])
    return rotulos


def _lista(nombres, rotulos):
    return ", ".join(f"«{rotulos.get(n, n)}»" for n in nombres)


def _relacion(x, r, rotulos):
    alcance = []
    if x.get("entre"):
        alcance.append(f"Vale para cada partida, entre sus valores de `{x['entre']}`.")
    if x.get("donde"):
        alcance.append("Solo para " + ", ".join(f"«{rotulos.get(v, v)}»" for v in x["donde"].values()) + ".")
    if x.get("anios"):
        alcance.append(("Vale " + _anios(x["anios"]).lower() if x["anios"][1] >= 2100 else f"Vale solo en {_anios(x['anios'])}") + ".")
    texto = " ".join([f"{x.get('texto', x['formula'])}.", *alcance])
    if not x["no_cumple"]:
        texto += f" Se cumple en los {x['comprobada_en']} casos con datos."
    else:
        fallas = []
        for f in x["no_cumple"][:5]:
            dims = ", ".join(f"{k} {v}" if isinstance(v, int) else rotulos.get(v, v)
                             for k, v in f.items() if k not in ("anio", "publicado", "calculado", "diferencia") and v is not None)
            fallas.append(f"{f['anio']}{' (' + dims + ')' if dims else ''}: publicado {_numero(f['publicado'])}, "
                          f"calculado {_numero(f['calculado'])}")
        resto = len(x["no_cumple"]) - len(fallas)
        texto += (f" No se cumple en {len(x['no_cumple'])} de {x['comprobada_en']} casos: " + "; ".join(fallas)
                  + (f"; y {resto} más" if resto > 0 else "") + ".")
    return f"- {texto}\n  Fórmula: `{x['formula']}`"


def _resumen_tabla(r):
    periodo = r["x-periodo"]
    fin = periodo["fin"]
    return (f"- **{r['title']}** ([`{r['path']}`]({r['path']}), {periodo['inicio']}–{fin}). "
            + (r.get("description") or ""))


def _recurso_contable(r):
    rotulos = _etiquetas(r)
    periodo = r["x-periodo"]
    s = [f"### {r['title']}"]
    texto = (f"Archivo [`{r['path']}`]({r['path']}), con {r['x-filas']} valores de {periodo['inicio']} a {periodo['fin']}.")
    if periodo.get("anios_preliminares"):
        pre = periodo["anios_preliminares"]
        texto += (f" El año {pre[0]} es preliminar." if len(pre) == 1 else
                  f" Los años {', '.join(map(str, pre[:-1]))} y {pre[-1]} son preliminares.")
    texto += " Cada valor se identifica por " + ", ".join(f"`{c}`" for c in r["schema"]["primaryKey"]) + "."
    s.append(texto)
    s.append(_tabla(["Columna", "Tipo", "Descripción"], [[f"`{f['name']}`", f["type"], f["description"]] for f in r["schema"]["fields"]]))
    for f in r["schema"]["fields"]:
        if f["name"] != "variable" and f.get("categories") and isinstance(f["categories"][0], dict):
            valores = [f"`{c['value']}` ({c['label']})" if c["label"] != c["value"] else f"`{c['value']}`" for c in f["categories"]]
            s.append(f"Valores de `{f['name']}`: " + ", ".join(valores) + ".")
    if r.get("x-notas"):
        s.append("Notas de la fuente:\n\n" + "\n".join(f"- {n}" for n in r["x-notas"]))
    dims = [f["name"] for f in r["schema"]["fields"] if any(f"valores_{f['name']}" in v for v in r["x-variables"])]
    filas = []
    for v in r["x-variables"]:
        tipo = TIPOS.get(v["tipo"], v["tipo"]) + (f" de «{rotulos.get(v['parte_de'], v['parte_de'])}»" if v.get("parte_de") else "")
        extra = [", ".join(rotulos.get(x, x) for x in v[f"valores_{d}"]) for d in dims]
        nota = " ".join(v.get("notas", [])) + (" La web no muestra esta fila." if v.get("oculta_en_fuente") else "")
        filas.append([v["rotulo"], f"`{v['nombre']}`", tipo, *extra, nota.strip()])
    s.append("#### Partidas\n\n" + _tabla(["Nombre", "Variable", "Tipo", *(f"`{d}`" for d in dims), "Notas"], filas))
    if r.get("x-identidades"):
        s.append("#### Relaciones entre partidas\n\nCada relación se comprobó con los valores publicados.\n\n"
                 + "\n".join(_relacion(x, r, rotulos) for x in r["x-identidades"]))
    if r.get("x-partes"):
        s.append("#### Detalles parciales\n\nEstos detalles no cubren todo su total: la diferencia es lo que la fuente no "
                 "detalla.\n\n" + "\n".join(f"- {x.get('texto', x['parte'])}." for x in r["x-partes"]))
    if r.get("x-cambio-signo"):
        s.append("#### Signos invertidos\n\nLa fuente cambió su convención de signo en algunos años. En esos años el paquete "
                 "guarda el valor con el signo contrario al publicado, para que toda la serie use la misma convención.\n\n"
                 + "\n".join(f"- {_anios(x['anios'])}: {_lista(x['variables'], rotulos)}. {x['motivo']}" for x in r["x-cambio-signo"]))
    if r.get("x-sin-desglose"):
        s.append("#### Ceros que no son datos\n\nEn estos años la fuente publica 0 en partidas que no desglosa. El paquete "
                 "no guarda esos ceros.\n\n"
                 + "\n".join(f"- {_anios(x['anios'])}: {_lista(x['variables'], rotulos)}. {x['motivo']}" for x in r["x-sin-desglose"]))
    return "\n\n".join(s)


AREAS = {
    "macroeconomico": "macroeconómico", "agropecuario_y_forestal": "agropecuario y forestal",
    "recursos_evaporiticos": "recursos evaporíticos", "demografia": "demografía", "empleo_y_salarios": "empleo y salarios",
    "educacion": "educación", "pobreza_y_desigualdad": "pobreza y desigualdad", "proteccion_social": "protección social",
    "justicia_y_seguridad": "justicia y seguridad", "ciudadania": "ciudadanía", "gasto_social": "gasto social",
}


def _tema(c):
    return " / ".join([*(AREAS.get(x, x.replace("_", " ")) for x in (c["area"], c["subarea"])), c["actividad"].lower()])


def _detalle(c, p):
    """El detalle que declara la fuente, solo si dice algo más que la unidad y los años."""
    d = c.get("detalle_fuente") or ""
    clave = lambda t: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower())  # noqa: E731
    unidades = {clave(u) for u in p.get("x-unidades", [])}
    resto = [g for g in re.findall(r"\(([^()]*)\)", d) or [d]
             if clave(g) not in unidades and not re.fullmatch(r"[\s\d\-–—,ya]*", g.strip())]
    return d if resto else ""


def readme_contable(p):
    c = p["x-cuadro"]
    s = [f"# {p['title']}", "## Qué es", p["description"]]
    s.append(_tabla(["", ""], [
        ["Periodo", _periodo(p.get("x-periodo"))],
        ["Unidad", "; ".join(p.get("x-unidades", [])) or "No declarada por la fuente"],
        ["Territorio más detallado", p["x-territorio"]],
        ["Tema", _tema(c)],
        *([["Detalle que declara la fuente", d]] if (d := _detalle(c, p)) else []),
    ]))
    s.append("### Tablas\n\n" + "\n".join(_resumen_tabla(r) for r in p["resources"]))
    if p.get("x-notas-generales"):
        s.append("### Notas de la fuente\n\n" + "\n".join(f"- {n}" for n in p["x-notas-generales"]))
    s.append("## Cómo usarlo")
    s.append("\n".join(f"- {r}" for r in p.get("x-reglas", [])))
    if p.get("x-advertencias"):
        s.append("### Advertencias\n\n" + "\n".join(f"- {a}" for a in p["x-advertencias"]))
    if p.get("x-consultas"):
        s.append("### Consultas\n\nCon `duckdb`, desde la raíz del repositorio.")
        s += [f"{q['titulo']}:\n\n```sql\n{q['sql']}\n```" for q in p["x-consultas"]]
    s.append("## Contenido de las tablas")
    s += [_recurso_contable(r) for r in p["resources"]]
    s.append("## De dónde viene")
    fuente = p["sources"][0]
    s.append(f"Es el cuadro `{c['codigo']}` del [{fuente['title']}]({fuente['path']}). La fuente lo actualizó el "
             f"{c['actualizado_en_fuente'] or 's/f'} y se descargó el {c['descargado'][:10]}.")
    if p.get("x-fuentes-citadas"):
        s.append("El cuadro cita:\n\n" + "\n".join(f"- {f}" for f in p["x-fuentes-citadas"]))
    s.append(f"Las partidas, relaciones y notas están declaradas en `{p['x-modelo']}` y se leen con "
             "`codigo/extraccion/modelo.py` desde `descarga/htm/`. Este archivo se genera desde "
             "[`datapackage.json`](datapackage.json); no lo edite a mano.")
    return "\n\n".join(x for x in s if x) + "\n"


def readme(p):
    if p.get("x-modelo"):
        return readme_contable(p)
    c = p["x-cuadro"]
    recurso = p["resources"][0]
    campos = recurso["schema"]["fields"]
    s = [f"# {p['title']}", "## Qué es", _que_es(p, campos)]
    s.append(
        _tabla(
            ["", ""],
            [
                ["Periodo", _periodo(p.get("x-periodo"))],
                ["Unidad", "; ".join(p.get("x-unidades", [])) or "No declarada por la fuente; vea el título"],
                ["Territorio más detallado", p["x-territorio"]],
                ["Filas", p["x-filas"]],
                ["Tema", _tema(c)],
                *([["Detalle que declara la fuente", d]] if (d := _detalle(c, p)) else []),
            ],
        )
    )
    if p.get("x-encabezado-unico"):
        s.append(f"Todos los valores están bajo el encabezado «{p['x-encabezado-unico']}».")

    s.append("## Cómo usarlo")
    s.append(f"Los datos están en [`{recurso['path']}`]({recurso['path']}). Una fila por valor.")
    s.append(_tabla(["Columna", "Tipo", "Descripción"], [[f"`{f['name']}`", f["type"], f["description"]] for f in campos]))
    s.append("\n".join(f"- {r}" for r in p.get("x-reglas", [])))
    if p.get("x-advertencias"):
        s.append("### Advertencias\n\n" + "\n".join(f"- {a}" for a in p["x-advertencias"]))
    if p.get("x-notas"):
        con_notas = any(f["name"] == "notas" for f in campos)
        notas = [n for n in p["x-notas"] if n["id"] != "p"]  # «preliminar» ya está en su columna
        if notas:
            marcadas = [n for n in notas if n["marca_filas"]]
            intro = ("La columna `notas` indica las filas que llevan cada nota marcada; las demás valen para todo el cuadro."
                     if con_notas and marcadas else "Valen para todo el cuadro o para sus columnas.")
            s.append("### Notas al pie\n\n" + intro + "\n\n"
                     + "\n".join(f"- ({n['id']}) {n['texto']}" if n["marca_filas"] else f"- {n['texto']}" for n in notas))
    if p.get("x-notas-generales"):
        s.append("### Definiciones y notas generales\n\n" + "\n".join(f"- {n}" for n in p["x-notas-generales"]))
    if p.get("x-consultas"):
        s.append("### Consultas\n\nCon `duckdb`, desde la raíz del repositorio.")
        s += [f"{q['titulo']}:\n\n```sql\n{q['sql']}\n```" for q in p["x-consultas"]]
    valores = _valores(campos)
    if valores:
        s.append("## Categorías")
        s.append(valores)

    s.append("## De dónde viene")
    fuente = p["sources"][0]
    s.append(
        f"Cuadro `{c['codigo']}` del [{fuente['title']}]({fuente['path']}). Actualizado en la fuente el "
        f"{c['actualizado_en_fuente'] or 's/f'}; descargado el {c['descargado'][:10]}."
    )
    if p.get("x-fuentes-citadas"):
        s.append("El cuadro cita:\n\n" + "\n".join(f"- {f}" for f in p["x-fuentes-citadas"]))
    s.append(
        "Generado con `codigo/extraccion/paquete.py` desde `descarga/htm/`. "
        "Este archivo se genera desde [`datapackage.json`](datapackage.json); no lo edite a mano."
    )
    return "\n\n".join(x for x in s if x) + "\n"
