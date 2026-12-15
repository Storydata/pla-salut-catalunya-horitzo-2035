<script>
  import InfoPopover from "./InfoPopover.svelte";
  import { sexName } from "./chartHelpers";

  export let sexes = ["Dona", "Home"];
  // Indicador de població infantil: "Nenes" / "Nens" en lloc de "Dones" / "Homes".
  export let infantil = false;
  export let showTotal = true;
  export let showTotalCategoria = false;
  const DEFAULT_COLORS = {
    dones: "#754480",
    homes: "#26AAAA",
    total: "#2E3A59",
    totalCategoria: "#FF9671",
  };
  // Colors de cada línia; sense valor, els de la resta de vistes.
  export let colors = undefined;
  $: palette = colors ?? DEFAULT_COLORS;
  // When set, an info icon appears after the legend; clicking it toggles this text.
  export let infoText = "";
</script>

<!-- This row shows the little color legend for the chart. -->
<div
  class="flex flex-row items-center md:items-center gap-3 px-0 justify-center"
>
  <!-- Woman -->
  {#if sexes.includes("Dona")}
    <div class="flex items-center gap-1.5">
      <span
        class="h-[3px] w-5 rounded-full"
        style="background-color: {palette.dones}"
      ></span>
      <span class="text-[#3F3F46] font-inter text-[13px]">{sexName("Dona", infantil, true)}</span>
    </div>
  {/if}

  <!-- Men -->
  {#if sexes.includes("Home")}
    <div class="flex items-center gap-1.5">
      <span
        class="h-[3px] w-5 rounded-full"
        style="background-color: {palette.homes}"
      ></span>
      <span class="text-[#3F3F46] font-inter text-[13px]">{sexName("Home", infantil, true)}</span>
    </div>
  {/if}

  <!-- Total -->
  {#if showTotal === true}
    <div class="flex items-center gap-1.5">
      <span
        class="h-[3px] w-5 rounded-full"
        style="background-color: {palette.total}"
      ></span>
      <span class="text-[#3F3F46] font-inter text-[13px]">Total</span>
    </div>
  {/if}

  <!-- Total per category (only on pages that show both totals) -->
  {#if showTotalCategoria === true}
    <div class="flex items-center gap-1.5">
      <span
        class="h-[3px] w-5 rounded-full"
        style="background-color: {palette.totalCategoria}"
      ></span>
      <span class="text-[#3F3F46] font-inter text-[13px]">Total/categoria</span>
    </div>
  {/if}

  <!-- Info icon with click-to-open popover -->
  {#if infoText}
    <InfoPopover text={infoText} />
  {/if}
</div>
