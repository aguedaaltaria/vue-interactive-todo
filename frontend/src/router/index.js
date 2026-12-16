import { createRouter, createWebHistory } from 'vue-router';
import VistaTareas from '../views/VistaTareas.vue';
import VistaSesion from '../views/VistaSesion.vue';

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'tareas',
      component: VistaTareas
    },
    {
      path: '/sesion',
      name: 'sesion',
      component: VistaSesion
    }
  ]
});

export default router;