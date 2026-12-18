<script>
  import { fade } from "svelte/transition";
  import { onMount, tick } from "svelte";

  import Icon from "$lib/icons/Icon.svelte";
  import Bubble from "./Bubble.svelte";
  import BackButton from "./BackButton.svelte";
  import SubsectionNav from "./SubsectionNav.svelte";

  export let onClose = () => {};
  export let prev = null; // subseccio anterior: { label, onSelect }
  export let next = null; // subseccio seguent

  let selectedId = null;
  let hoveredNavId = null;
  let detailVisible = true;

  async function selectBubble(id) {
    detailVisible = false;
    await new Promise((r) => setTimeout(r, 20));
    selectedId = id;
    detailVisible = true;
  }

  const bubbles = [
    {
      id: 1,
      color: "#e5fbfe",
      size: "sm",
      icon: "directions_bike",
      stat: "33,4\u00a0%",
      text: "de la població infantil té un estil d’oci actiu",
      label: "Estil d’oci actiu en la població infantil",
      description:
        "Entre la població de 3 a 14 anys, es considera que es té un estil d’oci actiu quan cada dia de la setmana es fa, com a mínim, una hora d’activitat física extraescolar esportiva o es juga al parc o al carrer.",
      datawrapper: {
        src: "https://datawrapper.dwcdn.net/AnNT5/1/",
        height: 400,
      },
    },
    {
      id: 2,
      color: "#e5fbfe",
      size: "lg",
      icon: "breastfeeding",
      stat: "54,3\u00a0%",
      text: "de nadons amb lactància materna exclusiva als 6 mesos",
      label: "Lactància materna exclusiva als 6 mesos",
      description:
        "Aquest indicador mesura el percentatge de nadons assignats i atesos amb una edat compresa entre els 7 i els 15 mesos, que han estat atesos abans dels 2 mesos de vida i entre els 6 i els 9 mesos de vida, en què s’ha mantingut la lactància materna durant els 6 primers mesos. La lactància materna és una de les intervencions més efectives per promoure la salut infantil i materna.",
      datawrapper: {
        src: "https://datawrapper.dwcdn.net/ed1aD/1/",
        height: 400,
      },
    },
    {
      id: 3,
      color: "#e5fbfe",
      size: "sm",
      icon: "apple",
      stat: "8,4\u00a0%",
      text: "de la població infantil consumeix cinc racions de fruita i/o verdura",
      label: "Consum diari de cinc racions de fruita i/o verdura en la població infantil",
      description:
        "El consum recomanat de fruites i verdures és un dels principals indicadors d’una alimentació saludable. Aquest indicador mesura la proporció d’infants que consumeixen almenys cinc racions de fruita i/o verdura al dia.",
      datawrapper: {
        src: "https://datawrapper.dwcdn.net/DgJ7h/3/",
        height: 400,
      },
    },
    {
      id: 4,
      color: "#b3f7fe",
      size: "lg",
      icon: "gauge",
      stat: "34\u00a0%",
      text: "de la població infantil té excés de pes",
      label: "Excés de pes en la població infantil",
      description:
        "L’excés de pes en la població infantil inclou el sobrepès i l’obesitat, mesurats per l’índex de massa corporal (IMC) i d’acord amb les taules de referència de l’OMS, en la població de 0 a 19 anys. En els infants, l’obesitat s’associa a una mort prematura i discapacitat en l’edat adulta, però també a un risc més elevat de patir malalties respiratòries o hipertensió, entre d’altres.",
      datawrapper: {
        src: "https://datawrapper.dwcdn.net/25lGT/2/",
        height: 400,
      },
    },
    {
      id: 5,
      color: "#b3f7fe",
      size: "sm",
      icon: "lunch_dining",
      stat: "35,4\u00a0%",
      text: "de la població infantil consumeix aliments alts en sucres, greixos no saludables i sal",
      label: "Consum d’aliments alts en sucres, greixos no saludables i sal en la població infantil",
      description:
        "Aquest indicador mesura la proporció d’infants que consumeixen habitualment productes amb un alt contingut de sucres, greixos no saludables o sal.",
      datawrapper: {
        src: "https://datawrapper.dwcdn.net/CfFJM/2/",
        height: 400,
      },
    },
    {
      id: 6,
      color: "#b3f7fe",
      size: "lg",
      icon: "vaping_rooms",
      stat: "12,9\u00a0% i 14,8\u00a0%",
      text: "dels nois i noies de 4t d’ESO fumen cigarretes electròniques",
      label: "Cigarretes electròniques en l’alumnat de 2n i 4t d’ESO",
      description:
        "Aquest indicador mesura la proporció d’alumnes de 2n i 4t d’ESO que consumeixen cigarretes electròniques de tant en tant o diàriament. L’ús de cigarretes electròniques per part de joves i adolescents augmenta notablement el risc de desenvolupar una addició a la nicotina i progressar cap al consum de tabac convencional.",
      datawrapper: {
        src: "https://datawrapper.dwcdn.net/G346a/2/",
        height: 400,
      },
    },
    {
      id: 7,
      color: "#b3f7fe",
      size: "sm",
      icon: "sports_bar",
      stat: "14,8\u00a0% i 17,0\u00a0%",
      text: "dels nois i noies de 4t d’ESO amb consum de risc d’alcohol",
      label: "Consum de risc d’alcohol en l’alumnat de 2n i 4t d’ESO",
      description:
        "Aquest indicador mesura la proporció d’alumnes de 2n i 4t d’ESO amb un consum de risc d’alcohol, definit per una puntuació de 3 o més en el test AUDIT-C. El consum de risc d’alcohol és un factor causal en més de 200 malalties i trastorns i comporta una elevada càrrega social i econòmica.",
      datawrapper: {
        src: "https://datawrapper.dwcdn.net/EJJAu/4/",
        height: 400,
      },
    },
    {
      id: 8,
      color: "#e5fbfe",
      size: "lg",
      icon: "hiking",
      stat: "38,7\u00a0%",
      text: "de la població adulta fa activitat física (OMS)",
      label: "Activitat física recomanada per l’OMS en la població adulta",
      description:
        "L’indicador mesura el percentatge de persones que fan 150 minuts o més setmanals d’activitat física moderada o 75 minuts o més setmanals d’activitat vigorosa, d’acord amb les recomanacions de l’Organització Mundial de la Salut (OMS).",
      datawrapper: {
        src: "https://datawrapper.dwcdn.net/yHP2I/2/",
        height: 400,
      },
    },
    {
      id: 9,
      color: "#b3f7fe",
      size: "sm",
      icon: "cognition_2",
      stat: "11,8\u00a0%",
      text: "de la població adulta presenta baix benestar emocional",
      label: "Baix benestar emocional en la població adulta",
      description:
        "El benestar emocional és un indicador d’importància creixent en l’avaluació del benestar poblacional i el progrés social en societats avançades. Per mesurar-lo, s’utilitza la versió abreujada de l’escala de benestar emocional de Warwick-Edinburgh (SWEMWBS).",
      datawrapper: {
        src: "https://datawrapper.dwcdn.net/9BnKn/2/",
        height: 400,
      },
    },
    {
      id: 10,
      color: "#b3f7fe",
      size: "lg",
      icon: "smoking_rooms",
      stat: "20,6\u00a0%",
      text: "de la població adulta fuma tabac",
      label: "Consum de tabac en la població adulta",
      description:
        "Entre la població de 15 anys i més es té en compte la situació de la persona entrevistada respecte al consum de tabac actiu en el moment de l’entrevista. La categoria “fumador” inclou els fumadors diaris (persones que fumen cada dia) i els ocasionals (persones que fumen de forma ocasional, menys d’un cop al dia).",
      datawrapper: {
        src: "https://datawrapper.dwcdn.net/zEGUC/2/",
        height: 400,
      },
    },
    {
      id: 11,
      color: "#b3f7fe",
      size: "sm",
      icon: "gauge",
      stat: "54,3\u00a0%",
      text: "de la població adulta té excés de pes",
      label: "Excés de pes en la població adulta",
      description:
        "En els adults de 18 a 74 anys, l’excés de pes inclou el sobrepès i l’obesitat, mesurats per l’índex de massa corporal (IMC) superior a 25. Un IMC elevat és un factor de risc important de malalties no transmissibles com les afectacions cardiovasculars, la diabetis, els trastorns de l’aparell locomotor i algun tipus de càncer.",
      datawrapper: {
        src: "https://datawrapper.dwcdn.net/kHr47/4/",
        height: 400,
      },
    },
  ];

  $: selected = bubbles.find((b) => b.id === selectedId) ?? null;
  // Una bombolla té detall quan té el gràfic de Datawrapper; el text
  // explicatiu és opcional i, si encara no hi és, simplement no es mostra.
  // Només les que tenen detall surten a la navegació.
  $: detailBubbles = bubbles.filter((b) => b.datawrapper);
  $: currentIframe = selected?.datawrapper ?? null;

  // 3 files independents (3+4+4) en lloc de columnes d'una graella: cada
  // fila mesura el que li demanen les seves pròpies bombolles (que ja
  // tenen una mida fixa, `dim`) i es centra per la seva banda, així la fila
  // de 4 surt més ampla que les de 3 de dalt de manera natural -- sense cap
  // truc d'amplades proporcionals que obligui les bombolles a encongir-se.
  $: rows = [bubbles.slice(0, 3), bubbles.slice(3, 7), bubbles.slice(7, 11)];

  let root;

  // Puja un nivell: del detall a la llista de bombolles i, des de la llista, al
  // menú de les quatre subseccions.
  function goBack() {
    if (selectedId !== null) selectedId = null;
    else onClose();
  }

  // En obrir el detall d'una bombolla (o canviar de bombolla) es mostra des de
  // l'inici del contingut, no des d'on s'estava fent scroll a la llista.
  $: if (selectedId !== null) showFromTop();

  async function showFromTop() {
    await tick();
    root?.scrollIntoView({ block: "start" });
  }

  onMount(() => {
    // En obrir la subseccio es veu el seu inici, no el scroll d'on veniem.
    root?.scrollIntoView({ block: "start" });

    // Nomes els nostres iframes: abans es recorria tot el document i aquest
    // listener redimensionava tambe els grafics d'altres seccions.
    const handleDatawrapperResize = (e) => {
      const heights = e.data["datawrapper-height"];
      if (!heights || !root) return;
      root.querySelectorAll("iframe").forEach((iframe) => {
        if (iframe.contentWindow === e.source) {
          for (const key in heights) {
            iframe.style.height = heights[key] + "px";
          }
        }
      });
    };

    window.addEventListener("message", handleDatawrapperResize);
    return () => window.removeEventListener("message", handleDatawrapperResize);
  });
