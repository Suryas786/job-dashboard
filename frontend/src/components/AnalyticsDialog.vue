<template>
  <div class="overlay">
    <div class="modal">
      <h3>Job Analytics</h3>

      <div v-if="loading">Loading analytics...</div>

      <div v-else class="chart-container">
        <Pie :data="chartData" :options="options" />
      </div>

      <button type="button" @click="$emit('close')">Close</button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { Pie } from "vue-chartjs";
import "../chartConfig"; // 🔴 VERY IMPORTANT
import api from "../services/api";

const loading = ref(true);

const chartData = ref({
  labels: [],
  datasets: [
    {
      backgroundColor: ["#2563eb", "#16a34a", "#f59e0b", "#dc2626"],
      data: [],
    },
  ],
});

const options = {
  responsive: true,
  maintainAspectRatio: false,
};

onMounted(async () => {
  try {
    const res = await api.get("jobs/analytics/");

    // Example expected backend response:
    // { status: [{ status: "Draft", count: 2 }, ...] }

    chartData.value.labels = res.data.status.map(
      (item) => item.status
    );

    chartData.value.datasets[0].data = res.data.status.map(
      (item) => item.count
    );
  } catch (err) {
    console.error("Analytics error:", err);
  } finally {
    loading.value = false;
  }
});
</script>

<style scoped>
.overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.45);
  z-index: 9999;
  display: flex;
  justify-content: center;
  align-items: center;
}

.modal {
  background: white;
  padding: 20px;
  border-radius: 12px;
  width: 500px;
}

.chart-container {
  height: 300px; /* 🔴 REQUIRED */
}
</style>
