<template>
  <section>
    <MetaTags :title="$t('projects.title')" :description="$t('projects.description')" keywords="Melchior JORDA, Projects, AI, LLM, École 42" url="/projects" />

    <h1 class="page-title">{{ $t('projects.title') }}</h1>
    <p class="text-sm sm:text-base text-muted mt-2 sm:mt-3">{{ $t('projects.description') }}</p>

    <ProjectFilter :model-value="activeTab" @tab-change="activeTab = $event" />

    <div v-if="activeTab === '42'" class="sheet mt-8 mr-3 max-w-3xl">
      <h2 class="text-lg font-bold text-ink">{{ $t('fortyTwo.schoolTitle') }}</h2>
      <p class="mt-2 text-muted">{{ $t('fortyTwo.schoolExplanation') }}</p>
    </div>

    <div class="mt-6 border-t-2 border-ink">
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
    return { activeTab: this.$route.query.tab === '42' ? '42' : 'ai' }
  },
  computed: {
    visibleProjects() {
      return projects.filter(p => p.category === this.activeTab)
    }
  }
}
</script>