</script>

<div
  bind:this={root}
  class="relative w-full scroll-mt-[var(--site-header-h)]"
  style="animation: componentFadeIn 800ms ease both;"
>
  <div class="flex flex-col pb-8">
    <SubsectionNav {prev} {next} />
    <!-- En mòbil, el botó de tornar va a l'esquerra del títol, sense empènyer
         el contingut cap avall; des de lg va a l'esquerra de la primera bombolla. -->
    <div
      class="flex items-center justify-center gap-3 px-4 pt-[var(--section-top-gap)] text-center"
    >
      <BackButton on:click={goBack} class="flex lg:hidden" />
      <div>
        <p
          class="font-inter text-base font-normal uppercase tracking-[1px] text-[#2E3A59]"
        >
          La salut de la població | Factors causals i de risc
        </p>
        {#if detailBubbles.length}
          <p
            class="text-xs font-normal uppercase tracking-[0.5px] text-[#828898] mt-1"
          >
            Clica les bombolles per aprofundir-hi
          </p>
        {/if}
      </div>
    </div>

    {#if selectedId === null}
      <div class="mt-8 flex flex-1 items-center justify-center">
        <div class="flex flex-col items-center gap-3 w-[min(700px,90vw)]">
          {#each rows as row, i}
            <div
              class="relative flex flex-wrap items-center justify-center gap-3"
            >
              {#if i === 0}
                <BackButton
                  on:click={onClose}
                  class="hidden lg:absolute lg:right-full lg:top-0 lg:mr-8 lg:flex"
                />
              {/if}
              {#each row as bubble}
                <Bubble
                  {bubble}
                  delay={500 + (bubble.id - 1) * 150}
                  onSelect={bubble.datawrapper
                    ? () => (selectedId = bubble.id)
                    : null}
                />
              {/each}
            </div>
          {/each}
        </div>
      </div>
    {:else}
      <div in:fade={{ duration: 100 }}>
        <div class="sticky z-30 py-2 px-4 mb-4">
          <div
            class="relative mx-auto flex w-fit max-w-full flex-wrap items-center justify-center gap-3"
          >
            <BackButton
              on:click={() => (selectedId = null)}
              class="hidden lg:absolute lg:right-full lg:mr-8 lg:flex"
            />
            {#each detailBubbles as bubble}
              <div class="relative flex flex-col items-center">
                <button
                  on:click={() => selectBubble(bubble.id)}
                  on:mouseenter={() => (hoveredNavId = bubble.id)}
                  on:mouseleave={() => (hoveredNavId = null)}
                  class="rounded-full flex items-center justify-center transition-transform hover:scale-110 cursor-pointer"
                  style="
                    width: 44px; height: 44px;
                    background-color: {bubble.color};
                    border: {selectedId === bubble.id
                    ? '2px solid #2e3a59'
                    : '2px solid transparent'};
                  "
                >
                  <Icon
                    name={bubble.icon}
                    size={20}
                    color="#2E3A59"
                  />
                </button>

                {#if hoveredNavId === bubble.id}
                  <div
                    transition:fade={{ duration: 150 }}
                    class="absolute top-full z-10 mt-2 hidden rounded-lg px-3 py-2 text-center lg:block"
                    style="min-width: 138px; max-width: 207px; background-color: rgba(255,255,255,0.9);"
                  >
                    <p class="font-inter text-xs font-medium text-[#2e3a59]">
                      {bubble.label}
                    </p>
                  </div>
                {/if}
              </div>
            {/each}
          </div>
        </div>

        <div
          class="px-4 py-8 lg:px-[13%]"
          style="opacity: {detailVisible
            ? 1
            : 0}; transition: opacity {detailVisible ? 1200 : 20}ms ease;"
        >
          <div class="w-full">
            <h2 class="font-inter text-xl font-bold text-[#2e3a59] mb-3">
              {selected?.label}
            </h2>
            <div class="grid items-start gap-8 lg:grid-cols-[minmax(0,1fr)_37.84%]">
              {#if currentIframe}
                <iframe
                  title={selected?.label}
                  src={currentIframe.src}
                  scrolling="no"
                  frameborder="0"
                  height={currentIframe.height}
                  class="w-full min-w-full border-none"
                  data-external="1"
                ></iframe>
              {/if}
              {#if selected?.description}
                <p
                  class="font-inter text-[15px] leading-relaxed text-[#2e3a59]"
                >
                  {selected.description}
                </p>
              {/if}
            </div>
          </div>
        </div>
      </div>
    {/if}
  </div>
</div>

<style>
  @keyframes -global-componentFadeIn {
    from {
      opacity: 0;
    }
    to {
      opacity: 1;
    }
  }
</style>
