<template>
  <section>
    <MetaTags :title="$t('home.title')" :description="$t('home.subtitle')" keywords="Melchior JORDA, Junior AI Engineer, LLM, Python, École 42, Málaga" url="/" />

    <header class="grid lg:grid-cols-2 gap-10 lg:gap-14 items-center py-6 lg:py-12">
      <div>
        <h1 class="text-4xl sm:text-5xl xl:text-6xl font-black tracking-tight leading-[1.03] text-ink">{{ $t('home.headline') }}</h1>
        <p class="lead">{{ $t('header.job_title') }}. {{ $t('home.pitch') }}</p>
        <p class="mt-3 font-semibold text-link">{{ $t('home.place') }}</p>
        <div class="mt-7 flex flex-col sm:flex-row gap-3">
          <router-link to="/resume" class="action action-main">{{ $t('home.see_cv') }}</router-link>
          <router-link to="/contact" class="action">{{ $t('home.contact_me') }}</router-link>
        </div>
        <div class="mt-6"><NasaBadge variant="sm" /></div>
      </div>
      <VerifyDemo class="mr-3" />
    </header>

    <section v-reveal class="section">
      <h2 class="section-title">{{ $t('projects.featured') }}</h2>
      <ProjectCard v-for="project in featuredProjects" :key="project.id" :project="project" />
    </section>

    <section v-reveal class="section">
      <h2 class="section-title mb-5">{{ $t('home.skills') }}</h2>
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
import VerifyDemo from '@/components/VerifyDemo.vue'

export default {
  name: 'Home',
  components: { MetaTags, NasaBadge, ProjectCard, SkillLevels, VerifyDemo },
  computed: {
    featuredProjects() {
      return ['sentinel', 'hallmark', 'nexus'].map(id => projects.find(p => p.id === id))
    }
  }
}
</script>
