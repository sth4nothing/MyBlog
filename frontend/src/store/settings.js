import { defineStore } from 'pinia';
import api from '../api';

export const useSettingsStore = defineStore('settings', {
  state: () => ({
    siteSettings: {
      title: 'MyBlog',
      subtitle: 'Sharing thoughts and ideas',
      footer_text: '© 2025 MyBlog. Built with FastAPI & Vue.'
    },
    loaded: false
  }),
  actions: {
    async fetchSettings() {
      try {
        const response = await api.get('/settings/');
        this.siteSettings = response.data;
        this.loaded = true;
        document.title = this.siteSettings.title;
      } catch (error) {
        console.error('Failed to fetch settings:', error);
      }
    }
  }
});
