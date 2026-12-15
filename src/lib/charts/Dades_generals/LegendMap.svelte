<!-- Escala de color d'un mapa: quadrats contigus amb la mateixa línia (blanca,
     0,5 px) que separa les regions al mapa. -->
<script>
  export let colors = [];

  const size = 8;
</script>

<svg
  class="block overflow-visible"
  width={colors.length * size}
  height={size}
  aria-hidden="true"
>
  {#each colors as color, i}
    <rect
      x={i * size}
      width={size}
      height={size}
      fill={color}
      stroke="white"
      stroke-width="0.5"
    />
  {/each}
</svg>
