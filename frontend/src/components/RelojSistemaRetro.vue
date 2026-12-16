 <script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import BotonRetro from './BotonRetro.vue';

const segundosSesion = ref(0);
const sesionPausada = ref(false);
let identificadorTemporizador = null;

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

// Se ejecuta cuando entras a /sesion y el componente aparece en pantalla
onMounted(() => {
  identificadorTemporizador = setInterval(incrementarSegundo, 1000);
});

// Se ejecuta cuando sales de /sesion para evitar fugas de memoria
onUnmounted(() => {
  if (identificadorTemporizador !== null) {
    clearInterval(identificadorTemporizador);
  }
});
</script>

<template>
  <footer class="barra-estado-retro">
    <span>
      Tiempo en sesión: <strong>{{ segundosSesion }}s</strong>
      <span v-if="sesionPausada" class="etiqueta-pausa"> [PAUSADO]</span>
    </span>

    <div class="controles-reloj">
      <BotonRetro
        :texto="sesionPausada ? 'Reanudar' : 'Pausar'"
        :pequeno="true"
        @click="alternarPausa"
      />
      <BotonRetro
        texto="Reiniciar"
        :pequeno="true"
        @click="reiniciarContador"
      />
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