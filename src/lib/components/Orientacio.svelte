<script>
  // Orientació del Pla de salut. Horitzó 2035
  import { onMount } from "svelte";
  import { fade } from "svelte/transition";
  // Bloc d'introducció: títol sticky + text + tres il·lustracions que són
  // enllaços a la seva part de la pàgina.
  import OrientacioPrincipis from "$lib/assets/Orientacio-principis.svg";
  import OrientacioMortalitat from "$lib/assets/Orientacio-mortalitat-e.svg";
  import OrientacioAvads from "$lib/assets/Orientacio-avads.svg";
  import Icon from "$lib/icons/Icon.svelte";
  import MortalitatEvitable from "$lib/assets/Mortalitat-evitable-sexe.svg";

  // Els salts de línia (\n) es respecten amb `whitespace-pre-line`.
  const introduccio =
    "El Pla de salut de Catalunya Horitzó 2035 suposa un canvi de mirada. Aposta per actuar sobre les causes, els factors i els determinants de la salut i prioritza les intervencions que han demostrat ser efectives i eficients en generar un major impacte en la salut i el benestar de la ciutadania.\nEl Pla promou un enfocament ecosistèmic que integra actuacions a escala individual i comunitària, així com entorns, regulació, polítiques comercials, tecnologia i dades, i l’organització i la gestió del sistema de salut.\nL’objectiu és transformar els entorns, territoris i condicions de vida per fer que l’opció saludable sigui la més fàcil, equitativa i accessible per a tothom; i orientar el sistema de salut cap a la generació de valor, mitjançant la millora dels resultats en salut, el benestar i la qualitat de vida de la població.";

  const blocs = [
    {
      icon: OrientacioPrincipis,
      label: "Principis ètics i valors",
      href: "#principis-etics-i-valors",
    },
    {
      icon: OrientacioMortalitat,
      label: "Mortalitat evitable",
      href: "#mortalitat-evitable",
    },
    {
      icon: OrientacioAvads,
      label: "Pioners en l’anàlisi de la càrrega de malaltia a Catalunya",
      href: "#pioners-analisi-carrega-malaltia",
    },
  ];

  // Els salts de línia (\n) es respecten amb `whitespace-pre-line`.
  const principis = [
    {
      icon: "settings_accessibility",
      text: "Centralitat de la persona\ni respecte a l’autonomia",
      descripcio:
        "Situar les persones al centre de les decisions, respectant la seva dignitat, autonomia, diversitat i capacitat de participar en les decisions sobre la seva salut i benestar al llarg del curs de vida.",
    },
    {
      icon: "vertical_distribute",
      text: "Justícia i equitat",
      descripcio:
        "Garantir oportunitats equitatives de salut i benestar per a tothom, reduint les desigualtats i adaptant les respostes a les necessitats i situacions de vulnerabilitat.",
    },
    {
      icon: "volunteer_activism",
      text: "Solidaritat i cohesió social",
      descripcio:
        "Enfortir les relacions, les comunitats i el suport mutu per afavorir una societat més inclusiva, cohesionada i protectora de la salut i el benestar.",
    },
    {
      icon: "nest_eco_leaf",
      text: "Sostenibilitat i responsabilitat\nenvers les generacions futures",
      descripcio:
        "Preservar els recursos socials, econòmics i ambientals, promovent un sistema de salut sostenible i responsable amb la salut de les generacions futures i del planeta.",
    },
    {
      icon: "rocket_launch",
      text: "Progrés i responsabilitat\ncompartida",
      descripcio:
        "Entendre la salut com un motor de progrés i benestar col·lectiu, assumint que la seva millora és una responsabilitat compartida entre les polítiques públiques, els serveis, les comunitats i els diferents sectors de la societat.",
    },
  ];

  // Principi obert al popup (índex) o null.
  let obert = null;

  function alternaPrincipi(i) {
    obert = obert === i ? null : i;
  }

  let avadFrame;

  // La taula d'AVAD portava una alcada fixa de 887px: en estret Datawrapper la
  // reflueix i creix, i quedava retallada. Escoltem l'alcada que reporta ella
  // mateixa, nomes per al nostre iframe.
  onMount(() => {
    const handleDatawrapperResize = (e) => {
      const heights = e.data["datawrapper-height"];
      if (!heights || !avadFrame || avadFrame.contentWindow !== e.source)
        return;
      for (const key in heights) {
        avadFrame.style.height = heights[key] + "px";
      }
    };

    window.addEventListener("message", handleDatawrapperResize);
    return () => window.removeEventListener("message", handleDatawrapperResize);
  });
