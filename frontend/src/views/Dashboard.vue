<template>
  <div class="dashboard">
    <!-- Header -->
    <header class="header">
      <h1>Job Dashboard</h1>

      <div class="actions">
        <input
          v-model="search"
          placeholder="Search jobs..."
          class="search"
        />

        <select v-model="filterStatus" class="filter">
          <option value="">All Status</option>
          <option v-for="s in statuses" :key="s">{{ s }}</option>
        </select>

        <button class="btn primary" @click="openCreate">
          Post Job
        </button>

        <button class="btn secondary" @click="showAnalytics = true">
          Analytics
        </button>
      </div>
    </header>

    <!-- Content -->
    <Loader v-if="loading" />

    <EmptyState v-else-if="filteredJobs.length === 0" />

    <div class="grid">
      <JobCard
        v-for="job in filteredJobs"
        :key="job.id"
        :job="job"
        @edit="openEdit"
        @delete="deleteJob"
        @duplicate="duplicateJob"
      />
    </div>

    <!-- Modals -->
    <JobFormDialog
      v-if="showForm"
      :jobData="selectedJob"
      @saved="fetchJobs"
      @close="showForm = false"
    />

    <AnalyticsDialog
      v-if="showAnalytics"
      @close="showAnalytics = false"
    />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";
import api from "../services/api";
import JobCard from "../components/JobCard.vue";
import JobFormDialog from "../components/JobFormDialog.vue";
import AnalyticsDialog from "../components/AnalyticsDialog.vue";
import Loader from "../components/Loader.vue";
import EmptyState from "../components/EmptyState.vue";

const jobs = ref([]);
const loading = ref(true);
const search = ref("");
const filterStatus = ref("");
const showForm = ref(false);
const showAnalytics = ref(false);
const selectedJob = ref(null);

const statuses = ["Draft", "Requested", "Posted", "Filled"];

const fetchJobs = async () => {
  loading.value = true;
  const res = await api.get("jobs/");
  jobs.value = res.data;
  loading.value = false;
};

onMounted(fetchJobs);

const filteredJobs = computed(() => {
  const q = search.value.trim().toLowerCase();

  return jobs.value.filter(job => {
    return (
      job.title?.toLowerCase().includes(q) ||
      job.city?.toLowerCase().includes(q) ||
      job.state?.toLowerCase().includes(q)
    );
  });
});


const openCreate = () => {
  selectedJob.value = null;
  showForm.value = true;
};

const openEdit = job => {
  selectedJob.value = job;
  showForm.value = true;
};

const deleteJob = async id => {
  if (!confirm("Delete this job?")) return;
  await api.delete(`jobs/${id}/`);
  fetchJobs();
};

const duplicateJob = async id => {
  await api.post(`jobs/${id}/duplicate/`);
  fetchJobs();
};
</script>

<style scoped>
.dashboard {
  padding: 30px;
  max-width: 1300px;
  margin: auto;
}

.header {
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 16px;
  margin-bottom: 30px;
}

.actions {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.search,
.filter {
  padding: 8px 12px;
  border-radius: 6px;
  border: 1px solid #d1d5db;
}

.btn {
  padding: 8px 14px;
  border-radius: 6px;
  border: none;
}

.primary {
  background: #2563eb;
  color: white;
}

.secondary {
  background: #e5e7eb;
}

.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 20px;
}
</style>
