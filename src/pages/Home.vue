<template>
  <section>
    <MetaTags :title="$t('home.title')" :description="$t('home.subtitle')" keywords="Melchior JORDA, Junior AI Engineer, LLM, Python, École 42, Málaga" url="/" />

    <header class="text-center py-8 sm:py-10 md:py-12 bg-accent-100 dark:bg-slate-800 rounded-lg p-4 sm:p-6 transition-colors duration-300">
      <h1 class="text-3xl sm:text-4xl lg:text-5xl font-bold text-primary dark:text-accent-50">{{ $t('header.job_title') }}</h1>
      <p class="mt-4 max-w-2xl mx-auto text-base sm:text-xl text-slate-600 dark:text-accent-200">{{ $t('home.pitch') }}</p>
      <p class="mt-3 text-sm font-medium text-orange-600 dark:text-orange-400">{{ $t('home.place') }}</p>

      <div class="mt-6 flex flex-col sm:flex-row justify-center gap-3 sm:gap-4 px-4">
        <router-link to="/resume" class="px-6 py-3 rounded-lg bg-orange-500 dark:bg-orange-400 text-white dark:text-primary hover:bg-orange-600 dark:hover:bg-orange-500 transition-colors duration-300 font-medium focus:outline-none focus:ring-2 focus:ring-orange-500">
          {{ $t('home.see_cv') }}
        </router-link>
        <router-link to="/contact" class="px-6 py-3 rounded-lg border-2 border-orange-500 dark:border-orange-400 text-orange-500 dark:text-orange-300 hover:bg-orange-50 dark:hover:bg-slate-700 transition-colors duration-300 font-medium focus:outline-none focus:ring-2 focus:ring-orange-500">
          {{ $t('home.contact_me') }}
        </router-link>
      </div>

      <div class="flex justify-center mt-6"><NasaBadge variant="sm" /></div>
    </header>

    <section class="mt-8 sm:mt-10">
      <h2 class="text-xl sm:text-2xl md:text-3xl font-semibold text-primary dark:text-accent-50">{{ $t('projects.featured') }}</h2>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 sm:gap-6 mt-5">
        <ProjectCard v-for="project in featuredProjects" :key="project.id" :project="project" />
      </div>
    </section>

    <section class="mt-8 sm:mt-10">
      <h2 class="text-xl sm:text-2xl md:text-3xl font-semibold text-primary dark:text-accent-50 mb-5">{{ $t('home.skills') }}</h2>
      <SkillLevels />
    </section>
  </section>
</template>

<script>
import projects from '@/data/projects.json'
import MetaTags from '@/components/MetaTags.vue'
import NasaBadge from '@/components/NasaBadge.vue'
import ProjectCard from '@/components/ProjectCard.vue'
import SkillLevels from '@/components/SkillLevels.vue'

export default {
  name: 'Home',
  components: { MetaTags, NasaBadge, ProjectCard, SkillLevels },
  computed: {
    featuredProjects() {
      return ['sentinel', 'hallmark', 'nexus'].map(id => projects.find(p => p.id === id))
    }
  }
}
</script>
