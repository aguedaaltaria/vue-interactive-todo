<script setup>
import { ref } from 'vue';

const nombreAplicacion = 'Gestor_De_Tareas_Vue3.exe';
const versionSistema = 'Día 1 - Reactividad con ref y v-model';

const textoNuevaTarea = ref('');
const listaTareas = ref([]);
const mensajeConsola = ref('Sistema listo. Agrega tu primera tarea para probar la reactividad.');

function agregarTarea() {
  const textoLimpio = textoNuevaTarea.value.trim();

  if (textoLimpio === '') {
    mensajeConsola.value = 'Error: No se puede agregar una tarea vacía.';
    return;
  }

  const nuevaTarea = {
    identificador: Date.now(),
    texto: textoLimpio,
    completada: false
  };

  listaTareas.value.push(nuevaTarea);
  textoNuevaTarea.value = '';
  mensajeConsola.value = 'Evento [agregarTarea]: Se añadió "' + nuevaTarea.texto + '" al estado reactivo.';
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
        Escribe una tarea y observa cómo Vue actualiza el DOM y la consola retro al instante.
      </p>

      <form class="formulario-retro" @submit.prevent="agregarTarea">
        <input
          v-model="textoNuevaTarea"
          type="text"
          class="entrada-texto-retro"
          placeholder="Escribe una nueva tarea aquí..."
        />
        <button type="submit" class="boton-retro">
          Agregar Tarea
        </button>
      </form>

      <div class="caja-blanca-retro">
        <p v-if="listaTareas.length === 0" class="mensaje-vacio-retro">
          No hay tareas registradas todavía. ¡Agrega la primera arriba!
        </p>

        <ul v-else class="lista-tareas-retro">
          <li
            v-for="tarea in listaTareas"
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
          </li>
        </ul>
      </div>

      <div class="consola-retro">
        C:\VUE3&gt; {{ mensajeConsola }}
      </div>

      <footer class="barra-estado-retro">
        <span>Total en memoria: {{ listaTareas.length }}</span>
        <span>{{ versionSistema }}</span>
      </footer>
    </section>
  </main>
</template>