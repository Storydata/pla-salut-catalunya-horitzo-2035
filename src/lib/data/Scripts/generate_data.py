"""
Genera els JSON de dades de la web a partir dels Excels de contingut:

  - intervencions: els 6 eixos estratègics -> línies -> intervencions. De cada
    intervenció pengen la fitxa en PDF i les metes i indicadors de seguiment
    (gràfic de Datawrapper).
  - objectius: els 4 Objectius de salut (Esperança de vida, Mortalitat,
    Reducció de risc, Morbiditat), amb els textos del glossari. El
    `numero` de cada indicador és el que porta al davant el nom del seu CSV.
  - textos: els textos del web que es canvien des de l'Excel (bombolles de
    "La població de Catalunya i la seva salut", paràgrafs, comptadors).

Ús habitual (des de l'arrel del projecte): genera els tres JSON a partir dels
Excels de la carpeta contingut/ (objectius.xlsx, intervencions.xlsx i
textos_web.xlsx). És el que fa la publicació automàtica a GitHub.

    python3 src/lib/data/Scripts/generate_data.py

Ús d'un sol Excel:

    python3 src/lib/data/Scripts/generate_data.py intervencions \\
        src/lib/data/Scripts/excel-origen/Estructura_intervencions_Pla_de_salut.xlsx

    python3 src/lib/data/Scripts/generate_data.py objectius \\
        src/lib/data/Scripts/excel-origen/glossari_objectius_final.xlsx

    python3 src/lib/data/Scripts/generate_data.py textos contingut/textos_web.xlsx

Genera src/lib/data/Processed/intervencions.json, objectius.json o
textos.json. Abans
d'escriure res valida l'Excel: si hi ha ERRORS no escriu cap fitxer i surt
amb codi 1; els AVISOS es mostren però no bloquegen.

Opcions:
    --fitxes DIR      carpeta amb els PDF (per defecte static/fitxes),
                       només per a 'intervencions'
    --out DIR         carpeta de sortida (per defecte src/lib/data/Processed)
    --contingut DIR   carpeta dels Excels per a l'ús habitual (per defecte contingut)
"""
import argparse
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

import openpyxl

# Capçaleres de cada Excel (es llegeixen pel nom, no per la posició de la
# columna).
COLUMNS_INTERVENCIONS = {
    "eix_id": "EixId",
    "eix": "Eix",
    "linia": "Línia",
    "codi": "CODI_PROPI",
    "nom": "Nom de la intervenció",
    "datawrapper": "Link Datawrapper",
}
COLUMNS_OBJECTIUS = {
    "numero": "Número indicador",
    "grup": "Objectiu general",
    "objectiu": "Objectiu de salut (web)",
    "indicador": "Indicador (web)",
    "font": "Font (web)",
    "infantil": "Població infantil",
}

COLUMNS_BOMBOLLES = {
    "id": "Id",
    "stat": "Estadística",
    "unit": "Unitat",
    "text": "Text sota l’estadística",
    "label": "Títol del gràfic",
    "description": "Descripció",
    "datawrapper": "Link Datawrapper",
    "icon": "Icona",
    "color": "Color",
    "size": "Mida",
}
COLUMNS_TEXTOS = {"clau": "Clau", "text": "Text"}
COLUMNS_COMPTADORS = {
    "clau": "Clau",
    "valor": "Valor",
    "decimals": "Decimals",
    "sufix": "Sufix",
    "etiqueta": "Etiqueta",
}
# Pestanya de l'Excel de textos -> clau dins textos.json["bombolles"].
PESTANYES_BOMBOLLES = {
    "Població · Bombolles Mortalitat": "mortalitat",
    "Població · Bombolles Malalties": "malalties",
    "Població · Bombolles Factors": "factors",
}
# Pestanyes de textos (Clau | Text | On surt) -> clau dins textos.json["pagines"].
# L'ordre és el de les seccions del web.
PESTANYES_TEXTOS = {
    "Inici": "inici",
    "Orientació": "orientacio",
    "Població · Estructura": "estructura",
    "Població · La salut": "salut",
    "Objectius, metes i indicadors": "eixos",
    "Viure més i millor": "viure",
    "Avaluació": "avaluacio",
    "Menú, capçalera i peu": "comu",
}
PESTANYA_COMPTADORS = "Població · Comptadors"
ICONES = Path("src/lib/icons/material")

