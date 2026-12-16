<script setup>
import BarraTituloRetro from './components/BarraTituloRetro.vue';
import EncabezadoAplicacion from './components/EncabezadoAplicacion.vue';
import BarraNavegacionRetro from './components/BarraNavegacionRetro.vue';
</script>

<template>
  <main class="ventana-retro">
    <BarraTituloRetro />

    <section class="contenido-ventana-retro">
      <EncabezadoAplicacion />
      <BarraNavegacionRetro />

      <!-- Aquí Vue Router renderiza VistaTareas o VistaSesion según la URL -->
      <router-view />
    </section>
  </main>
</template>