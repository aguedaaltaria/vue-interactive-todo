<script setup>
import BarraTituloRetro from './components/BarraTituloRetro.vue';
import EncabezadoAplicacion from './components/EncabezadoAplicacion.vue';
import ListaDeTareas from './components/ListaDeTareas.vue';
import RelojSistemaRetro from './components/RelojSistemaRetro.vue';
</script>

<template>
  <main class="ventana-retro">
    <BarraTituloRetro />

    <section class="contenido-ventana-retro">
      <EncabezadoAplicacion />
      <ListaDeTareas />
      <RelojSistemaRetro />
    </section>
  </main>
</template>