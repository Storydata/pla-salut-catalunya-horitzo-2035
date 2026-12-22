<script>
  import textos from "$lib/data/Processed/textos.json";
  import { createEventDispatcher } from "svelte";
  import { Button, ButtonGroup } from "flowbite-svelte";
  import {
    ChevronDownOutline,
    ChevronRightOutline,
  } from "flowbite-svelte-icons";

  const dispatch = createEventDispatcher();
  const keyLabel = [
    { key: "perfil", label: textos.pagines.eixos.pestanya_perfil },
    { key: "general", label: textos.pagines.eixos.pestanya_general },
    { key: "comparar", label: textos.pagines.eixos.pestanya_comparar },
  ];

  export let options = keyLabel;
  export let activeKey = options[0].key;
  // Pestanyes amb dades ({ perfil: true, … }); sense valor, totes s'activen.
  export let views = {};

  const select = (key) => {
    if (key === activeKey) return;
    activeKey = key;
    dispatch("change", { key });
  };
</script>

<ButtonGroup
  class="flex flex-col gap-3 sm:flex-row flex-wrap mb-3 shadow-none"
  aria-label="Selecció de secció"
>
  {#each options as option}
    {@const isActive = option.key === activeKey}
    {@const isAvailable = views[option.key] ?? true}
    <Button
      disabled={!isAvailable}
      color={isActive ? "dark" : "light"}
      on:click={() => select(option.key)}
      aria-pressed={isActive}
      class={`w-full flex-1 justify-between gap-4 text-sm border-none p-2 pl-5 focus:outline-none focus:ring-0 ${
        isAvailable ? "" : "opacity-50"
      } ${
        isActive
          ? "bg-[#2E3A59] text-white hover:!bg-[#2E3A59]"
          : "bg-[#F1F3F6] text-[#828898] hover:!bg-[#F1F3F6]"
      }`}
    >
      <span class="font-inter text-sm font-medium"> {option.label}</span>
      <svelte:component
        this={isActive ? ChevronDownOutline : ChevronRightOutline}
        class="h-6 w-6 stroke-[1] text-inherit"
        aria-hidden="true"
      />
    </Button>
  {/each}
</ButtonGroup>