# E<eix>-A<línia>-I<intervenció>, p. ex. E1-A1-I01 (el número final pot tenir
# més de 2 xifres, com E1-A1-I134).
# Apòstrof entre lletres (l'esperança) -> corbat.
APOSTROPHE = re.compile(r"(?<=\w)['\u2019](?=\w)")

CODI_PATTERN = re.compile(r"^E(\d+)-A(\d+)-I(\d+)$")

DATAWRAPPER_HOST = "https://datawrapper.dwcdn.net/"
IFRAME_SRC = re.compile(r'\bsrc="([^"]+)"')
IFRAME_HEIGHT = re.compile(r'\bheight="(\d+)"')

# Nom oficial de cada grup, tal com ja estan escrits els botons a
# EixosOverview.svelte -- si l'Excel en porta un altre, és un error, no un
# avís, perquè deixaria el botó i el contingut desincronitzats.
OBJECTIUS_GENERALS = {
    1: "Esperança de vida",
    2: "Mortalitat",
    3: "Reducció de risc",
    4: "Morbiditat",
}


class Report:
    """Recull errors (bloquegen) i avisos (informatius) i els imprimeix."""

    def __init__(self):
        self.errors = []
        self.warnings = []

    def error(self, message):
        self.errors.append(message)

    def warning(self, message):
        self.warnings.append(message)

    def print(self):
        for title, items in (("ERRORS BLOQUEJANTS", self.errors), ("AVISOS", self.warnings)):
            if items:
                print(f"\n{title} ({len(items)}):")
                for item in items:
                    print(f"  - {item}")


def sentence_case(name):
    """L'Excel escriu els eixos en MAJÚSCULES; a la web van en frase normal.
    Només es converteix si tot el text és en majúscules, així un nom ja
    escrit a mà (amb majúscules intencionades) no es toca."""
    name = name.strip()
    if name.isupper():
        name = name.lower()
    return name[:1].upper() + name[1:]


def parse_datawrapper(cell):
    """Accepta l'<iframe> complet enganxat de Datawrapper o només la URL.
    Retorna {"src", "height"} o None si no s'hi troba cap URL."""
    text = str(cell).strip()
    if text.lower().startswith("http"):
        return {"src": text, "height": None}
    src = IFRAME_SRC.search(text)
    if not src:
        return None
    height = IFRAME_HEIGHT.search(text)
    return {"src": src.group(1), "height": int(height.group(1)) if height else None}


def read_rows(excel_path, columns, report, sheet_name=None):
    """Llegeix totes les files no buides d'una pestanya (la primera si no se
    n'indica el nom), com una llista de diccionaris amb les claus de
    `columns` (no els noms de columna de l'Excel)."""
    workbook = openpyxl.load_workbook(excel_path, data_only=True)
    if sheet_name is None:
        sheet = workbook.worksheets[0]
    elif sheet_name in workbook.sheetnames:
        sheet = workbook[sheet_name]
    else:
        report.error(f"Falta la pestanya «{sheet_name}» a l'Excel")
        return []
    headers = [cell.value for cell in sheet[1]]

    missing = [name for name in columns.values() if name not in headers]
    if missing:
        where = f" (pestanya «{sheet_name}»)" if sheet_name else ""
        report.error(f"Falten columnes a l'Excel{where}: {', '.join(missing)}")
        return []

    index = {name: headers.index(name) for name in columns.values()}
    rows = []
    for number, values in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
        if not any(values):
            continue
        # Apòstrof corbat a tot el text (l'Excel barreja ’ i ').
        cells = {
            key: APOSTROPHE.sub("\u2019", values[index[name]])
            if isinstance(values[index[name]], str)
            else values[index[name]]
            for key, name in columns.items()
        }
        rows.append({"row": number, **cells})
    return rows


# ---------------------------------------------------------------------------
# intervencions
# ---------------------------------------------------------------------------


