import { createRouter, createWebHistory } from 'vue-router';
import Home from '../views/Home.vue';
import Login from '../views/Login.vue';
import Register from '../views/Register.vue';
import PostDetail from '../views/PostDetail.vue';
import Editor from '../views/Editor.vue';
import Posts from '../views/Posts.vue';
import Users from '../views/Users.vue';
import NotFound from '../views/NotFound.vue';
import { useAuthStore } from '../store/auth';

const routes = [
  { path: '/', component: Home },
  { path: '/login', component: Login },
  { path: '/register', component: Register },
  { path: '/post/:id', component: PostDetail, props: true },
  { 
    path: '/posts', 
    component: Posts, 
    meta: { requiresAuth: true }
  },
  { 
    path: '/edit/:id?', 
    component: Editor, 
    props: true,
    meta: { requiresAuth: true }
  },
  { 
    path: '/users', 
    component: Users, 
    meta: { requiresAuth: true, adminOnly: true }
  },
  { 
    path: '/settings', 
    component: () => import('../views/Settings.vue'), 
    meta: { requiresAuth: true, adminOnly: true }
  },
  { 
    path: '/profile', 
    component: () => import('../views/Profile.vue'), 
    meta: { requiresAuth: true }
  },
  { path: '/:pathMatch(.*)*', component: NotFound },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach((to, from, next) => {
  const authStore = useAuthStore();
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/login');
  } else if (to.meta.adminOnly && !authStore.isAdmin) {
    next('/');
  } else {
    next();
  }
});

export default router;
