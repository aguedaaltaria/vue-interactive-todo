<script setup>
import { ref, computed, watch, onMounted } from 'vue';
import BotonRetro from './BotonRetro.vue';
import ElementoTarea from './ElementoTarea.vue';

const URL_API_TAREAS = '/api/tareas';

// 1. Estado reactivo con ref()
const textoNuevaTarea = ref('');
const intentoEnvio = ref(false);
const filtroActivo = ref('todas');
const cargandoDesdeServidor = ref(false);
const mensajeConsola = ref('Conectando con el servidor Python...');

const tareasRapidasSugeridas = ref([
  { identificador: 1, texto: 'Practicar peticiones GET y POST con fetch' },
  { identificador: 2, texto: 'Verificar persistencia en SQLite' },
  { identificador: 3, texto: 'Probar sincronización Full-Stack Vue + Python' }
]);

const listaTareas = ref([]);

// 2. Cargar tareas desde el backend al montar el componente (onMounted + async/await)
async function cargarTareasDesdeServidor() {
  cargandoDesdeServidor.value = true;

  try {
    const respuesta = await fetch(URL_API_TAREAS);
    if (respuesta.ok === false) {
      throw new Error('Error HTTP ' + respuesta.status);
    }

    const datosRecibidos = await respuesta.json();
    listaTareas.value = datosRecibidos;
    mensajeConsola.value = 'GET /api/tareas [200 OK]: ' + datosRecibidos.length + ' tareas cargadas desde SQLite.';
  } catch (error) {
    mensajeConsola.value = 'Error de conexión con backend (¿ejecutaste uv run app.py?): ' + error.message;
  } finally {
    cargandoDesdeServidor.value = false;
  }
}

onMounted(() => {
  cargarTareasDesdeServidor();
});

watch(filtroActivo, (nuevoFiltro, filtroAnterior) => {
  mensajeConsola.value = 'watch [filtro]: Cambió de "' + filtroAnterior + '" a "' + nuevoFiltro + '".';
});

// 3. Esquema de validación nativo con computed
const mensajeErrorFormulario = computed(() => {
  const textoLimpio = textoNuevaTarea.value.trim();

  if (textoLimpio === '') {
    return 'El nombre de la tarea es obligatorio.';
  }

  if (textoLimpio.length < 3) {
    return 'La tarea debe tener al menos 3 caracteres.';
  }

  const tareaDuplicada = listaTareas.value.find(
    (tarea) => tarea.texto.toLowerCase() === textoLimpio.toLowerCase()
  );
  if (tareaDuplicada !== undefined) {
    return 'Esa tarea ya está registrada en tu lista.';
  }

  return '';
});

// 4. Crear tarea en el backend (POST /api/tareas)
async function enviarNuevaTareaAlServidor(textoTarea) {
  try {
    const respuesta = await fetch(URL_API_TAREAS, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ texto: textoTarea })
    });

    const datos = await respuesta.json();
    if (respuesta.ok === false) {
      mensajeConsola.value = 'Error del servidor: ' + datos.error;
      return false;
    }

    listaTareas.value.push(datos);
    mensajeConsola.value = 'POST /api/tareas [201 Created]: "' + datos.texto + '" guardada en SQLite.';
    return true;
  } catch (error) {
    mensajeConsola.value = 'Error al guardar tarea en el servidor: ' + error.message;
    return false;
  }
}

async function agregarTareaManual() {
  intentoEnvio.value = true;

  if (mensajeErrorFormulario.value !== '') {
    mensajeConsola.value = 'Validación bloqueada: ' + mensajeErrorFormulario.value;
    return;
  }

  const textoLimpio = textoNuevaTarea.value.trim();
  const guardadaConExito = await enviarNuevaTareaAlServidor(textoLimpio);

  if (guardadaConExito === true) {
    textoNuevaTarea.value = '';
    intentoEnvio.value = false;
  }
}

async function agregarTareaRapida(textoSugerido) {
  await enviarNuevaTareaAlServidor(textoSugerido);
}

// 5. Actualizar estado en el backend (PUT /api/tareas/<id>/estado)
async function cambiarEstadoTarea(identificadorBuscado) {
  try {
    const respuesta = await fetch(URL_API_TAREAS + '/' + identificadorBuscado + '/estado', {
      method: 'PUT'
    });

    if (respuesta.ok === false) {
      mensajeConsola.value = 'Error al actualizar el estado en el servidor.';
      return;
    }

    const tareaActualizada = await respuesta.json();
    for (const tarea of listaTareas.value) {
      if (tarea.identificador === identificadorBuscado) {
        tarea.completada = tareaActualizada.completada;
        if (tarea.completada === true) {
          mensajeConsola.value = 'PUT /estado [200 OK]: "' + tarea.texto + '" marcada como Completada.';
        } else {
          mensajeConsola.value = 'PUT /estado [200 OK]: "' + tarea.texto + '" volvió a Pendiente.';
        }
        return;
      }
    }
  } catch (error) {
    mensajeConsola.value = 'Error de red al actualizar estado: ' + error.message;
  }
}

