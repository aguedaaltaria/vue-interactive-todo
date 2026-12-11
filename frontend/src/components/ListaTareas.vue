<script setup>
import ElementoTarea from './ElementoTarea.vue';

const propiedades = defineProps({
  listaTareas: {
    type: Array,
    required: true
  }
});

const emitirEvento = defineEmits(['cambiar-estado']);

function reenviarCambioEstado(identificadorTarea) {
  emitirEvento('cambiar-estado', identificadorTarea);
}
</script>

<template>
  <div class="caja-blanca-retro">
    <p v-if="propiedades.listaTareas.length === 0" class="mensaje-vacio-retro">
      No hay tareas registradas todavía. ¡Agrega la primera arriba!
    </p>

    <ul v-else class="lista-tareas-retro">
      <ElementoTarea
        v-for="tarea in propiedades.listaTareas"
        :key="tarea.identificador"
        :tarea="tarea"
        @cambiar-estado="reenviarCambioEstado"
      />
    </ul>
  </div>
</template>