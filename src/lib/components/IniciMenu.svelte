<script>
  import textos from "$lib/data/Processed/textos.json";
  import { base } from "$app/paths";
  import illustration01 from "$lib/assets/pla-salut-ilustracio-inici-01.svg";
  import illustration02 from "$lib/assets/pla-salut-ilustracio-inici-02.svg";
  import illustration03 from "$lib/assets/pla-salut-ilustracio-inici-03.svg";
  import illustration04 from "$lib/assets/pla-salut-ilustracio-inici-04.svg";
  import illustration05 from "$lib/assets/pla-salut-ilustracio-inici-05.svg";

  // Els salts de línia (\n) dels títols es respecten (`whitespace-pre-line`) i
  // fan que no calgui limitar l'ample de la caixa de text.
  const orientacio = {
    title: textos.pagines.orientacio.titol,
    href: `${base}/orientacio/`,
    image: illustration01,
    alt: textos.pagines.inici.targeta_orientacio_alt,
    desktopClass: "relative flex w-[25vw] flex-col justify-between",
  };
  const pla = {
    title: textos.pagines.inici.targeta_pla_titol,
    href: `${base}/pla-salut-catalunya-horitzo-2035/`,
    image: illustration02,
    alt: textos.pagines.inici.targeta_pla_alt,
    desktopClass: "relative flex w-max flex-col justify-between",
  };
  const poblacio = {
    title: textos.pagines.inici.targeta_poblacio_titol,
    href: `${base}/estructura-poblacio/`,
    image: illustration03,
    alt: textos.pagines.inici.targeta_poblacio_alt,
    desktopClass: "absolute block left-0 bottom-1/2 w-72 translate-y-[min(20vw,300px)]",
  };
  const viure = {
    title: textos.pagines.inici.targeta_viure_titol,
    href: `${base}/viure-mes-i-millor/`,
    image: illustration04,
    alt: textos.pagines.inici.targeta_viure_alt,
    desktopClass:
      "absolute block left-1/2 bottom-1/2 w-72 -translate-x-1/2 translate-y-[min(20vw,300px)]",
  };
  const avaluacio = {
    title: textos.pagines.avaluacio.titol,
    href: `${base}/avaluacio-pla-salut/`,
    image: illustration05,
    alt: textos.pagines.inici.targeta_avaluacio_alt,
    desktopClass: "absolute block right-0 bottom-1/2 w-72 translate-y-[min(20vw,300px)]",
  };

  // A escriptori, "Orientació" i "El Pla de salut..." formen una fila (`w-max`:
  // l'ample del bloc és el que ocupen les dues targetes) centrada a la web.
  // Les dues targetes s'estiren a la mateixa alçada i la il·lustració va a baix
  // de tot: els títols queden alineats per dalt i les imatges per baix. Les
  // altres tres es col·loquen cadascuna pel seu compte (`contents`: sense caixa
  // pròpia).
  const desktopRows = [
    {
      class:
        "absolute left-1/2 top-1/2 z-10 flex w-max -translate-x-1/2 translate-y-[calc(-1_*_min(19vw,285px))]",
      items: [orientacio, pla],
    },
    { class: "contents", items: [poblacio, viure, avaluacio] },
  ];
  // Mòbil i tauleta: una sola llista, "Orientació" la primera.
  const menuItems = desktopRows.flatMap((row) => row.items);
</script>

<div class="w-full">
  <div class="mx-auto max-w-5xl">
    <!-- De lg a 1224px el conjunt es redueix un 15% (al voltant del cercle
         central) perquè les targetes no s'arrepleguin; des de 1225px, a mida
         completa. -->
    <div
      class="relative hidden min-h-screen lg:block lg:max-[1224px]:scale-[0.85]"
    >
      <p
        class="pointer-events-none absolute left-1/2 top-1/2 z-20 m-0 -translate-x-1/2 translate-y-[calc(-1_*_min(20vw,300px)_-_2rem)] whitespace-nowrap font-['Inter',sans-serif] text-[14px] uppercase tracking-[0.5px] text-[#2E3A59]"
      >
        {textos.pagines.inici.menu_titol}
      </p>

      <div
        class="pointer-events-none absolute left-1/2 top-1/2 z-20 h-[445px] w-[445px] -translate-x-1/2 -translate-y-1/2 rounded-full border-[50px] border-[#CAE0E2] opacity-20"
      />

      <p
        class="pointer-events-none absolute left-1/2 top-1/2 z-20 m-0 -translate-x-1/2 -translate-y-1/2 whitespace-nowrap text-[11px] font-normal uppercase tracking-[0.5px] text-[#828898]"
      >
        {textos.pagines.inici.menu_ajuda}
      </p>

      {#each desktopRows as row}
        <div class={row.class}>
          {#each row.items as item}
            <a
              href={item.href}
              class={`group z-10 transition-transform duration-300 ease-out will-change-transform hover:scale-[1.04] ${item.desktopClass}`}
            >
              <div class="relative z-10 px-2 text-left">
                <p
                  class={`whitespace-pre-line leading-tight text-[#2E3A59] ${
                    item.title.includes("\n") ? "" : "max-w-[200px]"
                  } text-lg font-semibold`}
                >
                  {item.title}
                </p>
              </div>

              <img
                src={item.image}
                alt={item.alt}
                class="-mt-6 w-[245px]"
              />
            </a>
          {/each}
        </div>
      {/each}
    </div>

    <div class="px-6 py-12 sm:px-8 lg:hidden">
      <p
        class="m-0 text-center font-['Inter',sans-serif] text-[14px] uppercase tracking-[0.5px] text-[#2E3A59]"
      >
        {textos.pagines.inici.menu_titol}
      </p>

      <p
        class="mt-3 text-center text-[11px] font-normal uppercase tracking-[0.5px] text-[#828898]"
      >
        {textos.pagines.inici.menu_ajuda}
      </p>

      <div class="mt-10 flex flex-col gap-8">
        {#each menuItems as item}
          <a
            href={item.href}
            class="block transition-transform duration-300 ease-out active:scale-[0.98]"
          >
            <p
              class="relative z-10 max-w-[260px] whitespace-pre-line text-lg font-semibold leading-tight text-[#2E3A59]"
            >
              {item.title}
            </p>

            <img src={item.image} alt={item.alt} class="-mt-4 w-full" />
          </a>
        {/each}
      </div>
    </div>
  </div>
</div>