// 6. Eliminar tarea en el backend (DELETE /api/tareas/<id>)
async function eliminarTarea(identificadorBuscado) {
  try {
    const respuesta = await fetch(URL_API_TAREAS + '/' + identificadorBuscado, {
      method: 'DELETE'
    });

    if (respuesta.ok === false) {
      mensajeConsola.value = 'Error al eliminar la tarea en el servidor.';
      return;
    }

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
    mensajeConsola.value = 'DELETE /api/tareas/' + identificadorBuscado + ' [200 OK]: "' + nombreEliminado + '" eliminada.';
  } catch (error) {
    mensajeConsola.value = 'Error de red al eliminar tarea: ' + error.message;
  }
}

function cambiarFiltro(nuevoFiltro) {
  filtroActivo.value = nuevoFiltro;
}

// 7. Propiedades computadas (computed) de conteo y filtrado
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
    <div class="formulario-retro" style="margin-bottom: 0.4rem;">
      <input
        v-model="textoNuevaTarea"
        type="text"
        class="entrada-texto-retro"
        placeholder="Escribe una tarea (mínimo 3 caracteres) y presiona Enter..."
        @keyup.enter="agregarTareaManual"
      />
      <BotonRetro
        texto="Agregar Tarea"
        @click="agregarTareaManual"
      />
    </div>

    <p
      v-if="intentoEnvio && mensajeErrorFormulario !== ''"
      class="mensaje-error-validacion"
    >
      [Error de validación]: {{ mensajeErrorFormulario }}
    </p>

    <div class="bloque-sugerencias">
      <p class="titulo-sugerencias">
        Tareas rápidas (se bloquean con prop :deshabilitado si ya están en tu lista):
      </p>
      <div class="lista-botones-sugerencias">
        <BotonRetro
          v-for="sugerencia in tareasRapidasSugeridas"
          :key="sugerencia.identificador"
          :texto="'+ ' + sugerencia.texto"
          :pequeno="true"
          :deshabilitado="tareaYaExisteEnLista(sugerencia.texto)"
          @click="agregarTareaRapida(sugerencia.texto)"
        />
      </div>
    </div>

    <nav class="barra-filtros-retro" aria-label="Filtros de tareas">
      <div class="grupo-botones-filtro">
        <BotonRetro
          :texto="'Todas (' + listaTareas.length + ')'"
          :pequeno="true"
          :activo="filtroActivo === 'todas'"
          @click="cambiarFiltro('todas')"
        />
        <BotonRetro
          :texto="'Pendientes (' + totalPendientes + ')'"
          :pequeno="true"
          :activo="filtroActivo === 'pendientes'"
          @click="cambiarFiltro('pendientes')"
        />
        <BotonRetro
          :texto="'Completadas (' + totalCompletadas + ')'"
          :pequeno="true"
          :activo="filtroActivo === 'completadas'"
          @click="cambiarFiltro('completadas')"
        />
      </div>
    </nav>

    <div class="caja-blanca-retro">
      <p v-if="cargandoDesdeServidor" class="mensaje-vacio-retro">
        Cargando tareas desde el servidor Python...
      </p>
      <p v-else-if="tareasFiltradas.length === 0" class="mensaje-vacio-retro">
        No hay tareas para mostrar en esta vista.
      </p>

      <ul v-else class="lista-tareas-retro">
        <ElementoTarea
          v-for="tarea in tareasFiltradas"
          :key="tarea.identificador"
          :tarea="tarea"
          @cambiar-estado="cambiarEstadoTarea"
          @eliminar-tarea="eliminarTarea"
        />
      </ul>
    </div>

    <div class="consola-retro">
      C:\VUE3&gt; {{ mensajeConsola }}
    </div>
  </div>
</template>

<style scoped>
.mensaje-error-validacion {
  margin: 0 0 0.9rem 0;
  padding: 5px 8px;
  background-color: #ffe6e6;
  border: 1px solid #800000;
  color: #800000;
  font-size: 12px;
  font-weight: bold;
}

.bloque-sugerencias {
  margin-bottom: 1rem;
  margin-top: 0.8rem;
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