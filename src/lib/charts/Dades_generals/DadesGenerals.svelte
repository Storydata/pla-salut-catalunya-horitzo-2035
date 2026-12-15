<script>
  import IndicatorHeader from "$lib/charts/IndicatorHeader.svelte";
  import Bars_Groups from "$lib/charts/Dades_generals/Bars_Groups.svelte";
  import Territori from "$lib/charts/Dades_generals/Territori.svelte";
  import Bars_Origen from "$lib/charts/Dades_generals/Bars_Origen.svelte";
  import Bars_Regio from "./Bars_Regio.svelte";
  import { objectiuIndicadorStore } from "$lib/stores/stores";
  import NoData from "$lib/charts/NoData.svelte";
  import {
    describeIndicator,
    NO_BREAKDOWN_MESSAGE,
    NO_TERRITORY_MESSAGE,
  } from "$lib/charts/indicatorMeta";

  export let dataRaw = [];
  export let headerValue = undefined;

  $: info = describeIndicator(dataRaw);
</script>

<!-- La columna central (mapes) fa com a màxim 480px, el just per als dos mapes, i és la que s’encongeix.
     Les laterals no baixen de l'ample en què es llegeixen; la de la dreta, amb
     els noms de les regions, en necessita més. -->
<div
  class="flex flex-col lg:grid lg:grid-cols-[minmax(12.5rem,1fr)_minmax(0,480px)_minmax(20rem,1fr)]"
>
  <div>
    {#if info.hasBreakdown}
      <Bars_Groups {dataRaw} {info} />
    {:else}
      <NoData text={NO_BREAKDOWN_MESSAGE} />
    {/if}
  </div>
  <div>
    <IndicatorHeader
      {info}
      showTotalCategoria={info.hasTerritory || info.hasBreakdown}
      value={headerValue}
      indicatorName={$objectiuIndicadorStore ?? undefined}
      indicatorBelow
    />
    {#if info.sexOnlyMessage}
      <NoData text={info.sexOnlyMessage} />
    {/if}
    {#if info.hasTerritory}
      <Territori {dataRaw} {info} />
    {:else}
      <NoData text={NO_TERRITORY_MESSAGE} />
    {/if}
    {#if info.hasBreakdown}
      <Bars_Origen {dataRaw} {info} />
    {/if}
  </div>
  <div>
    {#if info.hasTerritory}
      <p class="text-[#1B4853] text-sm font-bold mb-1 mt-1">Per Territori</p>
      <Bars_Regio {dataRaw} {info} />
    {/if}
  </div>
</div>
