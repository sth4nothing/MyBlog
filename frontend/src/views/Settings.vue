<template>
  <div class="settings-page">
    <h1>{{ $t('settings.title') }}</h1>
    <p class="subtitle">{{ $t('settings.subtitle') }}</p>

    <div class="settings-card">
      <form @submit.prevent="saveSettings">
        <div class="form-group">
          <label>{{ $t('settings.siteTitle') }}</label>
          <input v-model="settings.title" type="text" required placeholder="e.g. My Awesome Blog" />
        </div>

        <div class="form-group">
          <label>{{ $t('settings.siteSubtitle') }}</label>
          <input v-model="settings.subtitle" type="text" required placeholder="e.g. Sharing my journey in tech" />
        </div>

        <div class="form-group">
          <label>{{ $t('settings.footerText') }}</label>
          <input v-model="settings.footer_text" type="text" required placeholder="e.g. © 2025 MyBlog. All rights reserved." />
        </div>

        <div class="form-actions">
          <button type="submit" :disabled="loading">
            {{ loading ? $t('settings.saving') : $t('settings.saveSettings') }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api from '../api';
import { useSettingsStore } from '../store/settings';
import { useToastStore } from '../store/toast';
import { useI18n } from 'vue-i18n';

const { t } = useI18n();
const settingsStore = useSettingsStore();
const toast = useToastStore();
const settings = ref({
  title: '',
  subtitle: '',
  footer_text: ''
});
const loading = ref(false);

const fetchSettings = async () => {
  try {
    const response = await api.get('/settings/');
    settings.value = response.data;
  } catch (error) {
    console.error('Failed to fetch settings:', error);
  }
};

const saveSettings = async () => {
  loading.value = true;
  try {
    const response = await api.patch('/settings/', settings.value);
    settingsStore.siteSettings = response.data;
    document.title = response.data.title;
    toast.show(t('settings.saveSuccess'), 'success');
  } catch (error) {
    toast.show(t('settings.saveFailed') + ': ' + (error.response?.data?.detail || 'Unknown error'), 'error');
  } finally {
    loading.value = false;
  }
};

onMounted(fetchSettings);
</script>

<style scoped>
.settings-page {
  max-width: 1000px;
  margin: 0 auto;
  padding: 2rem 0;
}

.subtitle {
  color: #7f8c8d;
  margin-bottom: 2rem;
}

.settings-card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.08);
}

.form-actions {
  margin-top: 2rem;
  display: flex;
  justify-content: flex-end;
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 600;
  color: #34495e;
  font-size: 0.95rem;
}
</style>
