<script setup>
const propiedades = defineProps({
  filtroActual: {
    type: String,
    required: true
  },
  totalTareas: {
    type: Number,
    required: true
  },
  totalPendientes: {
    type: Number,
    required: true
  },
  totalCompletadas: {
    type: Number,
    required: true
  }
});

const emitirEvento = defineEmits(['cambiar-filtro']);

function seleccionarFiltro(nuevoFiltro) {
  emitirEvento('cambiar-filtro', nuevoFiltro);
}
</script>

<template>
  <nav class="barra-filtros-retro" aria-label="Filtros de tareas">
    <div class="grupo-botones-filtro">
      <button
        type="button"
        class="boton-retro boton-pequeno-retro"
        :class="{ 'boton-filtro-activo': propiedades.filtroActual === 'todas' }"
        @click="seleccionarFiltro('todas')"
      >
        Todas ({{ propiedades.totalTareas }})
      </button>

      <button
        type="button"
        class="boton-retro boton-pequeno-retro"
        :class="{ 'boton-filtro-activo': propiedades.filtroActual === 'pendientes' }"
        @click="seleccionarFiltro('pendientes')"
      >
        Pendientes ({{ propiedades.totalPendientes }})
      </button>

      <button
        type="button"
        class="boton-retro boton-pequeno-retro"
        :class="{ 'boton-filtro-activo': propiedades.filtroActual === 'completadas' }"
        @click="seleccionarFiltro('completadas')"
      >
        Completadas ({{ propiedades.totalCompletadas }})
      </button>
    </div>

    <span style="font-size: 11px; font-weight: bold;">
      Pendientes: {{ propiedades.totalPendientes }}
    </span>
  </nav>
</template>