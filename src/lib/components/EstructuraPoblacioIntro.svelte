<script>
  import textos from "$lib/data/Processed/textos.json";
</script>

<!-- Chapter title for the "població" block. Sits before EstructuraPopulacioA
     in normal flow: it scrolls away, it is not pinned like the A-D charts. -->
<!-- El subtitol se separa 40px del titol (`mt-10`). A partir de lg, d'aquest
     subtitol al titol de la seccio seguent ("Evolució i estructura per edat i
     sexe") hi ha 60px visibles: el que no cobreix el `--section-top-gap`
     d'aquella seccio es posa aqui, sota el subtitol (56px perque el text visible
     queda ~4px dins la seva caixa). L'alcada total del bloc no canvia. -->
<div
  class="w-full px-5 pb-4 pt-[var(--section-top-gap)] text-center lg:pb-[calc(56px-var(--section-top-gap))]"
>
  <p class="section-title">{textos.pagines.estructura.titol}</p>
  <p class="section-subtitle mt-10">{textos.pagines.estructura.subtitol}</p>
</div>
