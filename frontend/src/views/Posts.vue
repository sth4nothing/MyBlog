<template>
  <div class="posts-manage">
    <header class="manage-header">
      <h1>{{ $t('posts.title') }}</h1>
      <div class="header-actions">
        <router-link to="/edit" class="button">{{ $t('posts.createNew') }}</router-link>
      </div>
    </header>

    <div class="manage-controls">
      <div class="search-box">
        <input 
          v-model="searchQuery" 
          @input="handleSearch" 
          :placeholder="$t('posts.searchPlaceholder')" 
          class="search-input"
        />
      </div>
      
      <div class="filter-group">
        <select v-if="authStore.isAdmin" v-model="filterAuthor" @change="handleFilterChange" class="filter-select author-select">
          <option :value="null">{{ $t('posts.filters.allAuthors') }}</option>
          <option v-for="user in users" :key="user.id" :value="user.id">
            {{ user.username }}
          </option>
        </select>

        <select v-model="filterStatus" @change="handleFilterChange" class="filter-select">
          <option :value="null">{{ $t('posts.filters.allStatus') }}</option>
          <option :value="true">{{ $t('posts.status.published') }}</option>
          <option :value="false">{{ $t('posts.status.draft') }}</option>
        </select>
      </div>

      <div class="batch-actions" v-if="selectedIds.length > 0">
        <span>{{ $t('posts.selected', { count: selectedIds.length }) }}</span>
        <button @click="batchPublish" class="secondary small">{{ $t('posts.batch.publish') }}</button>
        <button @click="batchUnpublish" class="secondary small">{{ $t('posts.batch.unpublish') }}</button>
        <button @click="batchDelete" class="danger small">{{ $t('posts.batch.delete') }}</button>
        <button @click="batchExport" class="small">{{ $t('posts.batch.export') }}</button>
      </div>
    </div>

    <div class="posts-table-wrapper">
      <div v-if="loading" class="loading-overlay">
        <div class="spinner"></div>
      </div>
      <table class="posts-table">
        <thead>
          <tr>
            <th class="checkbox-cell">
              <label class="custom-checkbox">
                <input type="checkbox" @change="toggleAll" :checked="isAllSelected" />
                <span class="checkmark"></span>
              </label>
            </th>
            <th>{{ $t('posts.table.title') }}</th>
            <th v-if="authStore.isAdmin">{{ $t('posts.table.author') }}</th>
            <th>{{ $t('posts.table.status') }}</th>
            <th @click="toggleSort" class="sortable-header">
              {{ $t('posts.table.createdAt') }}
              <span class="sort-icon">
                {{ sortOrder === 'desc' ? '▼' : '▲' }}
              </span>
            </th>
            <th>{{ $t('posts.table.actions') }}</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="post in posts" :key="post.id" :class="{ selected: selectedIds.includes(post.id) }">
            <td class="checkbox-cell">
              <label class="custom-checkbox">
                <input 
                  type="checkbox" 
                  :value="post.id" 
                  v-model="selectedIds" 
                />
                <span class="checkmark"></span>
              </label>
            </td>
            <td>
              <router-link :to="'/post/' + post.id">{{ post.title }}</router-link>
            </td>
            <td v-if="authStore.isAdmin">
              {{ post.author?.username || $t('common.unknown') }}
            </td>
            <td>
              <span :class="['status-badge', post.is_published ? 'published' : 'draft']">
                {{ post.is_published ? $t('posts.status.published') : $t('posts.status.draft') }}
              </span>
            </td>
            <td>{{ formatDateTime(post.created_at) }}</td>
            <td class="actions-cell">
              <router-link :to="'/edit/' + post.id" class="edit-btn">{{ $t('common.edit') }}</router-link>
              <button @click="deleteSingle(post)" class="text-danger">{{ $t('common.delete') }}</button>
            </td>
          </tr>
          <tr v-if="posts.length === 0 && !loading">
            <td :colspan="authStore.isAdmin ? 6 : 5" class="no-data">{{ $t('home.noPosts') }}</td>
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
import { ref, onMounted, computed } from 'vue';
import api from '../api';
import { useAuthStore } from '../store/auth';
import { useToastStore } from '../store/toast';
import { useConfirmStore } from '../store/confirm';

const posts = ref([]);
const users = ref([]);
const searchQuery = ref('');
const filterAuthor = ref(null);
const filterStatus = ref(null);
const sortOrder = ref('desc');
const selectedIds = ref([]);
const loading = ref(true);
const currentPage = ref(1);
const totalPages = ref(1);
const pageSize = ref(10);
let searchTimeout = null;

