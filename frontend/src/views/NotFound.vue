<template>
  <div class="not-found">
    <h1>404</h1>
    <p>{{ $t('common.notFound') }}</p>
    <router-link to="/" class="button">{{ $t('nav.home') }}</router-link>
  </div>
</template>

<style scoped>
.not-found {
  text-align: center;
  padding: 5rem 2rem;
}

h1 {
  font-size: 6rem;
  margin: 0;
  color: #42b983;
}

p {
  font-size: 1.5rem;
  color: #7f8c8d;
  margin-bottom: 2rem;
}

.button {
  display: inline-block;
  background: #42b983;
  color: white;
  padding: 0.8rem 2rem;
  border-radius: 4px;
  text-decoration: none;
  font-weight: bold;
  transition: background 0.2s;
}

.button:hover {
  background: #3aa876;
}
</style>
