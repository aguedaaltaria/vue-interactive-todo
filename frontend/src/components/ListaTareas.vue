<script setup>
import ElementoTarea from './ElementoTarea.vue';

const propiedades = defineProps({
  listaTareas: {
    type: Array,
    required: true
  },
  mensajeVacio: {
    type: String,
    default: 'No hay tareas para mostrar en esta vista.'
  }
});

const emitirEvento = defineEmits(['cambiar-estado', 'editar-tarea', 'eliminar-tarea']);

function reenviarCambioEstado(identificadorTarea) {
  emitirEvento('cambiar-estado', identificadorTarea);
}

function reenviarEdicionTarea(datosEdicion) {
  emitirEvento('editar-tarea', datosEdicion);
}

function reenviarEliminacionTarea(identificadorTarea) {
  emitirEvento('eliminar-tarea', identificadorTarea);
}
</script>

<template>
  <div class="caja-blanca-retro">
    <p v-if="propiedades.listaTareas.length === 0" class="mensaje-vacio-retro">
      {{ propiedades.mensajeVacio }}
    </p>

    <ul v-else class="lista-tareas-retro">
      <ElementoTarea
        v-for="tarea in propiedades.listaTareas"
        :key="tarea.identificador"
        :tarea="tarea"
        @cambiar-estado="reenviarCambioEstado"
        @editar-tarea="reenviarEdicionTarea"
        @eliminar-tarea="reenviarEliminacionTarea"
      />
    </ul>
  </div>
</template>