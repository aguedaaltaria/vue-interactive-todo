<script setup>
import { ref, computed } from 'vue';

const nombreAplicacion = 'Gestor_De_Tareas_Vue3.exe';
const subtituloSistema = 'Fundamentos de Vue 3: ref, computed, v-for, v-if y eventos';

// 1. Estado reactivo con ref() (como enseña el video para datos primitivos, objetos y arrays)
const textoNuevaTarea = ref('');
const filtroActivo = ref('todas');
const mensajeConsola = ref('Sistema listo. Prueba agregar tareas o usar los accesos rápidos.');

const tareasRapidasSugeridas = ref([
  { identificador: 1, texto: 'Repasar directiva v-for y :key' },
  { identificador: 2, texto: 'Practicar propiedades computed' },
  { identificador: 3, texto: 'Probar compilación con npm run build' }
]);

const listaTareas = ref([]);

// 2. Métodos (funciones con eventos @click y @submit.prevent)
function actualizarTextoEntrada(evento) {
  textoNuevaTarea.value = evento.target.value;
}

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

  mensajeConsola.value = 'Evento [@submit.prevent]: Se agregó "' + textoLimpio + '".';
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

// 3. Propiedades computadas (computed) con return explícito y caché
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

// Función apoyada en .find() (como el botón bloqueado de favoritos en el video)
function tareaYaExisteEnLista(textoBuscado) {
  const encontrada = listaTareas.value.find((tarea) => tarea.texto === textoBuscado);
  if (encontrada !== undefined) {
    return true;
  }
  return false;
}
</script>

<template>
  <main class="ventana-retro">
    <header class="barra-titulo-retro">
      <span>{{ nombreAplicacion }}</span>
      <div class="boton-cerrar-retro" title="Ventana principal">X</div>
    </header>

    <section class="contenido-ventana-retro">
      <h1 style="margin: 0 0 0.4rem 0; font-size: 1.5rem;">
        Lista de Tareas Interactiva
      </h1>
      <p style="margin: 0 0 1.2rem 0; font-size: 0.9rem;">
        {{ subtituloSistema }}
      </p>

      <!-- Formulario con :value y @input (enlazado manual con ref) -->
      <form class="formulario-retro" @submit.prevent="agregarTareaManual">
        <input
          type="text"
          class="entrada-texto-retro"
          placeholder="Escribe una nueva tarea..."
          :value="textoNuevaTarea"
          @input="actualizarTextoEntrada"
        />
        <button type="submit" class="boton-retro">
          Agregar Tarea
        </button>
      </form>

      <!-- Bloque de tareas rápidas con :disabled dinámico (práctica de .find() del video) -->
      <div style="margin-bottom: 1rem;">
        <p style="margin: 0 0 0.4rem 0; font-size: 12px; font-weight: bold;">
          Tareas rápidas (se bloquean con :disabled si ya están en tu lista):
        </p>
        <div style="display: flex; flex-wrap: wrap; gap: 0.4rem;">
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

      <footer class="barra-estado-retro">
        <span>Total: {{ listaTareas.length }} | Pendientes: {{ totalPendientes }}</span>
        <span>Vue 3 Composition API (Sin Bootstrap)</span>
      </footer>
    </section>
  </main>
</template>