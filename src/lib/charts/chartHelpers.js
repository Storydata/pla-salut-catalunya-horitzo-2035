import * as d3 from "d3";

export const sexes = ["Dona", "Home", "Tots"];

const colorMap = {
  Dona: "#754480",
  Home: "#26AAAA",
  Tots: "#FF9671",
};

export const getColor = (sex) => colorMap[sex];
export const getColorLabel = getColor;

// Com es diu cada sexe a la pantalla. Les dades i els filtres sempre porten
// "Dona" / "Home"; als indicadors de població infantil es mostren com a
// "Nena" / "Nen".
const SEX_NAMES = {
  Dona: { singular: "Dona", plural: "Dones" },
  Home: { singular: "Home", plural: "Homes" },
};
const CHILD_SEX_NAMES = {
  Dona: { singular: "Nena", plural: "Nenes" },
  Home: { singular: "Nen", plural: "Nens" },
};
export const sexName = (sexe, infantil = false, plural = false) =>
  (infantil ? CHILD_SEX_NAMES : SEX_NAMES)[sexe][plural ? "plural" : "singular"];

// El valor intern "Tots" (a les dades i als filtres) es mostra com a "Total".
export const displayLabel = (value, infantil = false) => {
  if (typeof value !== "string") return value;
  if (infantil && value in CHILD_SEX_NAMES) return sexName(value, true);
  return value.replace(/^Tots\b/, "Total");
};

export const lineChartButtonClasses = {
  active:
    "!bg-[#2E3A59] !text-white !border-transparent hover:!bg-[#2E3A59] hover:!text-white focus:!text-white focus-visible:!text-white active:!text-white",
  inactive:
    "!bg-[#F1F3F6] !text-[#828898] !border-transparent hover:!bg-[#E4E7EC] hover:!text-[#828898]",
};

const filterSelectBase =
  "px-3 py-1.5 text-sm font-medium rounded-lg border-none cursor-pointer focus:outline-none focus:ring-0";

export const filterSelectClasses = {
  active: `${filterSelectBase} bg-[#2E3A59] text-white`,
  inactive: `${filterSelectBase} bg-[#F1F3F6] text-[#828898] hover:bg-[#E4E7EC]`,
};

export const lineChartSvgColors = {
  gridStroke: "#b9b8bb",
  axisStroke: "#8b898e",
  textFill: "#4C4F51",
  // Nom de la categoria al final de cada línia.
  categoryLabel: "#333333",
  labelBackground: "white",
  differencePositive: "#2ecc71",
  differenceNegative: "#ea4d50",
  differenceNeutral: "#999",
  // Thin line joining a value to the point it belongs to.
  leaderStroke: "#a3a3a3",
};

// Colors del gràfic d'evolució (taula "COLORS EIXOS DESIGUALTAT GRÀFICS").
const lineChartSexeColors = {
  Tots: "#2E3A59",
  Dona: "#754480",
  Home: "#26aaaa",
};

// Lightest tone first: youngest, lowest class, lowest studies.
const lineChartCategoryOrderings = {
  Edat: ["0-14", "15-44", "45-64", "65 i més"],
  ClasseSocial: ["Baixa", "Mitjana", "Alta"],
  Estudis: ["Primària", "Secundària", "Universitat"],
};

// Total de l'indicador (no diferenciat per sexe) a les vistes per edat, classe
// social i estudis, quan hi ha un sexe triat.
const lineChartSubtotalColor = "#2E3A59";

// Les línies de cada categoria (edat, classe social, estudis) són una
// gradació d'aquest taronja corall; és el color de "Total/categoria" a la llegenda.
const lineChartCategoryColor = "#ff7c00";

// Sense sexe triat, cada eix té la seva paleta (de més clar a més fosc, com
// `lineChartCategoryOrderings`). Edat té fins a 4 grups: si n'hi ha menys, no
// s'usa el més fosc (#720000).
const lineChartTotsPalettes = {
  Edat: ["#fabf41", "#ff7c00", "#EA4D50", "#720000"],
  ClasseSocial: ["#fabf41", "#ff7c00", "#EA4D50"],
  Estudis: ["#fabf41", "#ff7c00", "#EA4D50"],
};

const lineChartCategoryRamps = {
  Dona: ["#C8B4CC", "#AC8FB3", "#754480"],
  // Adaptació de la paleta per millorar la llegibilitat: #badcdc, #76c4c4 i
  // #169995 (turquesa, de més clar a més fosc).
  Home: ["#badcdc", "#76c4c4", "#169995"],
};

// Colors de la llegenda quan acompanya aquest gràfic.
export const lineChartLegendColors = {
  dones: lineChartSexeColors.Dona,
  homes: lineChartSexeColors.Home,
  total: lineChartSexeColors.Tots,
  totalCategoria: lineChartCategoryColor,
};

// Categories d'un eix de desigualtat (sense el total) en l'ordre de la gradació,
// per a la llegenda del gràfic d'evolució.
export const sortCategories = (filterType, names) => {
  const order = lineChartCategoryOrderings[filterType] ?? [];
  const position = (name) => {
    const index = order.indexOf(name);
    return index === -1 ? order.length : index;
  };
  return names.filter((name) => name !== "Tots").sort((a, b) => position(a) - position(b));
};

export const getLineColor = (name, sexe, filterType, groupField, categories) => {
  if (groupField === "Sexe") return lineChartSexeColors[name];

  // A "Tots" line is the grand total when no sex is picked, a subtotal otherwise.
  if (name === "Tots")
    return sexe === "Tots" ? lineChartSexeColors.Tots : lineChartSubtotalColor;

  // Posició de la categoria entre les que hi ha a les dades (de més clar a més fosc).
  const ordering = lineChartCategoryOrderings[filterType] ?? categories;
  const present = ordering.filter((category) => categories.includes(category));
  const position = Math.max(0, present.indexOf(name));

  const palette =
    sexe === "Tots"
      ? lineChartTotsPalettes[filterType]
      : (lineChartCategoryRamps[sexe] ?? lineChartCategoryRamps.Home);
  return palette[Math.min(position, palette.length - 1)];
};

// Line colors double as end-label text; clamp lightness so pale hues stay readable on white
export const getLineLabelColor = (color) => {
  const lab = d3.lab(color);
  if (lab.l > 55) lab.l = 55;
  return lab.formatHex();
};

// Space between two groups of bars (Per edat, Per Territori...), as the
// `padding` of their d3 band scale: the share of a group's height left empty
// around it. 0.14 leaves ~8px of visible white between the last bar of a group
// and the first of the next one (the thinner "Tots" bar adds ~2px of its own).
export const BAR_GROUP_PADDING = 0.14;

// Height a band scale with that padding needs for `count` groups of
// `groupHeight` px each, so the chart's height follows its content and a
// tighter padding makes the chart shorter instead of fatter.
export const barGroupsExtent = (count, groupHeight) =>
  count > 0
    ? (groupHeight * (count + BAR_GROUP_PADDING)) / (1 - BAR_GROUP_PADDING)
    : 0;

export const BAR_CHART_CONFIG = {
  width: 1100,
  height: 360,
  margin: { top: 60, right: 0, bottom: 70, left: 40 },
};

//Make a dot appear as comma
export const fmtPct = (value) =>
  value === undefined || value === null || Number.isNaN(+value)
    ? ""
    : d3.format(".1f")(+value).replace(".", ",");
