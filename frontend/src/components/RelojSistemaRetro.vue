<script setup>
import { ref } from 'vue';

// Estado reactivo propio y aislado dentro de este componente
const segundosSesion = ref(0);
const sesionPausada = ref(false);

function incrementarSegundo() {
  if (sesionPausada.value === false) {
    segundosSesion.value = segundosSesion.value + 1;
  }
}

function alternarPausa() {
  if (sesionPausada.value === true) {
    sesionPausada.value = false;
  } else {
    sesionPausada.value = true;
  }
}

function reiniciarContador() {
  segundosSesion.value = 0;
}

// Ejecuta incrementarSegundo cada 1000 milisegundos (1 segundo)
setInterval(incrementarSegundo, 1000);
</script>

<template>
  <footer class="barra-estado-retro">
    <span>
      Tiempo en sesión: <strong>{{ segundosSesion }}s</strong>
      <span v-if="sesionPausada" class="etiqueta-pausa"> [PAUSADO]</span>
    </span>

    <div class="controles-reloj">
      <button
        type="button"
        class="boton-retro boton-pequeno-retro"
        @click="alternarPausa"
      >
        <span v-if="sesionPausada">Reanudar</span>
        <span v-else>Pausar</span>
      </button>

      <button
        type="button"
        class="boton-retro boton-pequeno-retro"
        @click="reiniciarContador"
      >
        Reiniciar
      </button>
    </div>
  </footer>
</template>

<style scoped>
.etiqueta-pausa {
  color: #800000;
  font-weight: bold;
}

.controles-reloj {
  display: flex;
  gap: 0.35rem;
}
</style>