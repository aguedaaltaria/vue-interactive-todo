<script setup>
import RelojSistemaRetro from '../components/RelojSistemaRetro.vue';
</script>

<template>
  <section class="vista-contenedor">
    <div class="caja-blanca-retro" style="margin-bottom: 1rem;">
      <h2 style="margin: 0 0 0.5rem 0; font-size: 1.1rem;">
        Monitor de Sesión y Arquitectura
      </h2>
      <p style="margin: 0 0 0.5rem 0; font-size: 13px;">
        Esta vista se carga dinámicamente mediante <strong>Vue Router 4</strong> sin recargar el navegador.
      </p>
      <p style="margin: 0; font-size: 12px;">
        Estado del backend: <em>Pendiente de conectar en el siguiente paso.</em>
      </p>
    </div>

    <RelojSistemaRetro />
  </section>
</template>