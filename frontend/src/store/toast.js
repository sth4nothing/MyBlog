import { defineStore } from 'pinia';

export const useToastStore = defineStore('toast', {
  state: () => ({
    message: '',
    type: 'info', // 'info', 'success', 'error', 'warning'
    visible: false,
    timeout: null
  }),
  actions: {
    show(message, type = 'info', duration = 3000) {
      if (this.timeout) clearTimeout(this.timeout);
      
      this.message = message;
      this.type = type;
      this.visible = true;
      
      this.timeout = setTimeout(() => {
        this.visible = false;
      }, duration);
    },
    hide() {
      this.visible = false;
      if (this.timeout) clearTimeout(this.timeout);
    }
  }
});
