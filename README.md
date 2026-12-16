# Gestor de Tareas Interactivo (Vue 3 + Flask + SQLite)

Aplicación web full-stack de gestión de tareas con estética **Y2K / Retro Web**, desarrollada con **Vue 3 (Composition API)** en el frontend y **Python (Flask + SQLite)** en el backend, sin dependencias externas de estilos (CSS3 puro) ni librerías de estado de terceros.

---

## Características Principales

* **Arquitectura Modular en Vue 3 (`<script setup>`):**
  * `BarraTituloRetro.vue`: Barra de ventana clásica con estado reactivo local (`ref`) y estilos aislados (`<style scoped>`).
  * `EncabezadoAplicacion.vue`: Título y descripción del sistema.
  * `BarraNavegacionRetro.vue`: Navegación SPA sin recarga mediante `<router-link>` y resaltado automático de ruta activa.
  * `ListaDeTareas.vue`: Lógica principal de tareas, filtros reactivos (`computed`), validación nativa sin librerías externas y consumo de API REST con `fetch()` y `async/await`.
  * `ElementoTarea.vue`: Componente hijo que recibe datos mediante `defineProps` y notifica cambios de estado o eliminaciones al padre con `defineEmits`.
  * `BotonRetro.vue`: Botón reutilizable parametrizado mediante `defineProps` (`texto`, `pequeno`, `activo`, `deshabilitado`).
  * `RelojSistemaRetro.vue`: Temporizador de sesión con control de ciclo de vida (`onMounted` y `onUnmounted`) para limpiar intervalos.
* **Enrutamiento SPA con Vue Router 4:** Vistas independientes (`VistaTareas.vue` y `VistaSesion.vue`) renderizadas dinámicamente mediante `<router-view />`.
* **Persistencia Full-Stack:** API REST en Python (`Flask` + `sqlite3`) que almacena las tareas en una base de datos SQLite local y sirve el frontend compilado (`frontend/dist/`) desde un único servidor en el puerto `5007`.

---

## Tecnologías Utilizadas

* **Frontend:** Vue 3 (Composition API), Vue Router 4, Vite, JavaScript (ES6+), CSS3 puro con variables personalizadas.
* **Backend:** Python 3, Flask, Flask-CORS, SQLite3 (`sqlite3` nativo), gestor de paquetes `uv`.
* **Control de Versiones:** Jujutsu (`jj`) y GitHub.

---

## Estructura del Proyecto

```text
vue-interactive-todo/
├── backend/
│   ├── app.py               # Servidor Flask, endpoints REST y servicio de archivos estáticos
│   ├── pyproject.toml       # Dependencias del backend gestionadas con uv
│   └── uv.lock
├── frontend/
│   ├── index.html
│   ├── package.json
│   └── src/
│       ├── main.js          # Punto de entrada y registro de Vue Router
│       ├── style.css        # Estilos globales Y2K / Retro Web
│       ├── App.vue          # Contenedor principal de la ventana retro
│       ├── components/      # Componentes SFC reutilizables
│       ├── router/          # Configuración de rutas (index.js)
│       └── views/           # Vistas de página (VistaTareas.vue, VistaSesion.vue)
└── README.md
