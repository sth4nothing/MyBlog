import { defineStore } from 'pinia';

export const useConfirmStore = defineStore('confirm', {
  state: () => ({
    visible: false,
    title: '',
    message: '',
    resolve: null,
    reject: null
  }),
  actions: {
    ask(title, message) {
      this.title = title;
      this.message = message;
      this.visible = true;
      return new Promise((resolve, reject) => {
        this.resolve = resolve;
        this.reject = reject;
      });
    },
    confirm() {
      this.visible = false;
      if (this.resolve) this.resolve(true);
    },
    cancel() {
      this.visible = false;
      if (this.resolve) this.resolve(false);
    }
  }
});
