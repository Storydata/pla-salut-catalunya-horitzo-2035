// Què té cada indicador, deduït del seu CSV: any, unitat i quines vistes es
// poden dibuixar. Cada vista s'activa sola quan el CSV en porta les dades.
import * as d3 from "d3";
import { fmtPct, sexName } from "./chartHelpers";

export const NO_TERRITORY_MESSAGE = "Dades no desagregades per territori.";
export const NO_BREAKDOWN_MESSAGE =
  "Dades no desagregades per edat, nivell d’estudis, classe social ni origen.";
export const NO_PROFILE_MESSAGE =
  "Aquest indicador no permet filtrar per perfil.";
// "dones" -> "de dones"; "homes" -> "d’homes"; "nens" -> "de nens".
const sexOnlyMessage = (sexe, infantil) => {
  const name = sexName(sexe, infantil, true).toLowerCase();
  return `Aquest indicador només té dades ${name.startsWith("h") ? "d’" : "de "}${name}.`;
};

const hasValue = (d) => typeof d.Indicador === "number" && d.Indicador > 0;

export function describeIndicator(rows) {
  const valid = rows.filter(hasValue);
  const year = d3.max(valid, (d) => +d.Any) ?? 2025;
  const unit = rows[0]?.Unitat_mida;
  // Indicador de població infantil: els sexes es diuen "Nenes" / "Nens".
  const infantil = Boolean(rows[0]?.Infantil);
  const sexes = ["Dona", "Home", "Tots"].filter((sexe) =>
    valid.some((d) => d.Sexe === sexe),
  );
  // Anys que agrupa la xifra de Catalunya ("2022-2025" si en són quatre).
  const total = valid.find((d) => +d.Any === year && d.Regio === "Catalunya");
  const years = (total?.Periode ?? "").match(/\d{4}/g) ?? [];
  return {
    year,
    period: years.length > 1 ? `${years[0]}-${years.at(-1)}` : year,
    unit,
    isSurvey: Boolean(rows[0]?.Font?.startsWith("Enquesta de salut")),
    sexes,
    infantil,
    sexOnlyMessage:
      sexes.length === 1 && sexes[0] !== "Tots"
        ? sexOnlyMessage(sexes[0], infantil)
        : null,
    hasTerritory: valid.some((d) => +d.Any === year && d.Regio !== "Catalunya"),
    hasBreakdown: valid.some(
      (d) =>
        d.Edat !== "Tots" ||
        d.Estudis !== "Tots" ||
        d.Classe !== "Tots" ||
        d.Origen !== "Tots",
    ),
    // La vista de perfil dibuixa 100 persones: només serveix per a percentatges
    // amb mostra.
    hasProfile: unit === "%" && valid.some((d) => d.Muestra > 0),
  };
}

const fmtCount = d3.formatLocale({
  decimal: ",",
  thousands: ".",
  grouping: [3],
  currency: ["", ""],
}).format(",.0f");

// Els recomptes van sense decimals; la resta, amb un.
export const fmtValue = (value, unit) =>
  unit === "nombre de morts" ? fmtCount(value) : fmtPct(value);

// Valor amb la unitat al darrere quan cal per llegir-lo ("84,4 anys"). Les
// taxes i els recomptes ja la porten al nom de l'indicador.
export const fmtWithUnit = (value, unit) =>
  unit === "anys" || unit === "%"
    ? `${fmtValue(value, unit)} ${unit}`
    : fmtValue(value, unit);

// Sufix de les marques dels eixos: només els percentatges.
export const axisSuffix = (unit) => (unit === "%" ? "\u00a0%" : "");
