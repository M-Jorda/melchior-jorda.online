<template>
  <section>
    <MetaTags :title="$t('projects.title')" :description="$t('projects.description')" keywords="Melchior JORDA, Projects, AI, LLM, École 42" url="/projects" />

    <h1 class="text-xl sm:text-2xl md:text-3xl font-bold text-primary dark:text-accent-50">{{ $t('projects.title') }}</h1>
    <p class="text-sm sm:text-base text-slate-600 dark:text-accent-200 mt-2 sm:mt-3">{{ $t('projects.description') }}</p>

    <ProjectFilter @tab-change="activeTab = $event" />

    <div class="mt-8 grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-4 sm:gap-6">
      <ProjectCard v-for="project in visibleProjects" :key="project.id" :project="project" />
    </div>
  </section>
</template>

<script>
import projects from '@/data/projects.json'
import MetaTags from '@/components/MetaTags.vue'
import ProjectCard from '@/components/ProjectCard.vue'
import ProjectFilter from '@/components/ProjectFilter.vue'

export default {
  name: 'Projects',
  components: { MetaTags, ProjectCard, ProjectFilter },
  data() {
    return { activeTab: 'ai' }
  },
  computed: {
    visibleProjects() {
      return projects.filter(p => p.category === this.activeTab)
    }
  }
}
</script>
