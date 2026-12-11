<script setup>
const propiedades = defineProps({
  tarea: {
    type: Object,
    required: true
  }
});

const emitirEvento = defineEmits(['cambiar-estado']);

function notificarCambioEstado() {
  emitirEvento('cambiar-estado', propiedades.tarea.identificador);
}
</script>

<template>
  <li class="elemento-tarea-retro">
    <label class="contenido-tarea-retro">
      <input
        type="checkbox"
        :checked="propiedades.tarea.completada"
        @change="notificarCambioEstado"
      />
      <span :class="{ 'texto-tarea-completada': propiedades.tarea.completada }">
        {{ propiedades.tarea.texto }}
      </span>
    </label>
  </li>
</template>