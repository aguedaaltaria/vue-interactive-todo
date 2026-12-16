<script setup>
defineProps({
  texto: {
    type: String,
    required: true
  },
  pequeno: {
    type: Boolean,
    default: false
  },
  activo: {
    type: Boolean,
    default: false
  },
  deshabilitado: {
    type: Boolean,
    default: false
  }
});
</script>

<template>
  <button
    type="button"
    class="boton-retro"
    :class="{
      'boton-pequeno-retro': pequeno,
      'boton-filtro-activo': activo
    }"
    :disabled="deshabilitado"
  >
    {{ texto }}
  </button>
</template>