const authStore = useAuthStore();
const toast = useToastStore();
const confirm = useConfirmStore();

const fetchPosts = async () => {
  loading.value = true;
  try {
    const response = await api.get('/posts/', {
      params: {
        manage: true,
        q: searchQuery.value || undefined,
        author_id: filterAuthor.value || undefined,
        is_published: filterStatus.value === null ? undefined : filterStatus.value,
        order: sortOrder.value,
        skip: (currentPage.value - 1) * pageSize.value,
        limit: pageSize.value
      }
    });
    posts.value = response.data.items;
    totalPages.value = Math.ceil(response.data.total / pageSize.value);
  } catch (error) {
    toast.show('Failed to fetch posts', 'error');
  } finally {
    loading.value = false;
  }
};

const changePage = (page) => {
  currentPage.value = page;
  fetchPosts();
};

const handleSearch = () => {
  currentPage.value = 1; // Reset to first page on search
  clearTimeout(searchTimeout);
  searchTimeout = setTimeout(fetchPosts, 300);
};

const handleFilterChange = () => {
  currentPage.value = 1;
  fetchPosts();
};

const fetchUsers = async () => {
  if (!authStore.isAdmin) return;
  try {
    const response = await api.get('/users/');
    users.value = response.data;
  } catch (error) {
    console.error('Failed to fetch users:', error);
  }
};

const toggleSort = () => {
  sortOrder.value = sortOrder.value === 'desc' ? 'asc' : 'desc';
  fetchPosts();
};

const isAllSelected = computed(() => {
  return posts.value.length > 0 && selectedIds.value.length === posts.value.length;
});

const toggleAll = (e) => {
  if (e.target.checked) {
    selectedIds.value = posts.value.map(p => p.id);
  } else {
    selectedIds.value = [];
  }
};

const batchPublish = async () => {
  try {
    await api.post('/posts/batch-publish', { ids: selectedIds.value });
    toast.show('Posts published', 'success');
    fetchPosts();
    selectedIds.value = [];
  } catch (error) {
    toast.show('Batch publish failed', 'error');
  }
};

const batchUnpublish = async () => {
  try {
    await api.post('/posts/batch-unpublish', { ids: selectedIds.value });
    toast.show('Posts unpublished', 'success');
    fetchPosts();
    selectedIds.value = [];
  } catch (error) {
    toast.show('Batch unpublish failed', 'error');
  }
};

const batchDelete = async () => {
  const confirmed = await confirm.ask('Batch Delete', `Are you sure you want to delete ${selectedIds.value.length} posts?`);
  if (!confirmed) return;

  try {
    await api.post('/posts/batch-delete', { ids: selectedIds.value });
    toast.show('Posts deleted', 'success');
    fetchPosts();
    selectedIds.value = [];
  } catch (error) {
    toast.show('Batch delete failed', 'error');
  }
};

const batchExport = async () => {
  try {
    const ids = selectedIds.value.join(',');
    const response = await api.get(`/posts/export?ids=${ids}`, {
      responseType: 'blob'
    });
    
    let filename = selectedIds.value.length === 1 ? 'post.md' : 'posts_export.zip';
    const disposition = response.headers['content-disposition'];
    if (disposition) {
      const utf8Match = disposition.match(/filename\*=UTF-8''([^;]+)/);
      if (utf8Match) {
        filename = decodeURIComponent(utf8Match[1]);
      } else {
        const normalMatch = disposition.match(/filename="?([^";]+)"?/);
        if (normalMatch) filename = normalMatch[1];
      }
    }

    const url = window.URL.createObjectURL(new Blob([response.data]));
    const link = document.createElement('a');
    link.href = url;
    link.setAttribute('download', filename);
    document.body.appendChild(link);
    link.click();
    link.remove();
    window.URL.revokeObjectURL(url);
  } catch (error) {
    toast.show('Export failed', 'error');
  }
};

const deleteSingle = async (post) => {
  const confirmed = await confirm.ask('Delete Post', `Are you sure you want to delete "${post.title}"?`);
  if (!confirmed) return;

  try {
    await api.delete(`/posts/${post.id}`);
    toast.show('Post deleted', 'success');
    fetchPosts();
  } catch (error) {
    toast.show('Delete failed', 'error');
  }
};

