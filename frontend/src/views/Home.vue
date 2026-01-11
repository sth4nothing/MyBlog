<template>
  <div class="home">
    <header class="home-header">
      <h1>{{ settingsStore.siteSettings.title }}</h1>
      <p class="subtitle">{{ settingsStore.siteSettings.subtitle }}</p>
    </header>
    
    <div v-if="loading" class="loading-container">
      <div class="spinner"></div>
      <p>{{ $t('common.loading') }}</p>
    </div>
    
    <div v-else class="post-list">
      <article v-for="post in posts" :key="post.id" class="post-card">
        <div class="post-content">
          <h2 class="post-title">
            <router-link :to="'/post/' + post.id">{{ post.title }}</router-link>
            <span v-if="!post.is_published" class="draft-badge">{{ $t('posts.status.draft') }}</span>
          </h2>
          <p class="post-summary">{{ post.summary || truncate(post.content) }}</p>
          <div class="post-meta">
            <span class="date">{{ formatDate(post.created_at) }}</span>
            <router-link :to="'/post/' + post.id" class="read-more">{{ $t('home.readMore') }} &rarr;</router-link>
          </div>
        </div>
      </article>
      
      <div v-if="posts.length === 0" class="no-posts">
        <p>{{ $t('home.noPosts') }}</p>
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
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import api from '../api';
import { useAuthStore } from '../store/auth';
import { useSettingsStore } from '../store/settings';

const authStore = useAuthStore();
const settingsStore = useSettingsStore();
const posts = ref([]);
const loading = ref(true);
const currentPage = ref(1);
const totalPages = ref(1);
const pageSize = ref(5);

const truncate = (text) => {
  if (!text) return 'No content available.';
  return text.length > 150 ? text.substring(0, 150) + '...' : text;
};

const formatDate = (dateStr) => {
  if (!dateStr) return '';
  const date = new Date(dateStr.endsWith('Z') || dateStr.includes('+') ? dateStr : dateStr + 'Z');
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const day = String(date.getDate()).padStart(2, '0');
  return `${year}-${month}-${day}`;
};

const fetchPosts = async () => {
  loading.value = true;
  try {
    const response = await api.get('/posts/', {
      params: {
        skip: (currentPage.value - 1) * pageSize.value,
        limit: pageSize.value
      }
    });
    posts.value = response.data.items;
    totalPages.value = Math.ceil(response.data.total / pageSize.value);
  } catch (error) {
    console.error('Failed to fetch posts:', error);
  } finally {
    loading.value = false;
  }
};

const changePage = (page) => {
  currentPage.value = page;
  fetchPosts();
  window.scrollTo({ top: 0, behavior: 'smooth' });
};

onMounted(fetchPosts);

watch(() => authStore.isAuthenticated, (newVal) => {
  fetchPosts();
});
</script>

<style scoped>
.home-header {
  margin-bottom: 3rem;
  text-align: center;
}

.subtitle {
  color: #7f8c8d;
  font-size: 1.2rem;
}

.post-list {
  display: grid;
  gap: 2rem;
}

.post-card {
  border-bottom: 1px solid #eee;
  padding-bottom: 2rem;
  transition: transform 0.2s;
}

.post-card:last-child {
  border-bottom: none;
}

.post-title {
  margin: 0 0 0.5rem 0;
  font-size: 1.8rem;
}

.post-title a {
  color: #2c3e50;
  text-decoration: none;
}

.post-title a:hover {
  color: #42b983;
}

.draft-badge {
  font-size: 0.8rem;
  background: #eee;
  color: #666;
  padding: 2px 8px;
  border-radius: 4px;
  vertical-align: middle;
  margin-left: 1rem;
  font-weight: normal;
}

.post-summary {
  color: #555;
  line-height: 1.6;
  margin-bottom: 1rem;
}

.post-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.9rem;
  color: #95a5a6;
}

.read-more {
  font-weight: bold;
  color: #42b983;
}

.no-posts {
  text-align: center;
  padding: 3rem;
  color: #95a5a6;
}

.loading-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 4rem;
  color: #95a5a6;
}

.spinner {
  width: 40px;
  height: 40px;
  border: 4px solid #f3f3f3;
  border-top: 4px solid #42b983;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin-bottom: 1rem;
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
  margin-top: 3rem;
  padding-top: 2rem;
  border-top: 1px solid #eee;
}

.page-btn {
  background: white;
  color: #42b983;
  border: 1px solid #42b983;
  padding: 0.5rem 1rem;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  line-height: 1;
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
</style>
