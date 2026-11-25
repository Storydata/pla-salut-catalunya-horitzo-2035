<script>
  import InfoPopover from "./InfoPopover.svelte";

  export let showTotal = true;
  export let showTotalCategoria = false;
  // Colors de cada línia (per defecte, els de la resta de vistes).
  export let colors = {
    dones: "#754480",
    homes: "#26AAAA",
    total: "#2E3A59",
    totalCategoria: "#FF9671",
  };
  // When set, an info icon appears after the legend; clicking it toggles this text.
  export let infoText = "";
</script>

<!-- This row shows the little color legend for the chart. -->
<div
  class="flex flex-row items-center md:items-center gap-3 px-0 justify-center"
>
  <!-- Woman -->
  <div class="flex items-center gap-1.5">
    <span
      class="h-[3px] w-5 rounded-full"
      style="background-color: {colors.dones}"
    ></span>
    <span class="text-[#3F3F46] font-inter text-[11px]">Dones</span>
  </div>

  <!-- Men -->
  <div class="flex items-center gap-1.5">
    <span
      class="h-[3px] w-5 rounded-full"
      style="background-color: {colors.homes}"
    ></span>
    <span class="text-[#3F3F46] font-inter text-[11px]">Homes</span>
  </div>

  <!-- Total -->
  {#if showTotal === true}
    <div class="flex items-center gap-1.5">
      <span
        class="h-[3px] w-5 rounded-full"
        style="background-color: {colors.total}"
      ></span>
      <span class="text-[#3F3F46] font-inter text-[11px]">Total</span>
    </div>
  {/if}

  <!-- Total per category (only on pages that show both totals) -->
  {#if showTotalCategoria === true}
    <div class="flex items-center gap-1.5">
      <span
        class="h-[3px] w-5 rounded-full"
        style="background-color: {colors.totalCategoria}"
      ></span>
      <span class="text-[#3F3F46] font-inter text-[11px]">Total/categoria</span>
    </div>
  {/if}

  <!-- Info icon with click-to-open popover -->
  {#if infoText}
    <InfoPopover text={infoText} />
  {/if}
</div>
