<script>
  import MapDones from "./MapDones.svelte";
  import MapHomes from "./MapHomes.svelte";
  import Legend from "$lib/charts/Dades_generals/LegendMap.svelte";
  import { DONES_PALETTE, HOMES_PALETTE } from "./colorPalettes.js";
  import { sexName } from "$lib/charts/chartHelpers";

  export let dataRaw = [];
  export let info;

  $: showDones = info.sexes.includes("Dona");
  $: showHomes = info.sexes.includes("Home");
</script>

<div class="flex flex-col w-full">
  <div
    class="flex flex-row flex-wrap items-center justify-center gap-x-3 gap-y-1 mt-[5px]"
  >
    <div class="flex flex-row items-center">
      <span
        class="mr-1.5 text-right text-xs leading-tight text-[#3F3F46]"
        >Valor<br />més baix</span
      >
      <div class="flex flex-col gap-px">
        {#if showDones}
          <Legend colors={DONES_PALETTE.colors} />
        {/if}
        {#if showHomes}
          <Legend colors={HOMES_PALETTE.colors} />
        {/if}
      </div>
      <span
        class="ml-1.5 text-xs leading-tight text-[#3F3F46]"
        >Valor<br />més alt</span
      >
    </div>
    <div class="flex flex-row items-center">
      <div
        class="w-[0.7em] h-[0.7em] rounded-full mr-1.5"
        style="background-color: #E8EDF2; border: 1px solid #A8B6C4"
      />
      <span class="text-xs leading-tight text-[#3F3F46]">Sense<br />dades</span>
    </div>
  </div>
  <p class="text-[#8B898E] text-[10px] tracking-wide text-center mt-1 mb-[3px]">
    PASSA PER DAMUNT PER VEURE LES DADES
  </p>

  <!-- Al mòbil, un mapa sota l'altre: de costat les comarques no es
       distingeixen. La caixa fa les proporcions de la silueta (205 x 200), així
       les siluetes queden a uns 37px l’una de l’altra. -->
  <div class="flex flex-col items-center sm:flex-row sm:justify-center sm:gap-[35px]">
    {#if showDones}
      <div class="w-full min-w-0 max-w-[250px] lg:max-w-[205px]">
        <MapDones {dataRaw} {info} colorPalette={DONES_PALETTE} />
        <h3 class="text-[#616161] text-sm text-center">{sexName("Dona", info.infantil, true)}</h3>
      </div>
    {/if}
    {#if showHomes}
      <div class="w-full min-w-0 max-w-[250px] lg:max-w-[205px]">
        <MapHomes {dataRaw} {info} colorPalette={HOMES_PALETTE} />
        <h3 class="text-[#616161] text-sm text-center">{sexName("Home", info.infantil, true)}</h3>
      </div>
    {/if}
  </div>
</div>