const formatDateTime = (dateStr) => {
  if (!dateStr) return '';
  const date = new Date(dateStr.endsWith('Z') || dateStr.includes('+') ? dateStr : dateStr + 'Z');
  
  const yyyy = date.getFullYear();
  const mm = String(date.getMonth() + 1).padStart(2, '0');
  const dd = String(date.getDate()).padStart(2, '0');
  const hh = String(date.getHours()).padStart(2, '0');
  const min = String(date.getMinutes()).padStart(2, '0');
  const ss = String(date.getSeconds()).padStart(2, '0');
  
  return `${yyyy}-${mm}-${dd} ${hh}:${min}:${ss}`;
};

onMounted(() => {
  fetchPosts();
  fetchUsers();
});
</script>

<style scoped>
.posts-manage {
  padding: 1rem 0;
}

.manage-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.manage-controls {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
  gap: 1rem;
}

.search-box {
  flex: 1;
}

.filter-group {
  display: flex;
  gap: 0.5rem;
}

.filter-select {
  padding: 0.4rem 0.8rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  background: white;
  font-size: 0.9rem;
  font-family: inherit; /* 确保字体继承，避免不同浏览器默认字体导致字号视觉差异 */
  color: #2c3e50;
  outline: none;
  height: 38px;
  box-sizing: border-box;
  cursor: pointer;
  text-overflow: ellipsis;
  white-space: nowrap;
  overflow: hidden;
}

.author-select {
  max-width: 160px; /* 限制作者筛选框的最大宽度 */
}

.filter-select:focus {
  border-color: #42b983;
}

.sortable-header {
  cursor: pointer;
  user-select: none;
}

.sortable-header:hover {
  background: #f0f0f0 !important;
}

.sort-icon {
  font-size: 0.8rem;
  margin-left: 0.3rem;
  color: #42b983;
}

.search-input {
  margin: 0;
  padding: 0.4rem 0.8rem;
  font-size: 0.9rem;
  height: 38px;
  box-sizing: border-box;
}

.batch-actions {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  background: #f8f9fa;
  padding: 0 1rem;
  border-radius: 4px;
  border: 1px solid #eee;
  height: 38px;
  box-sizing: border-box;
}

.posts-table-wrapper {
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
  overflow: hidden;  position: relative;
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
  color: #7f8c8d;}

.posts-table {
  width: 100%;
  border-collapse: collapse;
}

.posts-table th, .posts-table td {
  padding: 1rem;
  text-align: left;
  border-bottom: 1px solid #eee;
}

.posts-table tr.selected {
  background-color: #f0fff4;
}

.checkbox-cell {
  width: 40px;
  text-align: center !important;
}

/* Custom Checkbox Style */
.custom-checkbox {
  display: inline-block;
  position: relative;
  padding-left: 25px;
  cursor: pointer;
  font-size: 22px;
  user-select: none;
}

.custom-checkbox input {
  position: absolute;
  opacity: 0;
  cursor: pointer;
  height: 0;
  width: 0;
}

.checkmark {
  position: absolute;
  top: -10px;
  left: 0;
  height: 20px;
  width: 20px;
  background-color: #eee;
  border-radius: 4px;
  transition: all 0.2s;
}

.custom-checkbox:hover input ~ .checkmark {
  background-color: #ccc;
}

.custom-checkbox input:checked ~ .checkmark {
  background-color: #42b983;
}

.checkmark:after {
  content: "";
  position: absolute;
  display: none;
}

.custom-checkbox input:checked ~ .checkmark:after {
  display: block;
}

.custom-checkbox .checkmark:after {
  left: 7px;
  top: 3px;
  width: 5px;
  height: 10px;
  border: solid white;
  border-width: 0 2px 2px 0;
  transform: rotate(45deg);
}

.posts-table th {
  background: #f8f9fa;
  font-weight: 600;
}

.status-badge {
  padding: 0.2rem 0.5rem;
  border-radius: 4px;
  font-size: 0.85rem;
}

.status-badge.published {
  background: #e6f4ea;
  color: #1e7e34;
}

.status-badge.draft {
  background: #fff3cd;
  color: #856404;
}

.actions-cell {
  display: flex;
  gap: 1rem;
}

.edit-btn {
  color: #42b983;
  text-decoration: none;
}

.text-danger {
  color: #e74c3c;
  background: none;
  border: none;
  padding: 0;
  font: inherit;
  cursor: pointer;
}

.text-danger:hover {
  text-decoration: underline;
}

.no-data {
  text-align: center;
  color: #999;
  padding: 3rem !important;
}

.button {
  display: inline-block;
  background: #42b983;
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 4px;
  text-decoration: none;
}
</style>
