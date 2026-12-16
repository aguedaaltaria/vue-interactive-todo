<script setup>
import { ref, computed, watch, onMounted } from 'vue';
import BotonRetro from './BotonRetro.vue';
import ElementoTarea from './ElementoTarea.vue';

const CLAVE_ALMACENAMIENTO = 'vue3_tareas_retro_v1';

// 1. Estado reactivo con ref()
const textoNuevaTarea = ref('');
const intentoEnvio = ref(false);
const filtroActivo = ref('todas');
const mensajeConsola = ref('Inicializando módulo de tareas...');

const tareasRapidasSugeridas = ref([
  { identificador: 1, texto: 'Practicar enlace bidireccional v-model' },
  { identificador: 2, texto: 'Pasar datos al hijo con defineProps' },
  { identificador: 3, texto: 'Sincronizar datos con onMounted y watch' }
]);

const listaTareas = ref([]);

// 2. Ciclo de vida onMounted: recupera tareas guardadas al montar el componente
onMounted(() => {
  const datosGuardados = localStorage.getItem(CLAVE_ALMACENAMIENTO);

  if (datosGuardados !== null) {
    listaTareas.value = JSON.parse(datosGuardados);
    mensajeConsola.value = 'onMounted: Se cargaron ' + listaTareas.value.length + ' tareas desde LocalStorage.';
  } else {
    mensajeConsola.value = 'onMounted: No había tareas previas guardadas. Lista lista.';
  }
});

// 3. Observadores (watch): reaccionan automáticamente a cambios en los datos
watch(
  listaTareas,
  (nuevaLista) => {
    localStorage.setItem(CLAVE_ALMACENAMIENTO, JSON.stringify(nuevaLista));
  },
  { deep: true }
);

watch(filtroActivo, (nuevoFiltro, filtroAnterior) => {
  mensajeConsola.value = 'watch [filtro]: Cambió de "' + filtroAnterior + '" a "' + nuevoFiltro + '".';
});

// 4. Esquema de validación nativo con computed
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

// 5. Métodos para manipular el arreglo reactivo
function agregarTareaManual() {
  intentoEnvio.value = true;

  if (mensajeErrorFormulario.value !== '') {
    mensajeConsola.value = 'Validación bloqueada: ' + mensajeErrorFormulario.value;
    return;
  }

  const textoLimpio = textoNuevaTarea.value.trim();
  listaTareas.value.push({
    identificador: Date.now(),
    texto: textoLimpio,
    completada: false
  });

  mensajeConsola.value = 'Tarea agregada y guardada por watch: "' + textoLimpio + '".';
  textoNuevaTarea.value = '';
  intentoEnvio.value = false;
}

function agregarTareaRapida(textoSugerido) {
  listaTareas.value.push({
    identificador: Date.now(),
    texto: textoSugerido,
    completada: false
  });

  mensajeConsola.value = 'Tarea rápida añadida y guardada: "' + textoSugerido + '".';
}

function cambiarEstadoTarea(identificadorBuscado) {
  for (const tarea of listaTareas.value) {
    if (tarea.identificador === identificadorBuscado) {
      if (tarea.completada === true) {
        tarea.completada = false;
        mensajeConsola.value = 'Emit [@cambiar-estado]: "' + tarea.texto + '" volvió a Pendiente.';
      } else {
        tarea.completada = true;
        mensajeConsola.value = 'Emit [@cambiar-estado]: "' + tarea.texto + '" marcada como Completada.';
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
  mensajeConsola.value = 'Emit [@eliminar-tarea]: "' + nombreEliminado + '" eliminada.';
}

function cambiarFiltro(nuevoFiltro) {
  filtroActivo.value = nuevoFiltro;
}

// 6. Propiedades computadas (computed) de conteo y filtrado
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
      <p v-if="tareasFiltradas.length === 0" class="mensaje-vacio-retro">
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