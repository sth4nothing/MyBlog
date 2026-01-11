<template>
  <Transition name="toast">
    <div v-if="toastStore.visible" :class="['toast', toastStore.type]" @click="toastStore.hide">
      <div class="toast-content">
        <span class="icon">{{ icons[toastStore.type] }}</span>
        <span class="message">{{ toastStore.message }}</span>
      </div>
    </div>
  </Transition>
</template>

<script setup>
import { useToastStore } from '../store/toast';

const toastStore = useToastStore();

const icons = {
  success: '✅',
  error: '❌',
  info: 'ℹ️',
  warning: '⚠️'
};
</script>

<style scoped>
.toast {
  position: fixed;
  top: 20px;
  right: 20px;
  padding: 12px 24px;
  border-radius: 8px;
  color: white;
  font-weight: 500;
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  z-index: 9999;
  cursor: pointer;
  min-width: 200px;
  max-width: 400px;
  display: flex;
  align-items: center;
}

.toast-content {
  display: flex;
  align-items: center;
  gap: 12px;
}

.success { background-color: #42b983; }
.error { background-color: #e74c3c; }
.info { background-color: #3498db; }
.warning { background-color: #f39c12; }

.toast-enter-active,
.toast-leave-active {
  transition: all 0.3s ease;
}

.toast-enter-from {
  transform: translateX(100%);
  opacity: 0;
}

.toast-leave-to {
  transform: translateX(100%);
  opacity: 0;
}
</style>
