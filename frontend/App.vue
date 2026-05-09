<template>
  <div id="app">
    <router-view />
  </div>
</template>

<script setup>
import { createRouter, createWebHistory } from 'vue-router';
import SurgicalInstrumentDashboard from '@/components/SurgicalInstrumentDashboard.vue';
import SurgerySessionList from '@/components/SurgerySessionList.vue';
import UserAuthentication from '@/components/UserAuthentication.vue';

const routes = [
  { path: '/', component: SurgicalInstrumentDashboard },
  { path: '/sessions', component: SurgerySessionList },
  { path: '/login', component: UserAuthentication },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token');
  if (to.path !== '/login' && !token) {
    next('/login');
  } else {
    next();
  }
});

export default router;
</script>
