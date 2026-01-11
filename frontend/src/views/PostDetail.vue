<template>
  <div v-if="loading" class="loading-container">
    <div class="spinner"></div>
    <p>{{ $t('common.loading') }}</p>
  </div>
  <div class="post-detail" v-else-if="post">
    <header class="post-header">
      <h1 class="post-title">{{ post.title }}</h1>
      <div class="post-meta">
        <span class="date">{{ $t('postDetail.publishedOn') }} {{ formatDate(post.created_at) }}</span>
        <div v-if="isAuthor" class="author-actions">
          <router-link :to="'/edit/' + post.id" class="edit-link">{{ $t('postDetail.editPost') }}</router-link>
          <button @click="togglePublish" class="secondary small">
            {{ post.is_published ? $t('postDetail.unpublish') : $t('postDetail.publish') }}
          </button>
          <button @click="deletePost" class="danger small">
            {{ $t('postDetail.delete') }}
          </button>
        </div>
      </div>
    </header>
    
    <div class="post-container" :class="{ 'has-toc': hasTOC }">
      <div id="preview" class="post-body"></div>
      <transition name="slide-fade">
        <aside v-if="hasTOC" class="post-toc">
          <div class="toc-title">{{ $t('postDetail.toc') }}</div>
          <div id="outline"></div>
        </aside>
      </transition>
    </div>
    
    <section class="comments-section">
      <hr />
      <h2>{{ $t('postDetail.comments') }} ({{ totalComments }})</h2>
      
      <div class="comment-list">
        <div v-for="comment in comments" :key="comment.id" class="comment-item">
          <div class="comment-header">
            <div class="comment-content">{{ comment.content }}</div>
            <button 
              v-if="canDeleteComment(comment)" 
              @click="deleteComment(comment.id)" 
              class="text-danger"
            >
              &times;
            </button>
          </div>
          <div class="comment-meta">
            <small>{{ comment.author?.username || $t('common.unknown') }} • {{ formatDateTime(comment.created_at) }}</small>
          </div>
        </div>
        <p v-if="comments.length === 0" class="no-comments">{{ $t('postDetail.noComments') }}</p>
      </div>

      <div v-if="hasMoreComments" class="load-more-comments">
        <button @click="loadMoreComments" :disabled="loadingComments" class="secondary">
          {{ loadingComments ? $t('common.loading') : $t('postDetail.loadMore') }}
        </button>
      </div>
      
      <div v-if="authStore.isAuthenticated" class="comment-form">
        <h3>{{ $t('postDetail.leaveComment') }}</h3>
        <textarea v-model="newComment" :placeholder="$t('postDetail.commentPlaceholder')" rows="4"></textarea>
        <button @click="submitComment" :disabled="!newComment.trim()">{{ $t('postDetail.postComment') }}</button>
      </div>
      <div v-else class="login-prompt">
        <p><router-link to="/login">{{ $t('login.signIn') }}</router-link> {{ $t('postDetail.loginToComment') }}</p>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, nextTick, watch } from 'vue';
import { useRouter } from 'vue-router';
import { useI18n } from 'vue-i18n';
import Vditor from 'vditor';
import 'vditor/dist/index.css';
import api from '../api';
import { useAuthStore } from '../store/auth';
import { useToastStore } from '../store/toast';
import { useConfirmStore } from '../store/confirm';

const props = defineProps(['id']);
const post = ref(null);
const comments = ref([]);
const totalComments = ref(0);
const commentPage = ref(1);
const commentPageSize = ref(10);
const hasMoreComments = computed(() => comments.value.length < totalComments.value);
const newComment = ref('');
const hasTOC = ref(false);
const loading = ref(true);
const loadingComments = ref(false);
const authStore = useAuthStore();
const toast = useToastStore();
const confirm = useConfirmStore();
const router = useRouter();
const { t } = useI18n();

const isAuthor = computed(() => {
  if (!authStore.isAuthenticated || !post.value) return false;
  return authStore.user?.id === post.value.author_id || authStore.isAdmin;
});

