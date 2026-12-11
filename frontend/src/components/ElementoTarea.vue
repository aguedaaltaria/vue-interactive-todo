<script setup>
import { ref } from 'vue';

const propiedades = defineProps({
  tarea: {
    type: Object,
    required: true
  }
});

const emitirEvento = defineEmits(['cambiar-estado', 'editar-tarea', 'eliminar-tarea']);

const estaEditando = ref(false);
const textoEditado = ref('');

function notificarCambioEstado() {
  emitirEvento('cambiar-estado', propiedades.tarea.identificador);
}

function activarModoEdicion() {
  textoEditado.value = propiedades.tarea.texto;
  estaEditando.value = true;
}

function cancelarEdicion() {
  estaEditando.value = false;
  textoEditado.value = '';
}

function guardarEdicion() {
  const textoLimpio = textoEditado.value.trim();

  if (textoLimpio === '') {
    cancelarEdicion();
    return;
  }

  emitirEvento('editar-tarea', {
    identificador: propiedades.tarea.identificador,
    nuevoTexto: textoLimpio
  });
  estaEditando.value = false;
}

function notificarEliminacion() {
  emitirEvento('eliminar-tarea', propiedades.tarea.identificador);
}
</script>

<template>
  <li class="elemento-tarea-retro">
    <template v-if="estaEditando">
      <input
        v-model="textoEditado"
        type="text"
        class="entrada-edicion-retro"
        @keyup.enter="guardarEdicion"
        @keyup.esc="cancelarEdicion"
      />
      <div class="acciones-tarea-retro">
        <button
          type="button"
          class="boton-retro boton-pequeno-retro"
          @click="guardarEdicion"
        >
          Guardar
        </button>
        <button
          type="button"
          class="boton-retro boton-pequeno-retro"
          @click="cancelarEdicion"
        >
          Cancelar
        </button>
      </div>
    </template>

    <template v-else>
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

      <div class="acciones-tarea-retro">
        <button
          type="button"
          class="boton-retro boton-pequeno-retro"
          @click="activarModoEdicion"
        >
          Editar
        </button>
        <button
          type="button"
          class="boton-retro boton-pequeno-retro"
          @click="notificarEliminacion"
        >
          Eliminar
        </button>
      </div>
    </template>
  </li>
</template>