def build_intervencions(rows, fitxes, report):
    eixos = {}  # EixId -> eix amb les seves línies i intervencions
    seen_codis = {}
    sense_codi = 0
    nous_per_linia = {}  # linia_id -> quantes intervencions sense codi

    # Una intervenció sense codi (encara no n'ha rebut cap) pertany a la línia
    # de les que sí en tenen, dins del mateix eix i amb el mateix nom de línia.
    linia_ids = {}
    for r in rows:
        if r["eix_id"] is None or not r["codi"] or not r["linia"]:
            continue
        m = CODI_PATTERN.match(str(r["codi"]).strip())
        if m:
            linia_ids.setdefault((r["eix_id"], r["linia"].strip()), f"E{m.group(1)}-A{m.group(2)}")

    for r in rows:
        where = f"fila {r['row']}"

        # Files sense EixId (p. ex. IMPLEMENTACIÓ) no formen part de l'estructura.
        if r["eix_id"] is None:
            continue

        if not isinstance(r["eix_id"], int) or r["eix_id"] < 1:
            report.error(f"{where}: EixId '{r['eix_id']}' no és un número enter positiu")
            continue

        codi = str(r["codi"]).strip() if r["codi"] else None
        label = codi or str(r["nom"])[:40]

        if not r["linia"] or not r["nom"] or not r["eix"]:
            report.error(f"{where}: {label} té l'eix, la línia o el nom buit")
            continue

        if codi:
            match = CODI_PATTERN.match(codi)
            if not match:
                report.error(f"{where}: el codi '{codi}' no segueix el patró E#-A#-I#")
                continue
            if int(match.group(1)) != r["eix_id"]:
                report.error(f"{where}: el codi {codi} és de l'eix {match.group(1)} però l'EixId és {r['eix_id']}")
                continue
            if codi in seen_codis:
                report.error(f"{where}: el codi {codi} ja s'ha fet servir a la fila {seen_codis[codi]}")
                continue
            seen_codis[codi] = r["row"]
            linia_id = f"E{match.group(1)}-A{match.group(2)}"
        else:
            # Intervenció nova, encara sense codi: es mostra igualment.
            linia_id = linia_ids.get((r["eix_id"], r["linia"].strip()))
            if linia_id is None:
                report.error(f"{where}: '{label}' no té codi i la seva línia no té cap intervenció amb codi")
                continue
            sense_codi += 1

        eix_name = sentence_case(r["eix"])
        eix = eixos.setdefault(r["eix_id"], {"id": r["eix_id"], "label": eix_name, "linies": {}})
        if eix["label"] != eix_name:
            report.error(f"{where}: l'EixId {r['eix_id']} té dos noms diferents: '{eix['label']}' i '{eix_name}'")

        linia = eix["linies"].setdefault(linia_id, {"id": linia_id, "label": r["linia"].strip(), "intervencions": []})
        if linia["label"] != r["linia"].strip():
            report.error(f"{where}: la línia {linia_id} té dos noms diferents: '{linia['label']}' i '{r['linia'].strip()}'")

        datawrapper = None
        if r["datawrapper"]:
            datawrapper = parse_datawrapper(r["datawrapper"])
            if datawrapper is None:
                report.error(f"{where}: no s'ha trobat cap URL a la cel·la de Datawrapper de {label}")
            elif not datawrapper["src"].startswith(DATAWRAPPER_HOST):
                report.warning(f"{where}: la URL de {label} no és de {DATAWRAPPER_HOST}")

        nom = str(r["nom"]).strip()
        if "PENDENT" in nom.upper():
            report.warning(f"{where}: {label} té una nota interna al nom ('{nom[-40:]}')")

        # `id` és el que fa servir la web per distingir intervencions: el codi
        # quan n'hi ha i, si no, un identificador provisional dins la línia.
        if codi:
            interv_id = codi
        else:
            nous_per_linia[linia_id] = nous_per_linia.get(linia_id, 0) + 1
            interv_id = f"{linia_id}-nou-{nous_per_linia[linia_id]}"

        linia["intervencions"].append(
            {
                "id": interv_id,
                "codi": codi,
                "nom": nom,
                "datawrapper": datawrapper,
                "fitxa": bool(codi) and f"{codi}.pdf" in fitxes,
            }
        )

    if sense_codi:
        report.warning(
            f"{sense_codi} intervencions sense CODI_PROPI (pendents de rebre'l): "
            "es mostren sense fitxa ni gràfic."
        )

    # Una línia (nom) no pot tenir dos codis A# ni al revés (dins d'un eix).
    for eix in eixos.values():
        names = {}
        for linia in eix["linies"].values():
            names.setdefault(linia["label"], []).append(linia["id"])
        for label, ids in names.items():
            if len(ids) > 1:
                report.error(f"eix {eix['id']}: la línia '{label}' surt amb dos codis: {', '.join(ids)}")

    return [
        {**eix, "linies": list(eix["linies"].values())}
        for _, eix in sorted(eixos.items())
    ]


