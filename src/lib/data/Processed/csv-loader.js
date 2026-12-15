import * as d3 from "d3";
import objectius from "./objectius.json";

// Dades dels indicadors: els CSV tal com els envia el client, dins la carpeta
// del seu Objectiu de salut. El nom del fitxer comença pel número de
// l'indicador al glossari: "5. Taxa de mortalitat….csv" és l'objectiu 5. Quan un
// número té dos indicadors, els fitxers comencen per "18.1. " i "18.2. ".
// Els indicadors de l'ESCA porten a més un fitxer "… - perfil.csv" (quatre anys
// agrupats) per a "Filtra per veure un perfil"; la resta fan servir el mateix
// fitxer a totes les pestanyes.
// Per afegir o actualitzar dades només cal deixar el CSV a la seva carpeta.
const files = import.meta.glob("./*/[0-9]*.csv", {
  query: "?raw",
  import: "default",
  eager: true,
});

const FILE_NAME = /\/(\d+(?:\.\d+)?)\. [^/]*?( - perfil)?\.csv$/;

// Codis del CSV -> etiquetes de les visualitzacions. SEXE arriba com a 0/1 o
// com a M/F segons la font.
const SEXES = { 0: "Home", 1: "Dona", M: "Home", F: "Dona", All: "Tots" };
const AGES = {
  E014: "0-14",
  E1544: "15-44",
  E4564: "45-64",
  E65M: "65 i més",
};
const STUDIES = { P: "Primària", S: "Secundària", U: "Universitat" };
const CLASSES = { I: "Alta", II: "Mitjana", III: "Baixa" };
// "Si": país de naixement amb un nivell d'ingressos alt.
const ORIGINS = { 0: "No", 1: "Si" };

// Indicadors sobre nadons (lactància als 6 mesos i vacunació a l'any): el CSV
// no en porta l'edat i el perfil només ha de dibuixar figures de nadó.
const BABY_INDICATORS = new Set(["16", "38"]);

// Dades del glossari, per als CSV que no porten les columnes UNITAT_MIDA i FONT.
const glossary = new Map(
  objectius.flatMap((group) =>
    group.objectius.map(({ numero, indicador, font, infantil }) => [
      numero,
      {
        unit: indicador.startsWith("%") ? "%" : "/100.000 hab.",
        font,
        infantil: Boolean(infantil),
      },
    ]),
  ),
);

// "All" (o la columna absent) és el total.
const label = (labels, value) =>
  !value || value === "All" ? "Tots" : (labels[value] ?? value);
const toNumber = (value) =>
  !value || value === "NA" ? null : Number(value.replace(",", "."));

function parseRows(text, number) {
  const defaults = glossary.get(number);
  const clean = text.replace(/^﻿/, "");
  // Separador ";" (amb coma decimal) o "," (amb punt decimal).
  const delimiter = clean.slice(0, clean.indexOf("\n")).includes(";")
    ? ";"
    : ",";
  const rows = d3
    .dsvFormat(delimiter)
    .parse(clean)
    // Sense les files buides ni les d'estudis "A", que mai tenen valor.
    .filter((r) => r.RS && r.ESTUDIS !== "A");

  // Els indicadors infantils tenen un sol grup d'edat, que fa de total.
  const onlyAge = rows.every((r) => r.EDAT !== "All") ? rows[0]?.EDAT : null;
  const ageLabel = (age) => {
    if (BABY_INDICATORS.has(number)) return "Tots (nadons)";
    return age === onlyAge ? `Tots (${AGES[age]})` : label(AGES, age);
  };

  return rows.map((r) => ({
    Any: Number(r.ANY),
    // Anys que agrupa la xifra ("2022-2023-2024-2025" a les de quatre anys).
    Periode: r.ANY_ALL,
    // Els noms de les regions han de coincidir amb els del mapa (apòstrof ’).
    Regio: r.RS === "All" ? "Catalunya" : r.RS.replace("'", "’"),
    Edat: r.EDAT === onlyAge ? "Tots" : label(AGES, r.EDAT),
    Edat_label: ageLabel(r.EDAT),
    Sexe: SEXES[r.SEXE],
    Estudis: label(STUDIES, r.ESTUDIS),
    Classe: label(CLASSES, r.CLASSE),
    Origen: label(ORIGINS, r.ORIGEN),
    Indicador: toNumber(r.R),
    Muestra: toNumber(r.N),
    Tasa: toNumber(r.E), // marge d'error
    Unitat_mida: r.UNITAT_MIDA || defaults?.unit,
    Font: r.FONT || defaults?.font,
    // Indicador de població infantil (marcat al glossari): "Nenes / Nens".
    Infantil: defaults?.infantil ?? false,
  }));
}

// `indicators` (totes les pestanyes) i `profiles` ("Filtra per veure un
// perfil"), tots dos amb el número de l'indicador com a clau.
export function loadIndicators() {
  const indicators = {};
  const profiles = {};
  for (const [path, text] of Object.entries(files)) {
    const [, number, isProfile] = path.match(FILE_NAME) ?? [];
    if (!number) {
      console.warn(`Nom de CSV sense número d’indicador: ${path}`);
      continue;
    }
    const target = isProfile ? profiles : indicators;
    target[number] = parseRows(text, number);
  }
  // Fora de l'ESCA no cal agrupar anys: el perfil surt del mateix fitxer.
  for (const [number, rows] of Object.entries(indicators)) {
    if (!rows[0]?.Font?.startsWith("Enquesta de salut")) {
      profiles[number] ??= rows;
    }
  }
  return { indicators, profiles };
}
