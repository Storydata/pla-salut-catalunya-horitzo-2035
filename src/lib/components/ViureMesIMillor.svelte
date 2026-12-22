<script>
  import textos from "$lib/data/Processed/textos.json";
  import { base } from "$app/paths";
  import Icon from "$lib/icons/Icon.svelte";
  import { fade } from "svelte/transition";

  const items = [
    {
      key: "fumar",
      label: textos.pagines.viure.item_1_label,
      icon: "cigarette-off",
      gifs: { dona: "dona-A.gif", home: "home-A.gif" },
      years: { dona: textos.pagines.viure.item_1_dona, home: textos.pagines.viure.item_1_home },
      tops: { dona: "21%", home: "12%" },
      color: "#53e6ea",
    },
    {
      key: "alimentacio",
      label: textos.pagines.viure.item_2_label,
      icon: "apple",
      gifs: { dona: "dona-B.gif", home: "home-B.gif" },
      years: { dona: textos.pagines.viure.item_2_dona, home: textos.pagines.viure.item_2_home },
      tops: { dona: "50%", home: "45%" },
      color: "#b3f7fe",
    },
    {
      key: "alcohol",
      label: textos.pagines.viure.item_3_label,
      icon: "beer-off",
      gifs: { dona: "dona-C.gif", home: "home-C.gif" },
      years: { dona: textos.pagines.viure.item_3_dona, home: textos.pagines.viure.item_3_home },
      tops: { dona: "67%", home: "62%" },
      color: "#53e6ea",
    },
    {
      key: "activitat",
      label: textos.pagines.viure.item_4_label,
      icon: "bike",
      gifs: { dona: "dona-D.gif", home: "home-D.gif" },
      years: { dona: textos.pagines.viure.item_4_dona, home: textos.pagines.viure.item_4_home },
      tops: { dona: "37%", home: "31%" },
      color: "#b3f7fe",
    },
  ];

  // Color de les icones dels botons, dels valors i de la línia que apareixen
  // al costat dels GIF: el mateix que el text, perquè es vegin sobre el color
  // clar del botó.
  const YEARS_COLOR = "#2E3A59";

  const FONT = textos.pagines.viure.font;

  let activeKey = null;
  let playCount = 0;
  let showYears = false;
  let yearsTimer;

  const GIF_DURATION = 2400;

  function selectItem(key) {
    activeKey = key;
    playCount += 1;
    showYears = false;
    clearTimeout(yearsTimer);
    yearsTimer = setTimeout(() => (showYears = true), GIF_DURATION);
  }
  $: activeItem = items.find((i) => i.key === activeKey) ?? null;
</script>

