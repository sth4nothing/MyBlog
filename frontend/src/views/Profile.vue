<template>
  <div class="profile-page">
    <h1>{{ $t('profile.title') }}</h1>
    <p class="subtitle">{{ $t('profile.subtitle') }}</p>

    <div class="profile-card">
      <form @submit.prevent="updateProfile">
        <div class="form-group">
          <label>{{ $t('profile.username') }}</label>
          <input v-model="profileForm.username" type="text" disabled />
          <small>{{ $t('profile.usernameHint') }}</small>
        </div>

        <div class="form-group">
          <label>{{ $t('profile.email') }}</label>
          <input v-model="profileForm.email" type="email" required maxlength="100" />
        </div>

        <hr />

        <h3>{{ $t('profile.changePassword') }}</h3>
        <p class="section-desc">{{ $t('profile.passwordDesc') }}</p>

        <div class="form-group">
          <label>{{ $t('profile.newPassword') }}</label>
          <input v-model="profileForm.password" type="password" :placeholder="$t('profile.newPassword')" minlength="6" maxlength="40" />
        </div>

        <div class="form-group">
          <label>{{ $t('profile.confirmPassword') }}</label>
          <input v-model="confirmPassword" type="password" :placeholder="$t('profile.confirmPassword')" minlength="6" maxlength="40" />
        </div>

        <div class="form-actions">
          <button type="submit" :disabled="loading">
            {{ loading ? $t('common.loading') : $t('profile.updateProfile') }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useAuthStore } from '../store/auth';
import { useToastStore } from '../store/toast';
import { useI18n } from 'vue-i18n';
import api from '../api';

const { t } = useI18n();
const authStore = useAuthStore();
const toast = useToastStore();
const loading = ref(false);
const confirmPassword = ref('');

const profileForm = ref({
  username: '',
  email: '',
  password: ''
});

onMounted(() => {
  if (authStore.user) {
    profileForm.value.username = authStore.user.username;
    profileForm.value.email = authStore.user.email;
  }
});

const updateProfile = async () => {
  // Basic email regex
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailRegex.test(profileForm.value.email)) {
    toast.show('Please enter a valid email address', 'warning');
    return;
  }

  if (profileForm.value.password && profileForm.value.password !== confirmPassword.value) {
    toast.show(t('profile.passwordMismatch'), 'warning');
    return;
  }

  loading.value = true;
  try {
    const updateData = { email: profileForm.value.email };
    if (profileForm.value.password) {
      updateData.password = profileForm.value.password;
    }

    const response = await api.patch(`/users/${authStore.user.id}`, updateData);
    
    // Update local store with new user data
    authStore.user = response.data;
    
    toast.show(t('profile.updateSuccess'), 'success');
    profileForm.value.password = '';
    confirmPassword.value = '';
  } catch (error) {
    toast.show(t('profile.updateFailed') + ': ' + (error.response?.data?.detail || 'Unknown error'), 'error');
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.profile-page {
  max-width: 800px;
  margin: 0 auto;
  padding: 2rem 0;
}

.subtitle {
  color: #7f8c8d;
  margin-bottom: 2rem;
}

.profile-card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.08);
}

h3 {
  margin-top: 2rem;
  margin-bottom: 0.5rem;
}

.section-desc {
  font-size: 0.9rem;
  color: #7f8c8d;
  margin-bottom: 1.5rem;
}

hr {
  border: 0;
  border-top: 1px solid #eee;
  margin: 2rem 0;
}

.form-actions {
  margin-top: 2rem;
  display: flex;
  justify-content: flex-end;
}

small {
  color: #95a5a6;
  display: block;
  margin-top: 0.25rem;
}
</style>
