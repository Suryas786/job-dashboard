<template>
  <div class="card">
    <!-- Profile Picture -->
    <img
      v-if="job.profile_picture"
      :src="job.profile_picture"
      class="card-image"
    />

    <div class="content">
      <h3>{{ job.title }}</h3>

      <p class="desc">
        {{ job.description.slice(0, 80) }}...
      </p>

      <div class="meta">
        <span class="badge">{{ job.status[0] }}</span>
        <span class="location">
          {{ job.city }}, {{ job.state }}
        </span>
      </div>

      <div class="actions">
        <button type="button" @click="onEdit">Edit</button>
        <button type="button" @click="onDuplicate">Duplicate</button>
        <button type="button" class="danger" @click="onDelete">
          Delete
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({ job: Object });
const emit = defineEmits(["edit", "duplicate", "delete"]);

const onEdit = () => emit("edit", props.job);
const onDuplicate = () => emit("duplicate", props.job.id);
const onDelete = () => emit("delete", props.job.id);
</script>

<style scoped>
.card {
  background: white;
  border-radius: 14px;
  overflow: hidden;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.06);
  display: flex;
  flex-direction: column;
}

.card-image {
  width: 100%;
  height: 160px;
  object-fit: cover;
}

.content {
  padding: 16px;
}

.desc {
  font-size: 14px;
  color: #6b7280;
}

.meta {
  display: flex;
  justify-content: space-between;
  margin: 12px 0;
}

.badge {
  background: #e0e7ff;
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 12px;
}

.actions {
  display: flex;
  gap: 8px;
}

.actions button {
  padding: 6px 12px;
  border-radius: 6px;
  border: none;
}

.danger {
  background: #fee2e2;
  color: #991b1b;
}
</style>
