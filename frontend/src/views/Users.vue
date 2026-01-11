<template>
  <div class="users-page">
    <div class="header-actions">
      <div>
        <h1>{{ $t('users.title') }}</h1>
        <p class="subtitle">{{ $t('users.subtitle') }}</p>
      </div>
      <div class="header-right">
        <input 
          v-model="searchQuery" 
          @input="handleSearch" 
          :placeholder="$t('users.searchPlaceholder')" 
          class="search-input"
        />
        <button @click="showAddModal = true">{{ $t('users.addNew') }}</button>
      </div>
    </div>

    <!-- Add/Edit User Modal -->
    <div v-if="showAddModal || editingUser" class="modal-overlay">
      <div class="modal-content">
        <h2>{{ editingUser ? $t('users.editUser') : $t('users.addNew') }}</h2>
        <form @submit.prevent="saveUser">
          <div class="form-group">
            <label>{{ $t('users.username') }}</label>
            <input v-model="userForm.username" type="text" required :disabled="!!editingUser" minlength="3" maxlength="20" />
          </div>
          <div class="form-group">
            <label>{{ $t('users.email') }}</label>
            <input v-model="userForm.email" type="email" required maxlength="100" />
          </div>
          <div class="form-group">
            <label>{{ $t('users.password') }} {{ editingUser ? $t('users.passwordHint') : '' }}</label>
            <input v-model="userForm.password" type="password" :required="!editingUser" minlength="6" maxlength="40" />
          </div>
          <div class="form-group checkbox">
            <label>
              <input 
                type="checkbox" 
                v-model="userForm.is_superuser" 
                :disabled="editingUser && editingUser.id === authStore.user?.id"
              />
              {{ $t('users.isSuperuser') }}
            </label>
            <small v-if="editingUser && editingUser.id === authStore.user?.id" class="hint">
              {{ $t('users.cannotDemoteSelf') }}
            </small>
          </div>
          <div class="form-group checkbox">
            <label>
              <input 
                type="checkbox" 
                v-model="userForm.is_active" 
                :disabled="editingUser && editingUser.id === authStore.user?.id"
              />
              {{ $t('users.isActive') }}
            </label>
          </div>
          <div class="modal-actions">
            <button type="button" class="secondary" @click="closeModal">{{ $t('common.cancel') }}</button>
            <button type="submit">{{ $t('common.save') }}</button>
          </div>
        </form>
      </div>
    </div>

    <div class="users-table-container">
      <div v-if="loading" class="loading-overlay">
        <div class="spinner"></div>
      </div>
      <table class="users-table">
        <thead>
          <tr>
            <th>{{ $t('users.table.id') }}</th>
            <th>{{ $t('users.table.username') }}</th>
            <th>{{ $t('users.table.email') }}</th>
            <th>{{ $t('users.table.role') }}</th>
            <th>{{ $t('users.table.status') }}</th>
            <th>{{ $t('common.actions') }}</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in users" :key="user.id">
            <td>{{ user.id }}</td>
            <td>{{ user.username }}</td>
            <td>{{ user.email }}</td>
            <td>
              <span :class="['role-badge', user.is_superuser ? 'admin' : 'user']">
                {{ user.is_superuser ? $t('users.table.admin') : $t('users.table.user') }}
              </span>
            </td>
            <td>
              <span :class="['status-badge', user.is_active ? 'active' : 'inactive']">
                {{ user.is_active ? $t('users.table.active') : $t('users.table.inactive') }}
              </span>
            </td>
            <td>
              <div class="actions">
                <button @click="editUser(user)" class="secondary small">{{ $t('common.edit') }}</button>
                <button 
                  @click="deleteUser(user)" 
                  class="danger small"
                  :disabled="user.id === authStore.user?.id"
                >
                  {{ $t('common.delete') }}
                </button>
              </div>
            </td>
          </tr>
          <tr v-if="users.length === 0 && !loading">
            <td colspan="6" class="no-data">{{ $t('home.noPosts') }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Pagination -->
    <div v-if="totalPages > 1" class="pagination">
      <button 
        :disabled="currentPage === 1" 
        @click="changePage(currentPage - 1)"
        class="page-btn"
      >
        &laquo;
      </button>
      <span class="page-info">{{ currentPage }} / {{ totalPages }}</span>
      <button 
        :disabled="currentPage === totalPages" 
        @click="changePage(currentPage + 1)"
        class="page-btn"
      >
        &raquo;
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import api from '../api';
import { useAuthStore } from '../store/auth';
import { useToastStore } from '../store/toast';
import { useConfirmStore } from '../store/confirm';

const authStore = useAuthStore();
const toast = useToastStore();
const confirm = useConfirmStore();
const users = ref([]);
const showAddModal = ref(false);
const editingUser = ref(null);
const searchQuery = ref('');
const loading = ref(true);
const currentPage = ref(1);
const totalPages = ref(1);
const pageSize = ref(10);
let searchTimeout = null;

const userForm = ref({
  username: '',
  email: '',
  password: '',
  is_superuser: false,
  is_active: true
});

const fetchUsers = async () => {
  loading.value = true;
  try {
    const response = await api.get('/users/', {
      params: { 
        q: searchQuery.value || undefined,
        skip: (currentPage.value - 1) * pageSize.value,
        limit: pageSize.value
      }
    });
    users.value = response.data.items;
    totalPages.value = Math.ceil(response.data.total / pageSize.value);
  } catch (error) {
    console.error('Failed to fetch users:', error);
    toast.show('Failed to fetch users', 'error');
  } finally {
    loading.value = false;
  }
};

const changePage = (page) => {
  currentPage.value = page;
  fetchUsers();
};

const handleSearch = () => {
  currentPage.value = 1;
  clearTimeout(searchTimeout);
  searchTimeout = setTimeout(() => {
    fetchUsers();
  }, 300);
};

const editUser = (user) => {
  editingUser.value = user;
  userForm.value = {
    username: user.username,
    email: user.email,
    password: '',
    is_superuser: user.is_superuser,
    is_active: user.is_active
  };
};

const closeModal = () => {
  showAddModal.value = false;
  editingUser.value = null;
  userForm.value = { 
    username: '', 
    email: '', 
    password: '', 
    is_superuser: false,
    is_active: true
  };
};

const saveUser = async () => {
  // Basic email regex
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailRegex.test(userForm.value.email)) {
    toast.show('Please enter a valid email address', 'warning');
    return;
  }

  try {
    if (editingUser.value) {
      const updateData = { ...userForm.value };
      if (!updateData.password) delete updateData.password;
      await api.patch(`/users/${editingUser.value.id}`, updateData);
      toast.show('User updated successfully', 'success');
    } else {
      await api.post('/users/', userForm.value);
      toast.show('User created successfully', 'success');
    }
    closeModal();
    await fetchUsers();
  } catch (error) {
    toast.show('Failed to save user: ' + (error.response?.data?.detail || 'Unknown error'), 'error');
  }
};

