<template>
  <div class="register-container">
    <div class="register-card">
      <h1>{{ $t('register.title') }}</h1>
      <p class="register-subtitle">{{ $t('register.subtitle') }}</p>
      
      <form @submit.prevent="handleRegister" class="register-form">
        <div class="form-group">
          <label>{{ $t('register.username') }}</label>
          <input v-model="username" type="text" :placeholder="$t('register.username')" required minlength="3" maxlength="20" />
        </div>
        <div class="form-group">
          <label>{{ $t('register.email') }}</label>
          <input v-model="email" type="email" placeholder="your@email.com" required maxlength="100" />
        </div>
        <div class="form-group">
          <label>{{ $t('register.password') }}</label>
          <input v-model="password" type="password" placeholder="••••••••" required minlength="6" maxlength="40" />
        </div>
        <div class="form-group">
          <label>{{ $t('register.confirmPassword') }}</label>
          <input v-model="confirmPassword" type="password" placeholder="••••••••" required minlength="6" maxlength="40" />
        </div>
        <button type="submit" class="register-btn" :disabled="loading">
          {{ loading ? $t('register.creating') : $t('register.signUp') }}
        </button>
      </form>
      
      <div class="register-footer">
        <p>{{ $t('register.hasAccount') }} <router-link to="/login">{{ $t('register.signIn') }}</router-link></p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import api from '../api';
import { useRouter } from 'vue-router';
import { useToastStore } from '../store/toast';

const username = ref('');
const email = ref('');
const password = ref('');
const confirmPassword = ref('');
const loading = ref(false);
const router = useRouter();
const toast = useToastStore();

const handleRegister = async () => {
  // Basic email regex
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailRegex.test(email.value)) {
    toast.show('Please enter a valid email address', 'warning');
    return;
  }

  if (password.value !== confirmPassword.value) {
    toast.show('Passwords do not match', 'warning');
    return;
  }

  loading.value = true;
  try {
    await api.post('/auth/register', {
      username: username.value,
      email: email.value,
      password: password.value
    });
    toast.show('Account created! Please login.', 'success');
    router.push('/login');
  } catch (error) {
    const detail = error.response?.data?.detail || 'Registration failed';
    toast.show(detail, 'error');
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.register-container {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 4rem 0;
}

.register-card {
  background: white;
  padding: 2.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.08);
  width: 100%;
  max-width: 400px;
  text-align: center;
}

h1 {
  margin-bottom: 0.5rem;
  font-size: 2rem;
}

.register-subtitle {
  color: #7f8c8d;
  margin-bottom: 2rem;
}

.register-form {
  text-align: left;
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 600;
  color: #2c3e50;
}

.register-btn {
  width: 100%;
  padding: 0.8rem;
  font-size: 1rem;
  margin-top: 1rem;
}

.register-footer {
  margin-top: 2rem;
  padding-top: 1.5rem;
  border-top: 1px solid #eee;
  color: #7f8c8d;
}

.register-footer a {
  color: #42b983;
  font-weight: 600;
}
</style>
