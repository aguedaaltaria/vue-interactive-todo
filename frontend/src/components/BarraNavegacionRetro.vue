<script setup>
</script>

<template>
  <nav class="menu-pestanas-retro" aria-label="Navegación principal">
    <router-link to="/" class="boton-retro boton-pequeno-retro enlace-retro">
      Gestor de Tareas
    </router-link>

    <router-link to="/sesion" class="boton-retro boton-pequeno-retro enlace-retro">
      Monitor de Sesión
    </router-link>
  </nav>
</template>

<style scoped>
.menu-pestanas-retro {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
  margin-bottom: 1rem;
  padding-bottom: 0.6rem;
  border-bottom: 1px solid #808080;
}

.enlace-retro {
  text-decoration: none;
}

/* Vue Router aplica esta clase automáticamente al enlace de la ruta activa */
.router-link-exact-active {
  background-color: #dfdfdf;
  border-top: 2px solid #404040;
  border-left: 2px solid #404040;
  border-right: 2px solid #ffffff;
  border-bottom: 2px solid #ffffff;
  color: #000080;
}
</style>