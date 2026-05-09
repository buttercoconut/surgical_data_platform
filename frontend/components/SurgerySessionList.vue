<template>
  <div class="session-list">
    <h2>Surgery Sessions</h2>
    <div v-if="loading" class="loading">Loading sessions...</div>
    <ul v-else>
      <li v-for="session in sessions" :key="session.id">
        <strong>{{ session.id }}</strong> - {{ session.start_time }} to {{ session.end_time }}
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { getSessions } from '@/services/api';

const loading = ref(true);
const sessions = ref([]);

const fetchSessions = async () => {
  try {
    const data = await getSessions();
    sessions.value = data;
  } catch (e) {
    console.error('Error fetching sessions', e);
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchSessions();
});
</script>

<style scoped>
.session-list {
  padding: 20px;
}
.loading {
  font-style: italic;
}
</style>
