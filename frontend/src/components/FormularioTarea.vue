<script setup>
import { ref } from 'vue';

const emitirEvento = defineEmits(['agregar-tarea', 'error-formulario']);

const textoNuevaTarea = ref('');

function enviarFormulario() {
  const textoLimpio = textoNuevaTarea.value.trim();

  if (textoLimpio === '') {
    emitirEvento('error-formulario', 'No se puede agregar una tarea vacía.');
    return;
  }

  emitirEvento('agregar-tarea', textoLimpio);
  textoNuevaTarea.value = '';
}
</script>

<template>
  <form class="formulario-retro" @submit.prevent="enviarFormulario">
    <input
      v-model="textoNuevaTarea"
      type="text"
      class="entrada-texto-retro"
      placeholder="Escribe una nueva tarea aquí..."
    />
    <button type="submit" class="boton-retro">
      Agregar Tarea
    </button>
  </form>
</template>