const canDeleteComment = (comment) => {
  if (!authStore.isAuthenticated) return false;
  return authStore.user?.id === comment.author_id || authStore.isAdmin;
};

const formatDate = (dateStr) => {
  if (!dateStr) return '';
  const date = new Date(dateStr.endsWith('Z') || dateStr.includes('+') ? dateStr : dateStr + 'Z');
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const day = String(date.getDate()).padStart(2, '0');
  return `${year}-${month}-${day}`;
};

const formatDateTime = (dateStr) => {
  if (!dateStr) return '';
  const date = new Date(dateStr.endsWith('Z') || dateStr.includes('+') ? dateStr : dateStr + 'Z');
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const day = String(date.getDate()).padStart(2, '0');
  const hours = String(date.getHours()).padStart(2, '0');
  const minutes = String(date.getMinutes()).padStart(2, '0');
  const seconds = String(date.getSeconds()).padStart(2, '0');
  return `${year}-${month}-${day} ${hours}:${minutes}:${seconds}`;
};

onMounted(async () => {
  loading.value = true;
  try {
    const postRes = await api.get(`/posts/${props.id}`);
    post.value = postRes.data;
    
    await nextTick();
    const previewElement = document.getElementById('preview');
    const outlineElement = document.getElementById('outline');
    if (previewElement) {
      Vditor.preview(previewElement, post.value.content, {
        anchor: 1,
        speech: {
          enable: true,
        },
        lazyLoadImage: 'https://unpkg.com/vditor/dist/images/img-loading.svg',
        renderers: {
          renderOutline: (outline) => {
            if (outlineElement) {
              outlineElement.innerHTML = outline;
              hasTOC.value = outline.length > 0;
            }
          },
        },
      });
    }
    
    const commentRes = await api.get(`/comments/post/${props.id}`, {
      params: {
        skip: 0,
        limit: commentPageSize.value
      }
    });
    comments.value = commentRes.data.items;
    totalComments.value = commentRes.data.total;
  } catch (error) {
    console.error('Failed to load post:', error);
    if (error.response && error.response.status === 404) {
      router.push('/404');
    } else {
      toast.show('Failed to load post', 'error');
    }
  } finally {
    loading.value = false;
  }
});

const loadMoreComments = async () => {
  if (loadingComments.value) return;
  loadingComments.value = true;
  try {
    const response = await api.get(`/comments/post/${props.id}`, {
      params: {
        skip: comments.value.length,
        limit: commentPageSize.value
      }
    });
    comments.value = [...comments.value, ...response.data.items];
    totalComments.value = response.data.total;
  } catch (error) {
    toast.show('Failed to load more comments', 'error');
  } finally {
    loadingComments.value = false;
  }
};

watch(() => authStore.isAuthenticated, (newVal) => {
  if (!newVal && post.value && !post.value.is_published) {
    router.push('/');
  }
});

const submitComment = async () => {
  try {
    const response = await api.post('/comments/', {
      content: newComment.value,
      post_id: parseInt(props.id),
    });
    // The response now includes the author
    comments.value.push(response.data);
    newComment.value = '';
    toast.show('Comment posted!', 'success');
  } catch (error) {
    toast.show('Failed to submit comment', 'error');
  }
};

const deleteComment = async (commentId) => {
  const confirmed = await confirm.ask(
    t('common.confirmation'),
    t('postDetail.confirmDeleteComment')
  );
  if (!confirmed) return;

  try {
    await api.delete(`/comments/${commentId}`);
    comments.value = comments.value.filter(c => c.id !== commentId);
    toast.show(t('postDetail.commentDeleted'), 'success');
  } catch (error) {
    toast.show(t('postDetail.deleteCommentFailed'), 'error');
  }
};

const togglePublish = async () => {
  try {
    const response = await api.patch(`/posts/${props.id}`, {
      is_published: !post.value.is_published
    });
    post.value.is_published = response.data.is_published;
    toast.show(
      post.value.is_published ? 'Post published!' : 'Post unpublished (moved to drafts).',
      'success'
    );
  } catch (error) {
    toast.show('Failed to update post status', 'error');
  }
};

