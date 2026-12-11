<script setup>
import { ref } from 'vue';
import FormularioTarea from './components/FormularioTarea.vue';
import ListaTareas from './components/ListaTareas.vue';

const nombreAplicacion = 'Gestor_De_Tareas_Vue3.exe';
const versionSistema = 'Día 2 - Componentes, Props y Emits';

const listaTareas = ref([]);
const mensajeConsola = ref('Arquitectura modular cargada. Esperando eventos desde los componentes hijos...');

function manejarNuevaTarea(textoRecibido) {
  const nuevaTarea = {
    identificador: Date.now(),
    texto: textoRecibido,
    completada: false
  };

  listaTareas.value.push(nuevaTarea);
  mensajeConsola.value = 'Emit [agregar-tarea] recibido de FormularioTarea: "' + nuevaTarea.texto + '" añadida.';
}

function manejarErrorFormulario(mensajeError) {
  mensajeConsola.value = 'Emit [error-formulario] recibido: ' + mensajeError;
}

function manejarCambioEstado(identificadorBuscado) {
  for (const tarea of listaTareas.value) {
    if (tarea.identificador === identificadorBuscado) {
      if (tarea.completada === true) {
        tarea.completada = false;
        mensajeConsola.value = 'Emit [cambiar-estado] recibido: "' + tarea.texto + '" volvió a Pendiente.';
      } else {
        tarea.completada = true;
        mensajeConsola.value = 'Emit [cambiar-estado] recibido: "' + tarea.texto + '" marcada como Completada.';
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
        Arquitectura modular: los datos bajan por props y las acciones suben por emits.
      </p>

      <FormularioTarea
        @agregar-tarea="manejarNuevaTarea"
        @error-formulario="manejarErrorFormulario"
      />

      <ListaTareas
        :lista-tareas="listaTareas"
        @cambiar-estado="manejarCambioEstado"
      />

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