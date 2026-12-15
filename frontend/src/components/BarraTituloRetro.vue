<script setup>
import { ref } from 'vue';

const nombreAplicacion = 'Gestor_De_Tareas_Vue3.exe';
const mostrarAvisoCierre = ref(false);

function alternarAvisoCierre() {
  if (mostrarAvisoCierre.value === true) {
    mostrarAvisoCierre.value = false;
  } else {
    mostrarAvisoCierre.value = true;
  }
}
</script>

<template>
  <header class="barra-titulo-retro">
    <span>{{ nombreAplicacion }}</span>
    <div
      class="boton-cerrar-retro"
      title="Cerrar ventana"
      @click="alternarAvisoCierre"
    >
      X
    </div>
  </header>

  <div v-if="mostrarAvisoCierre" class="aviso-sistema-retro">
    <span>Sistema: No puedes cerrar la ventana principal mientras hay sesión activa.</span>
    <button
      type="button"
      class="boton-retro boton-pequeno-retro"
      @click="alternarAvisoCierre"
    >
      Entendido
    </button>
  </div>
</template>

<style scoped>
.aviso-sistema-retro {
  background-color: #ffffcc;
  border: 1px solid #808080;
  padding: 6px 10px;
  margin-bottom: 8px;
  font-size: 12px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
}
</style>