</script>

<div class="relative w-full lg:min-h-[180vh]">
  <div
    class="pb-12 pt-[var(--section-top-gap)] lg:sticky lg:top-[var(--site-header-h)] lg:z-10 lg:pb-16"
  >
    <div class="container mx-auto px-4">
      <!-- Titol de seccio -->
      <div class="mb-6 text-center">
        <p class="section-title">
        Orientació del Pla de salut
        </p>
      </div>

      <!-- Text introductori -->
      <div class="mx-auto max-w-[680px]">
        <p
          class="whitespace-pre-line text-center font-['Inter',sans-serif] text-[15px] font-normal leading-[1.65] text-[#2E3A59] md:text-[18px] md:leading-[1.8]"
        >
          {introduccio}
        </p>
      </div>

      <!-- Il·lustracions: la mida és la de la maqueta (84px d'alt en mòbil,
           150px des de md) i, si no hi caben les tres en fila, la que sobra
           passa a la línia següent. -->
      <div
        class="mx-auto mt-8 flex w-full flex-wrap items-start justify-center gap-x-4 gap-y-8 md:mt-[42px] lg:gap-x-10"
      >
        {#each blocs as bloc}
          <a
            href={bloc.href}
            class="flex w-[121px] flex-col items-center transition-transform hover:scale-105 md:w-[216px]"
          >
            <img
              src={bloc.icon}
              alt={bloc.label}
              class="mb-2 h-auto w-full md:mb-3"
            />
            <span
              class="text-center font-['Inter',sans-serif] text-[11px] font-semibold leading-[1.25] text-[#2E3A59] md:text-[14px] md:leading-[1.3]"
            >
              {bloc.label}
            </span>
          </a>
        {/each}
      </div>
    </div>
  </div>
</div>

<!-- Principis etics i Valors -->
<svelte:window on:keydown={(e) => e.key === "Escape" && (obert = null)} />

<!-- A escriptori el popup de cada principi es posiciona en vertical segons el
     seu lloc a la llista: l'últim s'alinea per baix amb el seu botó (el final
     de la llista), el primer queda a 24px de dalt de la secció i els altres
     es reparteixen entre tots dos. Per sota de lg va en flux normal i el
     popup s'obre sota el seu principi. -->
<section
  id="principis-etics-i-valors"
  class="relative w-full scroll-mt-[var(--site-header-h)] pb-20 pt-[var(--section-top-gap)] lg:pb-0"
  style="--last: {principis.length - 1}"
>
  <div class="px-[var(--page-margin)]">
    <p class="section-subtitle">Principis ètics i valors</p>
    <p
      class="mt-2 text-[11px] font-normal uppercase tracking-[0.5px] text-[#828898]"
    >
      Clica per veure més informació
    </p>
  </div>

  <!-- A escriptori el bloc fa 475px d'alt i els 5 elements es reparteixen en
       aquesta alçada. -->
  <ul
    class="mt-6 flex flex-col gap-6 px-[var(--page-margin)] lg:ml-[25%] lg:mt-4 lg:h-[475px] lg:w-fit lg:justify-between lg:gap-0 lg:px-0"
  >
    {#each principis as principi, i}
      <li style="--i: {i}">
        <button
          type="button"
          class="group flex origin-left cursor-pointer items-center gap-4 text-left transition-[transform,opacity] duration-300 hover:scale-105 lg:gap-6 {obert ===
          i
            ? 'scale-105'
            : ''} {obert !== null && obert !== i ? 'opacity-30' : ''}"
          aria-expanded={obert === i}
          aria-controls="principi-{i}"
          on:click={() => alternaPrincipi(i)}
        >
          <span
            class="flex h-14 w-14 shrink-0 items-center justify-center rounded-full bg-[#FF9671] lg:h-20 lg:w-20 {obert ===
            i
              ? ''
              : 'animate-pulse-slow group-hover:animate-none'}"
          >
            <Icon name={principi.icon} class="h-6 w-6 text-white lg:h-8 lg:w-8" />
          </span>
          <span
            class="whitespace-pre-line font-['Inter',sans-serif] text-base font-semibold leading-[1.35] text-[#2E3A59]"
          >
            {principi.text}
          </span>
        </button>

        {#if obert === i}
          <div
            id="principi-{i}"
            class="mt-4 w-full rounded-2xl bg-white p-[30px] text-left shadow-xl lg:absolute lg:left-[55%] lg:z-10 lg:mt-0 lg:min-h-[250px] lg:w-[33%] lg:bottom-[calc((var(--last)_-_var(--i))_*_(100%_-_274px)_/_var(--last))]"
            transition:fade={{ duration: 200 }}
          >
            <div class="flex items-center gap-4">
              <span
                class="flex h-12 w-12 shrink-0 items-center justify-center rounded-full bg-[#FF9671]"
              >
                <Icon name={principi.icon} class="h-6 w-6 text-white" />
              </span>
              <h3
                class="whitespace-pre-line text-[18px] font-bold leading-tight text-[#2E3A59]"
              >
                {principi.text}
              </h3>
            </div>
            <p class="mt-3 leading-relaxed text-[#2E3A59]">
              {principi.descripcio}
            </p>
          </div>
        {/if}
      </li>
    {/each}
  </ul>
</section>

<!-- Mortalitat evitable -->
<section
  id="mortalitat-evitable"
  class="w-full scroll-mt-[var(--site-header-h)] pt-12 pb-20"
>
  <div class="container mx-auto px-4">
    <p class="section-subtitle">
      Mortalitat evitable
    </p>

    <p
      class="mt-8 font-['Inter',sans-serif] text-[15px] font-normal leading-[1.65] text-[#2E3A59] md:text-[18px] md:leading-[1.8]"
    >
      Aquest Pla de salut aposta per utilitzar la mortalitat evitable
      (prevenible i/o tractable) com a instrument de planificació.
    </p>

    <div class="mx-auto mt-12 w-full md:w-[72%]">
      <img
        src={MortalitatEvitable}
        alt="10 primeres causes de mortalitat evitable en dones i homes"
        class="block h-auto w-full"
      />
    </div>
  </div>
</section>

<!-- Pioners en l'analisi de la carrega de malaltia -->
<section
  id="pioners-analisi-carrega-malaltia"
  class="w-full scroll-mt-[var(--site-header-h)] pt-12 pb-10"
>
  <div class="container mx-auto px-4">
    <p class="section-subtitle">
      Pioners en l’anàlisi de la càrrega de malaltia a Catalunya
    </p>

    <p
      class="mt-8 font-['Inter',sans-serif] text-[15px] font-normal leading-[1.65] text-[#2E3A59] md:text-[18px] md:leading-[1.8]"
    >
      El Pla analitza amb dades de Catalunya els anys de vida ajustats per
      discapacitat (AVAD), que es mostren a continuació.
    </p>

    <div class="mx-auto mt-12 w-full md:w-[84%]">
      <iframe
        bind:this={avadFrame}
        title="Salut barres horitzontals"
        aria-label="Taula"
        id="datawrapper-chart-4wgfp"
        src="https://datawrapper.dwcdn.net/4wgfp/2/"
        scrolling="no"
        frameborder="0"
        height="887"
        style="width: 0; min-width: 100%; border: none; display: block;"
      ></iframe>
    </div>
  </div>
</section>