def list_fitxes(folder, report):
    if not folder.is_dir():
        report.error(
            f"No es troba la carpeta de fitxes '{folder}'. Executa l'script des de "
            "l'arrel del projecte o indica-la amb --fitxes."
        )
        return set()
    return {p.name for p in folder.iterdir() if p.suffix.lower() == ".pdf"}


def run_intervencions(args, report):
    fitxes = list_fitxes(args.fitxes, report)
    rows = read_rows(args.excel, COLUMNS_INTERVENCIONS, report)
    eixos = build_intervencions(rows, fitxes, report)

    codis = {i["codi"] for e in eixos for l in e["linies"] for i in l["intervencions"] if i["codi"]}
    for pdf in sorted(fitxes):
        if pdf[:-4] not in codis:
            report.warning(f"El PDF '{pdf}' no correspon a cap intervenció (comprova el nom, també majúscules)")

    interventions = [i for e in eixos for l in e["linies"] for i in l["intervencions"]]
    print(f"Eixos: {len(eixos)} | Línies: {sum(len(e['linies']) for e in eixos)} | Intervencions: {len(interventions)}")
    print(f"Amb fitxa PDF: {sum(i['fitxa'] for i in interventions)} | Amb gràfic Datawrapper: {sum(bool(i['datawrapper']) for i in interventions)}")

    return eixos, "intervencions.json"


# ---------------------------------------------------------------------------
# objectius
# ---------------------------------------------------------------------------


def dedupe_labels(objectius):
    """Dos objectius amb el mateix text dins el mateix grup reben sufix
    -1/-2 (mai es fusionen), en l'ordre en què surten a l'Excel."""
    counts = {}
    for o in objectius:
        counts[o["label"]] = counts.get(o["label"], 0) + 1
    seen = {}
    for o in objectius:
        label = o["label"]
        if counts[label] > 1:
            seen[label] = seen.get(label, 0) + 1
            o["label"] = f"{label} ({seen[label]})"


def build_objectius(rows, report):
    ids = {nom: i for i, nom in OBJECTIUS_GENERALS.items()}
    grups = {}  # id -> grup amb els seus objectius
    totals = Counter(r["numero"] for r in rows)
    seen = Counter()

    for r in rows:
        where = f"fila {r['row']}"
        numero = r["numero"]
        grup_nom = str(r["grup"]).strip() if r["grup"] else None

        if not isinstance(numero, int):
            report.error(f"{where}: 'Número indicador' ha de ser un número enter")
            continue
        if grup_nom not in ids:
            report.error(f"{where}: '{grup_nom}' no és cap dels 4 objectius generals")
            continue
        if not r["objectiu"] or not r["indicador"]:
            report.error(f"{where}: falta el text de l'objectiu o de l'indicador")
            continue

        # Un número amb dos indicadors es distingeix com a "18.1" i "18.2".
        seen[numero] += 1
        grup = grups.setdefault(ids[grup_nom], {"id": ids[grup_nom], "label": grup_nom, "objectius": []})
        grup["objectius"].append(
            {
                "numero": f"{numero}.{seen[numero]}" if totals[numero] > 1 else str(numero),
                "label": str(r["objectiu"]).strip(),
                "indicador": str(r["indicador"]).strip(),
                "font": str(r["font"]).strip() if r["font"] else "Pendent",
                # Indicadors de població infantil: les visualitzacions diuen
                # "Nenes / Nens" en comptes de "Dones / Homes".
                **({"infantil": True} if r["infantil"] == "Sí" else {}),
            }
        )

    for grup in grups.values():
        dedupe_labels(grup["objectius"])

    return [grups[i] for i in sorted(grups)]