const deletePost = async () => {
  const confirmed = await confirm.ask(
    'Delete Post',
    'Are you sure you want to delete this post? This action cannot be undone.'
  );
  if (!confirmed) return;

  try {
    await api.delete(`/posts/${props.id}`);
    toast.show('Post deleted successfully', 'success');
    router.push('/');
  } catch (error) {
    toast.show('Failed to delete post', 'error');
  }
};
</script>

<style scoped>
.post-header {
  margin-bottom: 2rem;
  border-bottom: 1px solid #eee;
  padding-bottom: 1rem;
}

.post-title {
  font-size: 2.5rem;
  margin-bottom: 0.5rem;
}

.post-meta {
  color: #7f8c8d;
  display: flex;
  gap: 1rem;
  align-items: center;
}

.edit-link {
  background: #f39c12;
  color: white !important;
  padding: 2px 10px;
  border-radius: 4px;
  font-size: 0.8rem;
}

.post-container {
  display: flex;
  gap: 2rem;
  align-items: flex-start;
  position: relative;
}

.post-body {
  line-height: 1.8;
  font-size: 1.1rem;
  color: #2c3e50;
  margin-bottom: 4rem;
  flex: 1;
  min-width: 0; /* Prevent flex item from overflowing */
  max-width: 850px; /* 限制正文最大宽度，提高阅读体验并为目录留出空间 */
  transition: all 0.3s ease;
}

.post-toc {
  width: 250px;
  position: sticky;
  top: 2rem;
  background: #f8f9fa;
  padding: 1.5rem;
  border-radius: 8px;
  max-height: calc(100vh - 4rem);
  overflow-y: auto;
  flex-shrink: 0;
}

/* Slide-fade transition for TOC */
.slide-fade-enter-active {
  transition: all 0.3s ease-out;
}

.slide-fade-leave-active {
  transition: all 0.3s cubic-bezier(1, 0.5, 0.8, 1);
}

.slide-fade-enter-from,
.slide-fade-leave-to {
  transform: translateX(20px);
  opacity: 0;
}

.toc-title {
  font-weight: bold;
  margin-bottom: 1rem;
  color: #2c3e50;
  border-bottom: 1px solid #eee;
  padding-bottom: 0.5rem;
}

:deep(.vditor-outline) {
  font-size: 0.9rem;
}

:deep(.vditor-outline ul) {
  list-style: none;
  padding-left: 1rem;
  margin: 0;
}

:deep(.vditor-outline li) {
  margin-bottom: 0.5rem;
}

:deep(.vditor-outline a) {
  color: #7f8c8d;
  text-decoration: none;
  transition: color 0.2s;
}

:deep(.vditor-outline a:hover) {
  color: #42b983;
}

@media (max-width: 1024px) {
  .post-toc {
    display: none;
  }
}

.comments-section {
  margin-top: 4rem;
}

.comment-list {
  margin: 2rem 0;
}

.comment-item {
  background: #f9f9f9;
  padding: 1.5rem;
  border-radius: 8px;
  margin-bottom: 1rem;
}

.comment-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 1rem;
}

.comment-content {
  margin-bottom: 0.5rem;
  flex: 1;
}

.comment-meta {
  color: #95a5a6;
}

.comment-form {
  margin-top: 2rem;
}

.no-comments {
  color: #95a5a6;
  font-style: italic;
}

.load-more-comments {
  display: flex;
  justify-content: center;
  margin: 2rem 0;
}

.login-prompt {
  background: #f0f2f5;
  padding: 1rem;
  border-radius: 4px;
  text-align: center;
}

.author-actions {
  display: flex;
  align-items: center;
  gap: 1rem;
}

button.small {
  padding: 4px 12px;
  font-size: 0.85rem;
}

.text-danger {
  color: #e74c3c;
  background: rgba(231, 76, 60, 0.1);
  border: none;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 1.1rem;
  line-height: 1;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  justify-content: center;
}

.text-danger:hover {
  background: #e74c3c;
  color: white;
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
</style>
