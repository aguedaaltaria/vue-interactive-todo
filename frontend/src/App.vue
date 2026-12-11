<script setup>
import { ref, computed } from 'vue';
import FormularioTarea from './components/FormularioTarea.vue';
import BarraFiltros from './components/BarraFiltros.vue';
import ListaTareas from './components/ListaTareas.vue';

const nombreAplicacion = 'Gestor_De_Tareas_Vue3.exe';
const versionSistema = 'Día 3 - Propiedades Computadas y CRUD Completo';

const listaTareas = ref([]);
const filtroActivo = ref('todas');
const mensajeConsola = ref('Propiedades computadas activas. Prueba filtrar, editar o eliminar tareas.');

const totalPendientes = computed(() => {
  let contador = 0;
  for (const tarea of listaTareas.value) {
    if (tarea.completada === false) {
      contador = contador + 1;
    }
  }
  return contador;
});

const totalCompletadas = computed(() => {
  let contador = 0;
  for (const tarea of listaTareas.value) {
    if (tarea.completada === true) {
      contador = contador + 1;
    }
  }
  return contador;
});

const tareasFiltradas = computed(() => {
  if (filtroActivo.value === 'pendientes') {
    const resultadoPendientes = [];
    for (const tarea of listaTareas.value) {
      if (tarea.completada === false) {
        resultadoPendientes.push(tarea);
      }
    }
    return resultadoPendientes;
  }

  if (filtroActivo.value === 'completadas') {
    const resultadoCompletadas = [];
    for (const tarea of listaTareas.value) {
      if (tarea.completada === true) {
        resultadoCompletadas.push(tarea);
      }
    }
    return resultadoCompletadas;
  }

  return listaTareas.value;
});

const mensajeListaVacia = computed(() => {
  if (listaTareas.value.length === 0) {
    return 'No hay tareas registradas todavía. ¡Agrega la primera arriba!';
  }
  if (filtroActivo.value === 'pendientes') {
    return '¡Excelente! No tienes tareas pendientes.';
  }
  return 'Aún no has completado ninguna tarea.';
});

function manejarNuevaTarea(textoRecibido) {
  const nuevaTarea = {
    identificador: Date.now(),
    texto: textoRecibido,
    completada: false
  };

  listaTareas.value.push(nuevaTarea);
  mensajeConsola.value = 'Tarea añadida: "' + nuevaTarea.texto + '".';
}

function manejarErrorFormulario(mensajeError) {
  mensajeConsola.value = 'Aviso de validación: ' + mensajeError;
}

function manejarCambioFiltro(nuevoFiltro) {
  filtroActivo.value = nuevoFiltro;
  mensajeConsola.value = 'Computed [tareasFiltradas] recalculado para filtro: "' + nuevoFiltro + '".';
}

function manejarCambioEstado(identificadorBuscado) {
  for (const tarea of listaTareas.value) {
    if (tarea.identificador === identificadorBuscado) {
      if (tarea.completada === true) {
        tarea.completada = false;
        mensajeConsola.value = 'Estado actualizado: "' + tarea.texto + '" volvió a Pendiente.';
      } else {
        tarea.completada = true;
        mensajeConsola.value = 'Estado actualizado: "' + tarea.texto + '" marcada como Completada.';
      }
      return;
    }
  }
}

function manejarEdicionTarea(datosEdicion) {
  for (const tarea of listaTareas.value) {
    if (tarea.identificador === datosEdicion.identificador) {
      const textoAnterior = tarea.texto;
      tarea.texto = datosEdicion.nuevoTexto;
      mensajeConsola.value = 'Tarea editada: "' + textoAnterior + '" -> "' + tarea.texto + '".';
      return;
    }
  }
}

function manejarEliminacionTarea(identificadorBuscado) {
  const listaActualizada = [];
  let textoEliminado = '';

  for (const tarea of listaTareas.value) {
    if (tarea.identificador === identificadorBuscado) {
      textoEliminado = tarea.texto;
    } else {
      listaActualizada.push(tarea);
    }
  }

  listaTareas.value = listaActualizada;
  mensajeConsola.value = 'Tarea eliminada: "' + textoEliminado + '".';
}
</script>

<template>
  <main class="ventana-retro">
    <header class="barra-titulo-retro">
      <span>{{ nombreAplicacion }}</span>
      <div class="boton-cerrar-retro" title="Ventana principal">X</div>
    </header>

    <section class="contenido-ventana-retro">
      <h1 style="margin: 0 0 0.5rem 0; font-size: 1.5rem;">
        Lista de Tareas Interactiva
      </h1>
      <p style="margin: 0 0 1.25rem 0; font-size: 0.9rem;">
        Propiedades computadas (computed) para filtros dinámicos, edición y control CRUD.
      </p>

      <FormularioTarea
        @agregar-tarea="manejarNuevaTarea"
        @error-formulario="manejarErrorFormulario"
      />

      <BarraFiltros
        :filtro-actual="filtroActivo"
        :total-tareas="listaTareas.length"
        :total-pendientes="totalPendientes"
        :total-completadas="totalCompletadas"
        @cambiar-filtro="manejarCambioFiltro"
      />

      <ListaTareas
        :lista-tareas="tareasFiltradas"
        :mensaje-vacio="mensajeListaVacia"
        @cambiar-estado="manejarCambioEstado"
        @editar-tarea="manejarEdicionTarea"
        @eliminar-tarea="manejarEliminacionTarea"
      />

      <div class="consola-retro">
        C:\VUE3&gt; {{ mensajeConsola }}
      </div>

      <footer class="barra-estado-retro">
        <span>Total en memoria: {{ listaTareas.length }} | Completadas: {{ totalCompletadas }}</span>
        <span>{{ versionSistema }}</span>
      </footer>
    </section>
  </main>
</template>