<!-- Text que substitueix una visualització quan l'indicador no en té dades. -->
<script>
  export let text;
  // Marge vertical; "" quan el contenidor ja separa els elements.
  export let spacing = "my-3";
</script>

<p
  class="mx-auto {spacing} w-fit max-w-md rounded-lg bg-[#F1F3F6] px-4 py-3 text-center font-inter text-sm text-[#828898]"
>
  {text}
</p>
