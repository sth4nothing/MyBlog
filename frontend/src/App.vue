<template>
  <div class="app-wrapper">
    <nav class="navbar">
      <div class="nav-content">
        <router-link to="/" class="logo">{{ settingsStore.siteSettings.title }}</router-link>
        <div class="nav-links">
          <router-link to="/">{{ $t('nav.home') }}</router-link>
          <template v-if="authStore.isAuthenticated">
            <router-link to="/posts">{{ $t('nav.posts') }}</router-link>
            <router-link v-if="authStore.isAdmin" to="/users">{{ $t('nav.users') }}</router-link>
            <router-link v-if="authStore.isAdmin" to="/settings">{{ $t('nav.settings') }}</router-link>
            <router-link to="/profile">{{ $t('nav.profile') }}</router-link>
            <a @click="handleLogout" class="logout-btn">{{ $t('nav.logout') }} ({{ authStore.user?.username }})</a>
          </template>
          <router-link v-else to="/login">{{ $t('nav.login') }}</router-link>
          
          <!-- Custom Language Switcher -->
          <div class="lang-switcher" @click.stop="toggleLangMenu">
            <span class="lang-icon">🌐</span>
            <span class="current-lang">{{ currentLangLabel }}</span>
            <span class="dropdown-arrow" :class="{ open: isLangMenuOpen }">▾</span>
            
            <transition name="fade">
              <div v-if="isLangMenuOpen" class="lang-dropdown">
                <div 
                  v-for="(label, code) in languages" 
                  :key="code"
                  class="lang-option"
                  :class="{ active: $i18n.locale === code }"
                  @click.stop="changeLocale(code)"
                >
                  {{ label }}
                </div>
              </div>
            </transition>
          </div>
        </div>
      </div>
    </nav>
    <main class="container">
      <router-view></router-view>
    </main>
    <footer class="footer">
      <p>{{ settingsStore.siteSettings.footer_text }}</p>
    </footer>
    <Toast />
    <ConfirmDialog />
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, ref, computed } from 'vue';
import { useRouter } from 'vue-router';
import { useI18n } from 'vue-i18n';
import { useAuthStore } from './store/auth';
import { useSettingsStore } from './store/settings';
import { useToastStore } from './store/toast';
import Toast from './components/Toast.vue';
import ConfirmDialog from './components/ConfirmDialog.vue';

const authStore = useAuthStore();
const settingsStore = useSettingsStore();
const toast = useToastStore();
const router = useRouter();
const { locale, t } = useI18n();

const isLangMenuOpen = ref(false);
const languages = {
  en: 'English',
  zh: '简体中文',
  ja: '日本語',
  fr: 'Français'
};

const currentLangLabel = computed(() => languages[locale.value]);

const toggleLangMenu = () => {
  isLangMenuOpen.value = !isLangMenuOpen.value;
};

const closeLangMenu = () => {
  isLangMenuOpen.value = false;
};

const changeLocale = (code) => {
  locale.value = code;
  localStorage.setItem('locale', code);
  isLangMenuOpen.value = false;
};

const handleLogout = () => {
  authStore.logout();
  toast.show(t('nav.logoutSuccess'), 'info');
  router.push('/');
};

onMounted(() => {
  settingsStore.fetchSettings();
  if (authStore.token && !authStore.user) {
    authStore.fetchUser();
  }
  window.addEventListener('click', closeLangMenu);
});

onUnmounted(() => {
  window.removeEventListener('click', closeLangMenu);
});
</script>

<style>
.app-wrapper {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

.navbar {
  background: #2c3e50;
  color: white;
  padding: 1rem 0;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.nav-content {
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 2rem;
}

.logo {
  font-size: 1.5rem;
  font-weight: bold;
  color: white !important;
  text-decoration: none;
}

.nav-links a {
  color: #ecf0f1;
  margin-left: 1.5rem;
  cursor: pointer;
  text-decoration: none;
}

.nav-links a:hover {
  color: #42b983;
}

.logout-btn {
  color: #e74c3c !important;
}

.lang-switcher {
  display: inline-flex;
  align-items: center;
  justify-content: space-between;
  margin-left: 1.5rem;
  background: rgba(255, 255, 255, 0.15);
  padding: 6px 14px;
  border-radius: 18px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  cursor: pointer;
  user-select: none;
  min-width: 120px; /* 设置最小宽度，确保切换语言时宽度抖动较小 */
}

.lang-switcher:hover {
  background: rgba(255, 255, 255, 0.25);
  border-color: #42b983;
}

.lang-icon {
  font-size: 0.9rem;
  margin-right: 8px;
  display: flex;
  align-items: center;
}

.current-lang {
  font-size: 0.85rem;
  font-weight: 500;
  color: white;
  margin-right: 4px;
  flex: 1;
  text-align: center;
}

.dropdown-arrow {
  font-size: 0.7rem;
  opacity: 0.7;
  transition: transform 0.3s ease;
}

.dropdown-arrow.open {
  transform: rotate(180deg);
}

.lang-dropdown {
  position: absolute;
  top: calc(100% + 8px);
  right: 0;
  left: 0; /* 左右对齐，使下拉列表宽度与切换框一致 */
  background: #2c3e50;
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 8px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.3);
  z-index: 1000;
  overflow: hidden;
  padding: 4px 0;
}

.lang-option {
  padding: 10px 16px;
  font-size: 0.9rem;
  color: #ecf0f1;
  transition: all 0.2s;
  text-align: center; /* 文字居中对齐 */
}

.lang-option:hover {
  background: #34495e;
  color: #42b983;
}

.lang-option.active {
  color: #42b983;
  font-weight: 600;
  background: rgba(66, 185, 131, 0.1);
}

/* Fade transition */
.fade-enter-active, .fade-leave-active {
  transition: opacity 0.2s, transform 0.2s;
}
.fade-enter-from, .fade-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

.footer {
  text-align: center;
  padding: 0.5rem;
  color: #7f8c8d;
  background: #f1f3f5;
  border-top: 1px solid #eee;
  user-select: none; /* 避免双击选中文字触发插件菜单导致抖动 */
}

.footer p {
  margin: 0;
  font-size: 0.9rem;
  line-height: 1.2;
}
</style>
