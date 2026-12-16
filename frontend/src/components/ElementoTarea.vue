<script setup>
import BotonRetro from './BotonRetro.vue';

// 1. Datos que bajan desde ListaDeTareas.vue (Padre -> Hijo)
const propiedades = defineProps({
  tarea: {
    type: Object,
    required: true
  }
});

// 2. Eventos que suben hacia ListaDeTareas.vue (Hijo -> Padre)
const emitirEvento = defineEmits(['cambiar-estado', 'eliminar-tarea']);

function notificarCambioEstado() {
  emitirEvento('cambiar-estado', propiedades.tarea.identificador);
}

function notificarEliminacion() {
  emitirEvento('eliminar-tarea', propiedades.tarea.identificador);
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

    <BotonRetro
      texto="Eliminar"
      :pequeno="true"
      @click="notificarEliminacion"
    />
  </li>
</template>