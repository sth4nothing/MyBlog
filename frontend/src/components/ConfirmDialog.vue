<template>
  <Transition name="modal">
    <div v-if="confirmStore.visible" class="modal-overlay" @click.self="confirmStore.cancel">
      <div class="modal-content confirm-dialog">
        <h3>{{ confirmStore.title || $t('common.confirmation') }}</h3>
        <p>{{ confirmStore.message }}</p>
        <div class="modal-actions">
          <button class="secondary" @click="confirmStore.cancel">{{ $t('common.cancel') }}</button>
          <button class="danger" @click="confirmStore.confirm">{{ $t('common.confirm') }}</button>
        </div>
      </div>
    </div>
  </Transition>
</template>

<script setup>
import { useConfirmStore } from '../store/confirm';

const confirmStore = useConfirmStore();
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 10000;
}

.modal-content {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  width: 100%;
  max-width: 400px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.2);
}

.confirm-dialog h3 {
  margin-top: 0;
  color: #2c3e50;
}

.confirm-dialog p {
  color: #7f8c8d;
  margin: 1.5rem 0;
  line-height: 1.5;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
}

button.danger {
  background-color: #e74c3c;
  border-color: #e74c3c;
}

button.danger:hover {
  background-color: #c0392b;
}

.modal-enter-active,
.modal-leave-active {
  transition: opacity 0.3s ease;
}

.modal-enter-from,
.modal-leave-to {
  opacity: 0;
}

.modal-enter-active .modal-content,
.modal-leave-active .modal-content {
  transition: transform 0.3s ease;
}

.modal-enter-from .modal-content,
.modal-leave-to .modal-content {
  transform: scale(0.9);
}
</style>