def run_objectius(args, report):
    grups = build_objectius(read_rows(args.excel, COLUMNS_OBJECTIUS, report), report)

    objectius = [o for g in grups for o in g["objectius"]]
    print(f"Grups: {len(grups)} | Objectius: {len(objectius)}")
    print(f"Amb Font pendent: {sum(o['font'] == 'Pendent' for o in objectius)}")

    return grups, "objectius.json"


# ---------------------------------------------------------------------------
# textos
# ---------------------------------------------------------------------------

HEX_COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")
EMPHASIS = re.compile(r"\*(.+?)\*", re.DOTALL)


def cell_text(value):
    """El text d'una cel·la: sense espais sobrants i amb l'espai davant del %
    no separable (que el % no quedi sol al principi d'una línia)."""
    if value is None:
        return ""
    if isinstance(value, float):
        # Un número escrit a una cel·la de text (p. ex. 84,4): coma decimal.
        value = f"{value:.1f}".replace(".", ",") if value == int(value) else f"{value:g}".replace(".", ",")
    return re.sub(r" %", "\u00a0%", str(value).strip())


def description_html(value):
    """Descripció amb cursiva: *text* -> <em>text</em>. La resta es mostra tal
    qual (els signes < > & s'escapen, així no es trenca res)."""
    return EMPHASIS.sub(r"<em>\1</em>", html.escape(cell_text(value), quote=False))


def icon_exists(name):
    return any((ICONES.parent / folder / f"{name}.svg").is_file() for folder in ("material", "Lucide"))


def build_bombolles(rows, sheet, report):
    bombolles, seen = [], set()
    for r in rows:
        where = f"pestanya «{sheet}», fila {r['row']}"
        if not isinstance(r["id"], (int, float)) or r["id"] != int(r["id"]):
            report.error(f"{where}: l'Id ha de ser un número enter")
            continue
        number = int(r["id"])
        if number in seen:
            report.error(f"{where}: l'Id {number} està repetit")
            continue
        seen.add(number)

        stat, label = cell_text(r["stat"]), cell_text(r["label"])
        icon, color, size = cell_text(r["icon"]), cell_text(r["color"]), cell_text(r["size"])
        if not stat or not label:
            report.error(f"{where}: falta l'estadística o el títol del gràfic")
        if not icon_exists(icon):
            report.error(f"{where}: la icona «{icon}» no existeix (columna Icona, no s'hauria de tocar)")
        if not HEX_COLOR.match(color):
            report.error(f"{where}: el color «{color}» no és vàlid (columna Color, no s'hauria de tocar)")
        if size not in ("sm", "lg"):
            report.error(f"{where}: la mida «{size}» ha de ser sm o lg (columna Mida, no s'hauria de tocar)")

        bubble = {"id": number, "color": color, "size": size, "icon": icon, "stat": stat}
        if cell_text(r["unit"]):
            bubble["unit"] = cell_text(r["unit"])
        bubble["text"] = cell_text(r["text"])
        bubble["label"] = label
        if cell_text(r["description"]):
            bubble["description"] = description_html(r["description"])
        if cell_text(r["datawrapper"]):
            chart = parse_datawrapper(cell_text(r["datawrapper"]))
            if not chart:
                report.error(f"{where}: no s'ha trobat cap enllaç a «Link Datawrapper»")
            else:
                if not chart["src"].startswith(DATAWRAPPER_HOST):
                    report.warning(f"{where}: l'enllaç no és de {DATAWRAPPER_HOST}")
                bubble["datawrapper"] = {"src": chart["src"], "height": chart["height"] or 400}
        bombolles.append(bubble)
    return bombolles