const deleteUser = async (user) => {
  const confirmed = await confirm.ask(
    'Delete User',
    `Are you sure you want to delete user "${user.username}"? This action cannot be undone.`
  );
  
  if (!confirmed) return;
  
  try {
    await api.delete(`/users/${user.id}`);
    toast.show('User deleted', 'success');
    await fetchUsers();
  } catch (error) {
    toast.show('Failed to delete user', 'error');
  }
};

onMounted(fetchUsers);
</script>

<style scoped>
.users-page {
  padding: 1rem 0;
}

.header-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.header-right {
  display: flex;
  gap: 1rem;
  align-items: center;
}

.search-input {
  padding: 0.5rem 1rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 0.9rem;
  width: 250px;
}

.subtitle {
  color: #7f8c8d;
  margin: 0;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  width: 100%;
  max-width: 400px;
}

.checkbox {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.checkbox input {
  width: auto;
  margin: 0;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
  margin-top: 2rem;
}

.users-table-container {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.05);
  overflow: hidden;
  position: relative;
  min-height: 200px;
}

.loading-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(255, 255, 255, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 10;
}

.spinner {
  width: 30px;
  height: 30px;
  border: 3px solid #f3f3f3;
  border-top: 3px solid #42b983;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 1.5rem;
  margin-top: 2rem;
  padding: 1rem;
}

.page-btn {
  background: white;
  color: #42b983;
  border: 1px solid #42b983;
  padding: 0.4rem 0.8rem;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.1rem;
}

.page-btn:hover:not(:disabled) {
  background: #42b983;
  color: white;
}

.page-btn:disabled {
  border-color: #ddd;
  color: #ccc;
  cursor: not-allowed;
}

.page-info {
  font-weight: 500;
  color: #7f8c8d;
}

.no-data {
  text-align: center;
  padding: 3rem;
  color: #95a5a6;
}

.users-table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
}

.users-table th, .users-table td {
  padding: 1rem;
  border-bottom: 1px solid #eee;
}

.users-table th {
  background: #f8f9fa;
  font-weight: 600;
  color: #2c3e50;
}

.role-badge, .status-badge {
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 500;
}

.role-badge.admin { background: #e3f2fd; color: #1976d2; }
.role-badge.user { background: #f5f5f5; color: #616161; }

.status-badge.active { background: #e8f5e9; color: #2e7d32; }
.status-badge.inactive { background: #ffebee; color: #c62828; }

.actions {
  display: flex;
  gap: 0.5rem;
}

button.small {
  padding: 4px 8px;
  font-size: 0.8rem;
}

button.danger {
  background: #e74c3c;
  border-color: #e74c3c;
}

button.danger:hover {
  background: #c0392b;
}

button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
