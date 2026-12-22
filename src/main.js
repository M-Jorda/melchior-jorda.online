import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import Home from './pages/Home.vue'
import '@fontsource-variable/schibsted-grotesk'
import './styles/tailwind.css'
import reveal from './directives/reveal'
import i18n from './i18n'

const routes = [
  { path: '/', component: Home, meta: { titleKey: 'home.title' } },
  { path: '/projects', component: () => import('./pages/Projects.vue'), meta: { titleKey: 'projects.title' } },
  { path: '/projects/:id(sentinel|hallmark|nexus)', component: () => import('./pages/ProjectDetail.vue'), meta: { titleKey: 'projects.title' } },
  { path: '/about', component: () => import('./pages/About.vue'), meta: { titleKey: 'about.title' } },
  { path: '/resume', component: () => import('./pages/Resume.vue'), meta: { titleKey: 'resume.title' } },
  { path: '/contact', component: () => import('./pages/Contact.vue'), meta: { titleKey: 'contact.title' } },
  { path: '/services', component: () => import('./pages/Services.vue'), meta: { titleKey: 'services.title' } },
  { path: '/42', redirect: { path: '/projects', query: { tab: '42' } } },
  { path: '/:pathMatch(.*)*', component: () => import('./pages/NotFound.vue'), meta: { titleKey: 'notfound.title' } }
]

const router = createRouter({ history: createWebHistory(), routes })

router.afterEach((to) => {
  // La page défile dans #app, pas dans window
  document.getElementById('app')?.scrollTo({ top: 0, behavior: 'instant' })
  const key = to.meta && to.meta.titleKey ? to.meta.titleKey : null
  const title = key && i18n && i18n.global && i18n.global.t
    ? i18n.global.t(key)
    : (to.meta && to.meta.title) || ''
  document.title = `${title} · Melchior JORDA`
})

createApp(App).use(router).use(i18n).directive('reveal', reveal).mount('#app')
