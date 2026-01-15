<template>
  <div class="overlay">
    <form class="modal" novalidate @submit.prevent="submit">

      <h3>{{ jobData ? "Edit Job" : "Post Job" }}</h3>

      <!-- Profile Picture Upload -->
      <div class="image-upload">
        <label>Job Profile Picture</label>

        <input type="file" accept="image/*" @change="onImageChange" />

        <img
          v-if="preview"
          :src="preview"
          class="preview-image"
        />
      </div>

      <input v-model="job.title" placeholder="Job Title" required />
      <textarea v-model="job.description" placeholder="Description" />

      <select multiple v-model="job.status">
        <option v-for="s in statuses" :key="s">{{ s }}</option>
      </select>

      <select multiple v-model="job.category">
        <option v-for="c in categories" :key="c">{{ c }}</option>
      </select>

      <input v-model="job.city" placeholder="City" />
      <input v-model="job.state" placeholder="State" />

      <input v-model="job.address" placeholder="Address" />

<input type="date" v-model="job.start_date" />
<input type="date" v-model="job.end_date" />


      <div class="actions">
       <button type="submit" class="primary">Save</button>
       <button type="button" @click="$emit('close')">Cancel</button>

      </div>
    </form>
  </div>
</template>

<script setup>
import { reactive, watch, ref } from "vue";
import api from "../services/api";

const props = defineProps({ jobData: Object });
const emit = defineEmits(["saved", "close"]);

const statuses = ["Draft", "Requested", "Posted", "Filled"];
const categories = ["Full-time", "Part-time", "Intern"];

const job = reactive({
  title: "",
  description: "",
  status: ["Draft"],
  category: ["Full-time"],
  address: "",
  city: "",
  state: "",
  start_date: "",
  end_date: "",
});

const imageFile = ref(null);
const preview = ref(null);

/* Prefill on edit */
watch(
  () => props.jobData,
  (val) => {
    if (val) {
      Object.assign(job, val);
      preview.value = val.profile_picture || null;
    }
  },
  { immediate: true }
);

const onImageChange = (e) => {
  imageFile.value = e.target.files[0];
  preview.value = URL.createObjectURL(imageFile.value);
};

const submit = async () => {
  if (!job.title || !job.description) {
    alert("Title & description required");
    return;
  }

  if (!job.start_date || !job.end_date) {
    alert("Dates required");
    return;
  }

  const fd = new FormData();

  fd.append("title", job.title);
  fd.append("description", job.description);
  fd.append("address", job.address);
  fd.append("city", job.city);
  fd.append("state", job.state);

  fd.append("start_date", job.start_date);
  fd.append("end_date", job.end_date);

  fd.append("status", job.status.join(","));
fd.append("category", job.category.join(","));


  if (imageFile.value) {
    fd.append("profile_picture", imageFile.value);
  }

  try {
    if (props.jobData) {
      await api.put(`jobs/${props.jobData.id}/`, fd);
    } else {
      await api.post("jobs/", fd);
    }

    emit("saved");
    emit("close");
  } catch (err) {
    console.error("FINAL ERROR:", err.response?.data);
    alert(
      "Backend error:\n" +
      JSON.stringify(err.response?.data, null, 2)
    );
  }
};



</script>

<style scoped>
.overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.45);
  z-index: 9999;
  display: flex;
  justify-content: center;
  align-items: center;
}

.modal {
  background: white;
  padding: 20px;
  border-radius: 12px;
  width: 450px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.image-upload {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.preview-image {
  width: 100%;
  height: 140px;
  object-fit: cover;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
}

.actions {
  display: flex;
  justify-content: space-between;
}
</style>
