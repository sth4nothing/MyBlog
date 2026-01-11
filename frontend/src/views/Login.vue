<template>
  <div class="login-container">
    <div class="login-card">
      <h1>{{ $t('login.title') }}</h1>
      <p class="login-subtitle">{{ $t('login.subtitle') }}</p>
      
      <form @submit.prevent="handleLogin" class="login-form">
        <div class="form-group">
          <label>{{ $t('login.username') }}</label>
          <input v-model="username" type="text" :placeholder="$t('login.username')" required />
        </div>
        <div class="form-group">
          <label>{{ $t('login.password') }}</label>
          <input v-model="password" type="password" placeholder="••••••••" required />
        </div>
        <button type="submit" class="login-btn" :disabled="loading">
          {{ loading ? $t('login.signingIn') : $t('login.signIn') }}
        </button>
      </form>
      
      <div class="login-footer">
        <p>{{ $t('login.noAccount') }} <router-link to="/register">{{ $t('login.signUp') }}</router-link></p>
        <p class="demo-hint">Default: admin / password123</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* ... existing styles ... */
.login-footer {
  margin-top: 2rem;
  padding-top: 1.5rem;
  border-top: 1px solid #eee;
  color: #7f8c8d;
}

.login-footer a {
  color: #42b983;
  font-weight: 600;
}

.demo-hint {
  margin-top: 1rem;
  font-size: 0.85rem;
  opacity: 0.7;
}
</style>

<script setup>
import { ref } from 'vue';
import { useAuthStore } from '../store/auth';
import { useRouter } from 'vue-router';
import { useToastStore } from '../store/toast';

const username = ref('');
const password = ref('');
const loading = ref(false);
const authStore = useAuthStore();
const router = useRouter();
const toast = useToastStore();

const handleLogin = async () => {
  loading.value = true;
  try {
    await authStore.login(username.value, password.value);
    toast.show('Welcome back!', 'success');
    router.push('/');
  } catch (error) {
    toast.show('Login failed. Please check your credentials.', 'error');
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 4rem 0;
}

.login-card {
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

.login-subtitle {
  color: #7f8c8d;
  margin-bottom: 2rem;
}

.login-form {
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

.login-btn {
  width: 100%;
  padding: 0.8rem;
  font-size: 1.1rem;
  margin-top: 1rem;
}

.login-footer {
  margin-top: 2rem;
  font-size: 0.85rem;
  color: #bdc3c7;
}
</style>
