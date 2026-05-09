<template>
  <div class="dashboard">
    <h2>Surgical Instrument Dashboard</h2>
    <div v-if="loading" class="loading">Loading data...</div>
    <div v-else>
      <canvas id="instrumentChart"></canvas>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue';
import { getInstrumentData } from '@/services/api';
import Chart from 'chart.js/auto';

const loading = ref(true);
const chartInstance = ref(null);
const intervalId = ref(null);

const fetchData = async () => {
  try {
    const data = await getInstrumentData();
    const labels = data.map(d => new Date(d.timestamp).toLocaleTimeString());
    const values = data.map(d => d.data_value);
    const ctx = document.getElementById('instrumentChart').getContext('2d');
    if (chartInstance.value) {
      chartInstance.value.data.labels = labels;
      chartInstance.value.data.datasets[0].data = values;
      chartInstance.value.update();
    } else {
      chartInstance.value = new Chart(ctx, {
        type: 'line',
        data: {
          labels,
          datasets: [{
            label: 'Instrument Data',
            data: values,
            borderColor: 'rgba(75,192,192,1)',
            fill: false
          }]
        },
        options: {
          responsive: true,
          scales: {
            x: { display: true, title: { display: true, text: 'Time' } },
            y: { display: true, title: { display: true, text: 'Value' } }
          }
        }
      });
    }
  } catch (e) {
    console.error('Error fetching instrument data', e);
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchData();
  intervalId.value = setInterval(fetchData, 5000); // refresh every 5s
});

onBeforeUnmount(() => {
  clearInterval(intervalId.value);
});
</script>

<style scoped>
.dashboard {
  padding: 20px;
}
.loading {
  font-style: italic;
}
</style>