def build_pagines(rows, sheet, report):
    textos = {}
    for r in rows:
        where = f"pestanya «{sheet}», fila {r['row']}"
        clau = cell_text(r["clau"])
        if not clau:
            report.error(f"{where}: falta la clau")
            continue
        if clau in textos:
            report.error(f"{where}: la clau «{clau}» està repetida")
            continue
        # Salts de línia: es conserven (els components els respecten).
        text = re.sub(r" %", "\u00a0%", str(r["text"]).strip()) if r["text"] is not None else ""
        if not text:
            report.error(f"{where}: el text de «{clau}» està buit")
            continue
        textos[clau] = text
    return textos


def build_comptadors(rows, report):
    comptadors = {}
    for r in rows:
        where = f"pestanya «{PESTANYA_COMPTADORS}», fila {r['row']}"
        clau = cell_text(r["clau"])
        value = r["valor"]
        if isinstance(value, str):
            try:
                value = float(value.replace(",", "."))
            except ValueError:
                value = None
        if not clau or not isinstance(value, (int, float)):
            report.error(f"{where}: falta la clau o el valor no és un número")
            continue
        if clau in comptadors:
            report.error(f"{where}: la clau «{clau}» està repetida")
            continue
        decimals = r["decimals"] if isinstance(r["decimals"], (int, float)) else 0
        suffix = cell_text(r["sufix"])
        comptadors[clau] = {
            "valor": int(value) if value == int(value) else value,
            "decimals": int(decimals),
            # Davant del % hi va sempre un espai no separable.
            "sufix": ("\u00a0" + suffix) if suffix.startswith("%") else suffix,
            "etiqueta": cell_text(r["etiqueta"]),
        }
    return comptadors


def run_textos(args, report):
    bombolles = {
        key: build_bombolles(read_rows(args.excel, COLUMNS_BOMBOLLES, report, sheet), sheet, report)
        for sheet, key in PESTANYES_BOMBOLLES.items()
    }
    pagines = {
        key: build_pagines(read_rows(args.excel, COLUMNS_TEXTOS, report, sheet), sheet, report)
        for sheet, key in PESTANYES_TEXTOS.items()
    }
    comptadors = build_comptadors(
        read_rows(args.excel, COLUMNS_COMPTADORS, report, PESTANYA_COMPTADORS), report
    )

    print(f"Bombolles: {sum(len(b) for b in bombolles.values())} | Textos: {sum(len(p) for p in pagines.values())} | Comptadors: {len(comptadors)}")
    return {"bombolles": bombolles, "pagines": pagines, "comptadors": comptadors}, "textos.json"


# ---------------------------------------------------------------------------

RUNNERS = {"intervencions": run_intervencions, "objectius": run_objectius, "textos": run_textos}
EXCEL_PER_DEFECTE = {
    "intervencions": "intervencions.xlsx",
    "objectius": "objectius.xlsx",
    "textos": "textos_web.xlsx",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("target", nargs="?", choices=list(RUNNERS), help="sense indicar-lo, es generen els tres")
    parser.add_argument("excel", nargs="?", type=Path)
    parser.add_argument("--fitxes", type=Path, default=Path("static/fitxes"))
    parser.add_argument("--out", type=Path, default=Path("src/lib/data/Processed"))
    parser.add_argument("--contingut", type=Path, default=Path("contingut"))
    args = parser.parse_args()

    if args.target and not args.excel:
        parser.error("indica l'Excel (o executa l'script sense arguments per usar la carpeta contingut/)")

    report = Report()
    results = []
    for target in [args.target] if args.target else RUNNERS:
        if not args.target:
            args.excel = args.contingut / EXCEL_PER_DEFECTE[target]
            if not args.excel.is_file():
                report.error(f"No es troba l'Excel '{args.excel}'")
                continue
            print(f"\n== {args.excel}")
        results.append(RUNNERS[target](args, report))

    report.print()
    if report.errors:
        print("\nNo s'ha generat cap fitxer: corregeix els errors a l'Excel i torna-ho a provar.")
        sys.exit(1)

    for data, filename in results:
        output = args.out / filename
        output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"\nGenerat: {output}")


if __name__ == "__main__":
    main()
