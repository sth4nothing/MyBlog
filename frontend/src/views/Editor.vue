<template>
  <div class="editor-container">
    <header class="editor-header">
      <h1>{{ props.id ? $t('editor.editTitle') : $t('editor.createTitle') }}</h1>
      <div class="editor-actions">
        <button @click="savePost(false)" class="secondary">{{ $t('editor.saveDraft') }}</button>
        <button @click="savePost(true)">{{ $t('editor.publish') }}</button>
      </div>
    </header>

    <div class="editor-fields">
      <input v-model="title" :placeholder="$t('editor.titlePlaceholder')" class="title-input" />
      <input v-model="summary" :placeholder="$t('editor.summaryPlaceholder')" class="summary-input" />
    </div>

    <div id="vditor" class="vditor-wrapper"></div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch, onBeforeUnmount } from 'vue';
import Vditor from 'vditor';
import 'vditor/dist/index.css';
import api from '../api';
import { useRouter, onBeforeRouteLeave } from 'vue-router';
import { useToastStore } from '../store/toast';
import { useAuthStore } from '../store/auth';
import { useI18n } from 'vue-i18n';
import { useConfirmStore } from '../store/confirm';

const { t } = useI18n();
const props = defineProps(['id']);
const title = ref('');
const summary = ref('');
const vditor = ref(null);
const router = useRouter();
const toast = useToastStore();
const authStore = useAuthStore();
const confirm = useConfirmStore();

const isDirty = ref(false);
const isSaving = ref(false);

// Watch for changes to mark as dirty
watch([title, summary], () => {
  if (!isSaving.value) isDirty.value = true;
});

const initVditor = () => {
  vditor.value = new Vditor('vditor', {
    height: 600,
    placeholder: t('editor.contentPlaceholder'),
    cache: {
      enable: false,
    },
    upload: {
      url: 'http://localhost:8000/uploads/image',
      headers: {
        Authorization: `Bearer ${localStorage.getItem('token')}`
      },
      linkToImgUrl: true,
      filename: (name) => name.replace(/[^(a-zA-Z0-9\.)]/g, '_'),
    },
    input: () => {
      if (!isSaving.value) isDirty.value = true;
    },
    after: () => {
      loadPostData();
    },
  });
};

const loadPostData = async () => {
  if (props.id) {
    try {
      const response = await api.get(`/posts/${props.id}`);
      title.value = response.data.title;
      summary.value = response.data.summary || '';
      vditor.value.setValue(response.data.content);
      // Reset dirty flag after loading
      setTimeout(() => {
        isDirty.value = false;
      }, 100);
    } catch (error) {
      console.error('Failed to load post for editing:', error);
    }
  } else {
    title.value = '';
    summary.value = '';
    if (vditor.value) {
      vditor.value.setValue('');
    }
    isDirty.value = false;
  }
};

onMounted(() => {
  initVditor();
  window.addEventListener('beforeunload', handleBeforeUnload);
});

onBeforeUnmount(() => {
  window.removeEventListener('beforeunload', handleBeforeUnload);
});

const handleBeforeUnload = (e) => {
  if (isDirty.value) {
    e.preventDefault();
    e.returnValue = '';
  }
};

onBeforeRouteLeave(async (to, from) => {
  if (isDirty.value && !isSaving.value) {
    const confirmed = await confirm.ask(
      t('common.confirmation'),
      t('editor.unsavedChanges')
    );
    return confirmed;
  }
});

// Watch for ID changes to handle switching between "Edit" and "New Post"
watch(() => props.id, () => {
  loadPostData();
});

watch(() => authStore.isAuthenticated, (newVal) => {
  if (!newVal) {
    router.push('/login');
  }
});

const savePost = async (publish) => {
  if (!title.value.trim()) {
    toast.show(t('editor.titleRequired'), 'warning');
    return;
  }

  isSaving.value = true;
  const content = vditor.value.getValue();
  const data = {
    title: title.value,
    summary: summary.value,
    content: content,
    is_published: publish,
  };

  try {
    if (props.id) {
      await api.patch(`/posts/${props.id}`, data);
      toast.show(publish ? t('editor.publishSuccess') : t('editor.draftSuccess'), 'success');
    } else {
      await api.post('/posts/', data);
      toast.show(publish ? t('editor.publishSuccess') : t('editor.draftSuccess'), 'success');
    }
    isDirty.value = false;
    router.push('/');
  } catch (error) {
    toast.show(t('editor.saveFailed'), 'error');
  } finally {
    isSaving.value = false;
  }
};
</script>

<style scoped>
.editor-container {
  padding: 1rem 0;
}

.editor-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.editor-actions {
  display: flex;
  gap: 1rem;
}

.editor-fields {
  margin-bottom: 1.5rem;
}

.title-input {
  font-size: 2.5rem;
  font-weight: bold;
  border: none;
  border-bottom: 2px solid #eee;
  border-radius: 0;
  padding: 0.5rem 0;
  margin-bottom: 1rem;
  outline: none;
}

.title-input:focus {
  border-bottom-color: #42b983;
}

.summary-input {
  font-size: 1.1rem;
  color: #7f8c8d;
  border: none;
  border-bottom: 1px solid #eee;
  border-radius: 0;
  padding: 0.5rem 0;
  outline: none;
}

.summary-input:focus {
  border-bottom-color: #42b983;
}

.vditor-wrapper {
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 10px rgba(0,0,0,0.05);
}
</style>
