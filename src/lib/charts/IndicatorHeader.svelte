<script>
  // Shared three-layer header (title, legend, big number) shown above the
  // section tabs so switching views never shifts the layout.
  import Legend from "$lib/charts/Legend.svelte";
  import { lineChartLegendColors } from "./chartHelpers";
  import { fmtWithUnit } from "./indicatorMeta";

  // Any, unitat i sexes amb dades (`describeIndicator`).
  export let info;

  export let value = undefined;
  export let showTotal = true;
  export let showTotalCategoria = true;
  export let valueColor = "#2E3A59";
  export let showInfoIcon = true;
  export let compact = false;
  export let showValue = true;
  // Llegenda amb els colors del gràfic d'evolució.
  export let evolucio = false;
  // Name of the indicator the value belongs to ("% de persones de 15 anys i més
  // amb ansietat lleu"). By default it is written next to the value, on the
  // same line, so the two read as one sentence; with `indicatorBelow` it goes
  // under the value.
  export let indicatorName = undefined;
  export let indicatorBelow = false;

  $: hasValue = value !== undefined && value !== null && value !== "";
  $: isNumeric = hasValue && !Number.isNaN(+value);
</script>

<div class="flex flex-col">
  <!-- Una evolució no té un únic any: no porta aquest text. -->
  {#if !evolucio}
    <h3 class="text-[#1B4853] text-sm font-bold flex justify-center">
      ANY {info.period}
    </h3>
  {/if}
  <div class="flex flex-wrap justify-center gap-1 md:gap-5">
    <Legend
      sexes={info.sexes}
      infantil={info.infantil}
      showTotal={showTotal && info.sexes.includes("Tots")}
      showTotalCategoria={showTotalCategoria && info.sexes.includes("Tots")}
      colors={evolucio ? lineChartLegendColors : undefined}
      infoText={showInfoIcon && info.isSurvey
        ? "Els resultats estan ponderats seguint la metodologia de l’Enquesta de Salut de Catalunya"
        : ""}
    />
  </div>
  {#if showValue}
    <div
      class="flex flex-col items-center {compact
        ? 'mt-0 mb-0 min-h-[48px]'
        : 'mt-1 mb-1 min-h-[65px]'}"
    >
    {#if hasValue}
      <!-- The name stays on one line beside the value while both fit; when
           they don't (narrow screen, or the long "no data" message in place of
           the value) it goes under the value, centred, still in one piece. -->
      <div
        class="flex px-4 text-center {indicatorBelow
          ? 'flex-col items-center'
          : 'flex-wrap items-baseline justify-center gap-x-2'}"
      >
        <span
          style="color: {valueColor}"
          class="font-semibold leading-tight {isNumeric
            ? 'text-4xl'
            : 'text-2xl py-1'}"
        >
          {isNumeric ? fmtWithUnit(value, info.unit) : value}
        </span>
        {#if indicatorName}
          <span
            class="font-['Inter',sans-serif] text-[12px] md:text-[14px] font-medium leading-snug text-[#2E3A59]"
          >
            {indicatorName}
          </span>
        {/if}
      </div>
    {/if}
    </div>
  {/if}
</div>
