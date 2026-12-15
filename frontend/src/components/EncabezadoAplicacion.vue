<script setup>
const tituloPrincipal = 'Lista de Tareas Interactiva';
const subtituloSistema = 'Fundamentos de Vue 3: ref, computed, v-for, v-if y componentes';
</script>

<template>
  <div class="bloque-encabezado">
    <h1 class="titulo-principal">{{ tituloPrincipal }}</h1>
    <p class="subtitulo-sistema">{{ subtituloSistema }}</p>
  </div>
</template>

<style scoped>
.bloque-encabezado {
  margin-bottom: 1.2rem;
}

.titulo-principal {
  margin: 0 0 0.4rem 0;
  font-size: 1.5rem;
}

.subtitulo-sistema {
  margin: 0;
  font-size: 0.9rem;
}
</style>