<div class="relative w-full lg:min-h-[180vh]">
  <div
    class="lg:sticky lg:top-[var(--site-header-h)] lg:z-10 lg:h-[calc(100vh-var(--site-header-h))]"
  >
    <div class="pb-4 pt-[var(--section-top-gap)] text-center lg:pb-[11px]">
      <p class="section-title">{textos.pagines.viure.titol}</p>
    </div>
    <div class="container mx-auto px-4">
      <div class="mb-6 text-center">
        <p
          class="whitespace-pre-line text-[11px] font-normal uppercase tracking-[0.5px] text-[#828898]"
        >
          {textos.pagines.viure.ajuda}
        </p>
      </div>

      <div
        class="grid grid-cols-2 items-start justify-items-center gap-x-3 gap-y-6 md:flex md:flex-wrap md:justify-center md:gap-6 lg:gap-20"
      >
        {#each items as item (item.key)}
          <button
            on:click={() => selectItem(item.key)}
            aria-pressed={activeKey === item.key}
            class="group flex w-full cursor-pointer flex-col items-center transition-transform hover:scale-105 md:w-[150px] lg:w-[160px]"
          >
            <div class="animate-pulse-slow relative mb-2 md:mb-4">
              <div
                class="flex h-14 w-14 items-center justify-center rounded-full transition-opacity md:h-[clamp(3rem,8vh,6rem)] md:w-[clamp(3rem,8vh,6rem)] {activeKey !==
                  null && activeKey !== item.key
                  ? 'opacity-[0.65]'
                  : ''}"
                style="background-color: {item.color}"
              >
                <Icon
                  name={item.icon}
                  class="h-6 w-6 md:h-[clamp(1.25rem,3.4vh,2.5rem)] md:w-[clamp(1.25rem,3.4vh,2.5rem)]"
                  color={YEARS_COLOR}
                />
              </div>
            </div>
            <!-- Un cop triat un botó, el seu text passa a negreta i els altres al
                 gris del text d'ajuda: es veu a quin correspon el que surt. -->
            <h3
              class="text-center font-['Inter',sans-serif] text-[11px] leading-[1.25] md:text-[clamp(12px,1.6vh,15px)] md:leading-[1.3] {activeKey ===
              null
                ? 'text-[#2E3A59]'
                : activeKey === item.key
                  ? 'font-bold text-[#2E3A59]'
                  : 'text-[#828898]'}"
            >
              {item.label}
            </h3>
          </button>
        {/each}
      </div>

      {#if activeItem}
        <div
          class="mx-auto mb-12 mt-12 w-full max-w-[1200px] text-center md:mb-16"
          transition:fade={{ duration: 200 }}
        >
          <!-- Placeholder: contingut pendent de definir per a "{activeItem.label}" -->
        </div>
      {/if}
    </div>

    {#if activeItem?.gifs}
      <div
        class="pointer-events-none absolute inset-x-0 bottom-0 hidden items-end justify-center gap-24 lg:flex lg:gap-40 lg:pb-[19px]"
        transition:fade={{ duration: 200 }}
      >
        <div class="relative">
          {#if showYears && activeItem.years}
            <div
              class="absolute right-full -mr-[42%] w-max text-center"
              style="top: {activeItem.tops.dona}"
              transition:fade={{ duration: 300 }}
            >
              <p
                class="border-b pb-1 leading-none"
                style="border-color: {YEARS_COLOR}; color: {YEARS_COLOR}"
              >
                <span class="text-2xl font-medium">{activeItem.years.dona}</span
                >
                <span class="text-sm">{textos.pagines.viure.anys}</span>
              </p>
              <p class="mt-1 text-sm" style="color: {YEARS_COLOR}">
                {textos.pagines.viure.anys_de_vida}
              </p>
            </div>
          {/if}
          <img
            src="{base}/gifs-animados/{activeItem.gifs.dona}?v={playCount}"
            alt="Dona"
            class="h-[clamp(12rem,42vh,30rem)] w-auto"
          />
        </div>
        <div class="relative">
          {#if showYears && activeItem.years}
            <div
              class="absolute left-full -ml-[42%] w-max text-center"
              style="top: {activeItem.tops.home}"
              transition:fade={{ duration: 300 }}
            >
              <p
                class="border-b pb-1 leading-none"
                style="border-color: {YEARS_COLOR}; color: {YEARS_COLOR}"
              >
                <span class="text-2xl font-medium">{activeItem.years.home}</span
                >
                <span class="text-sm">{textos.pagines.viure.anys}</span>
              </p>
              <p class="mt-1 text-sm" style="color: {YEARS_COLOR}">
                {textos.pagines.viure.anys_de_vida}
              </p>
            </div>
          {/if}
          <img
            src="{base}/gifs-animados/{activeItem.gifs.home}?v={playCount}"
            alt="Home"
            class="h-[clamp(12rem,42vh,30rem)] w-auto"
          />
        </div>
      </div>
    {/if}

    <div
      class="pointer-events-none absolute inset-x-0 bottom-0 hidden items-end justify-center gap-10 lg:flex lg:pb-[19px]"
    >
      <div class="relative">
        <img
          src="{base}/gifs-animados/Dona-espera.gif"
          alt="Dona esperant"
          class="h-[clamp(5rem,12vh,8rem)] w-auto"
        />
        <!-- Font, a 5 px per sota de les figures de l'esquerra. -->
        <p
          class="absolute left-0 top-full mt-[5px] w-max whitespace-nowrap text-[11px] leading-[1.25] text-[#828898]"
        >
          {textos.pagines.viure.font_etiqueta} {FONT}
        </p>
      </div>
      <span class="pb-1 text-[15px] uppercase tracking-[0.5px] text-[#2E3A59]">
        {textos.pagines.viure.dona}
      </span>
      <div class="w-72 md:w-80"></div>
      <span class="pb-1 text-[15px] uppercase tracking-[0.5px] text-[#2E3A59]">
        {textos.pagines.viure.home}
      </span>
      <img
        src="{base}/gifs-animados/Home-espera.gif"
        alt="Home esperant"
        class="h-[clamp(5rem,12vh,8rem)] w-auto"
      />
    </div>

    <!-- Mobil i tauleta: la composicio d'escriptori situa les figures al peu
         de la seccio fixada i penja les anotacions als costats amb
         `right-full` / `left-full`, cosa que en una pantalla estreta les deixa
         fora de pantalla. Aqui van sempre l'una al costat de l'altra, en flux
         normal, amb l'anotacio a sota de cada figura; l'alcada escala amb el
         viewport i `max-w-full` limita la figura tambe per amplada perque les
         dues hi capiguen en un mobil estret. -->
    <div
      class="mt-10 flex flex-row items-end justify-center gap-4 pb-6 sm:gap-8 lg:hidden"
    >
      {#each ["dona", "home"] as sexe (sexe)}
        <div class="flex w-1/2 max-w-[260px] flex-col items-center">
          <span
            class="mb-2 text-[13px] uppercase tracking-[0.5px] text-[#2E3A59]"
          >
            {sexe === "dona" ? "Dona" : "Home"}
          </span>

          {#if activeItem?.gifs}
            <img
              src="{base}/gifs-animados/{activeItem.gifs[sexe]}?v={playCount}"
              alt={sexe === "dona" ? "Dona" : "Home"}
              class="h-[clamp(9rem,26vh,20rem)] w-auto max-w-full object-contain"
            />
          {:else}
            <img
              src="{base}/gifs-animados/{sexe === 'dona'
                ? 'Dona-espera'
                : 'Home-espera'}.gif"
              alt={sexe === "dona" ? "Dona esperant" : "Home esperant"}
              class="h-16 w-auto max-w-full object-contain md:h-20"
            />
          {/if}

          {#if activeItem && showYears}
            <div class="mt-3 text-center" transition:fade={{ duration: 300 }}>
              <p
                class="border-b pb-1 leading-none"
                style="border-color: {YEARS_COLOR}; color: {YEARS_COLOR}"
              >
                <span class="text-2xl font-medium">
                  {activeItem.years[sexe]}
                </span>
                <span class="text-sm">{textos.pagines.viure.anys}</span>
              </p>
              <p class="mt-1 text-sm" style="color: {YEARS_COLOR}">
                {textos.pagines.viure.anys_de_vida}
              </p>
            </div>
          {/if}
        </div>
      {/each}
    </div>
    <p
      class="px-4 pb-6 text-center text-[11px] leading-[1.25] text-[#828898] lg:hidden"
    >
      {textos.pagines.viure.font_etiqueta} {FONT}
    </p>
  </div>
</div>
