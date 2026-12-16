<script setup>
import { ref, computed } from 'vue';

// 1. Estado reactivo con ref()
const textoNuevaTarea = ref('');
const filtroActivo = ref('todas');
const mensajeConsola = ref('Módulo ListaDeTareas cargado con v-model y @keyup.enter.');

const tareasRapidasSugeridas = ref([
  { identificador: 1, texto: 'Practicar enlace bidireccional v-model' },
  { identificador: 2, texto: 'Probar evento de teclado @keyup.enter' },
  { identificador: 3, texto: 'Organizar vistas en componentes SFC' }
]);

const listaTareas = ref([]);

// 2. Métodos para manipular el arreglo reactivo
function agregarTareaManual() {
  const textoLimpio = textoNuevaTarea.value.trim();

  if (textoLimpio === '') {
    mensajeConsola.value = 'Aviso: Escribe el nombre de una tarea antes de agregar.';
    return;
  }

  listaTareas.value.push({
    identificador: Date.now(),
    texto: textoLimpio,
    completada: false
  });

  mensajeConsola.value = 'v-model + Enter/Submit: Se agregó "' + textoLimpio + '".';
  textoNuevaTarea.value = '';
}

function agregarTareaRapida(textoSugerido) {
  listaTareas.value.push({
    identificador: Date.now(),
    texto: textoSugerido,
    completada: false
  });

  mensajeConsola.value = 'Evento [@click]: Tarea rápida "' + textoSugerido + '" añadida.';
}

function cambiarEstadoTarea(identificadorBuscado) {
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

function eliminarTarea(identificadorBuscado) {
  const nuevaLista = [];
  let nombreEliminado = '';

  for (const tarea of listaTareas.value) {
    if (tarea.identificador === identificadorBuscado) {
      nombreEliminado = tarea.texto;
    } else {
      nuevaLista.push(tarea);
    }
  }

  listaTareas.value = nuevaLista;
  mensajeConsola.value = 'Tarea eliminada: "' + nombreEliminado + '".';
}

function cambiarFiltro(nuevoFiltro) {
  filtroActivo.value = nuevoFiltro;
  mensajeConsola.value = 'Filtro cambiado a: "' + nuevoFiltro + '".';
}

// 3. Propiedades computadas (computed)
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
    const pendientes = [];
    for (const tarea of listaTareas.value) {
      if (tarea.completada === false) {
        pendientes.push(tarea);
      }
    }
    return pendientes;
  }

  if (filtroActivo.value === 'completadas') {
    const completadas = [];
    for (const tarea of listaTareas.value) {
      if (tarea.completada === true) {
        completadas.push(tarea);
      }
    }
    return completadas;
  }

  return listaTareas.value;
});

function tareaYaExisteEnLista(textoBuscado) {
  const encontrada = listaTareas.value.find((tarea) => tarea.texto === textoBuscado);
  if (encontrada !== undefined) {
    return true;
  }
  return false;
}
</script>

<template>
  <div>
    <!-- Enlace bidireccional v-model y detección de tecla @keyup.enter -->
    <div class="formulario-retro">
      <input
        v-model="textoNuevaTarea"
        type="text"
        class="entrada-texto-retro"
        placeholder="Escribe una tarea y presiona Enter..."
        @keyup.enter="agregarTareaManual"
      />
      <button
        type="button"
        class="boton-retro"
        @click="agregarTareaManual"
      >
        Agregar Tarea
      </button>
    </div>

    <!-- Bloque de tareas rápidas con :disabled dinámico -->
    <div class="bloque-sugerencias">
      <p class="titulo-sugerencias">
        Tareas rápidas (se bloquean con :disabled si ya están en tu lista):
      </p>
      <div class="lista-botones-sugerencias">
        <button
          v-for="sugerencia in tareasRapidasSugeridas"
          :key="sugerencia.identificador"
          type="button"
          class="boton-retro boton-pequeno-retro"
          :disabled="tareaYaExisteEnLista(sugerencia.texto)"
          @click="agregarTareaRapida(sugerencia.texto)"
        >
          + {{ sugerencia.texto }}
        </button>
      </div>
    </div>

    <!-- Barra de filtros usando :class dinámico y propiedades computed -->
    <nav class="barra-filtros-retro" aria-label="Filtros de tareas">
      <div class="grupo-botones-filtro">
        <button
          type="button"
          class="boton-retro boton-pequeno-retro"
          :class="{ 'boton-filtro-activo': filtroActivo === 'todas' }"
          @click="cambiarFiltro('todas')"
        >
          Todas ({{ listaTareas.length }})
        </button>
        <button
          type="button"
          class="boton-retro boton-pequeno-retro"
          :class="{ 'boton-filtro-activo': filtroActivo === 'pendientes' }"
          @click="cambiarFiltro('pendientes')"
        >
          Pendientes ({{ totalPendientes }})
        </button>
        <button
          type="button"
          class="boton-retro boton-pequeno-retro"
          :class="{ 'boton-filtro-activo': filtroActivo === 'completadas' }"
          @click="cambiarFiltro('completadas')"
        >
          Completadas ({{ totalCompletadas }})
        </button>
      </div>
    </nav>

    <!-- Renderizado condicional con v-if / v-else y bucle v-for -->
    <div class="caja-blanca-retro">
      <p v-if="tareasFiltradas.length === 0" class="mensaje-vacio-retro">
        No hay tareas para mostrar en esta vista.
      </p>

      <ul v-else class="lista-tareas-retro">
        <li
          v-for="tarea in tareasFiltradas"
          :key="tarea.identificador"
          class="elemento-tarea-retro"
        >
          <label class="contenido-tarea-retro">
            <input
              type="checkbox"
              :checked="tarea.completada"
              @change="cambiarEstadoTarea(tarea.identificador)"
            />
            <span :class="{ 'texto-tarea-completada': tarea.completada }">
              {{ tarea.texto }}
            </span>
          </label>

          <button
            type="button"
            class="boton-retro boton-pequeno-retro"
            @click="eliminarTarea(tarea.identificador)"
          >
            Eliminar
          </button>
        </li>
      </ul>
    </div>

    <div class="consola-retro">
      C:\VUE3&gt; {{ mensajeConsola }}
    </div>
  </div>
</template>

<style scoped>
.bloque-sugerencias {
  margin-bottom: 1rem;
}

.titulo-sugerencias {
  margin: 0 0 0.4rem 0;
  font-size: 12px;
  font-weight: bold;
}

.lista-botones-sugerencias {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
}
</style>