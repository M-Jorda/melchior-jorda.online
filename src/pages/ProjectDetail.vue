<template>
  <article v-if="project" class="pb-8">
    <MetaTags :title="title" :description="$t(`projects.items.${project.id}.description`)" :url="`/projects/${project.id}`" />

    <router-link to="/projects" class="text-sm font-semibold text-link">← {{ $t('detail.back') }}</router-link>
    <h1 class="page-title mt-4">{{ title }}</h1>
    <p class="lead">{{ $t(`projects.items.${project.id}.description`) }}</p>
    <p class="mt-3 text-sm text-muted">{{ project.technologies.join(', ') }}</p>
    <div class="mt-6 flex flex-wrap gap-3">
      <a class="action action-main" :href="project.github" target="_blank" rel="noopener noreferrer">{{ $t('detail.code') }}</a>
      <a v-if="project.live" class="action" :href="project.live" target="_blank" rel="noopener noreferrer">{{ $t('detail.live') }}</a>
    </div>

    <VerifyDemo v-if="project.id === 'sentinel'" class="section max-w-2xl" />

    <section class="section max-w-3xl">
      <h2 class="section-title">{{ $t('detail.why') }}</h2>
      <p class="mt-4 text-lg text-muted">{{ $t(`${base}.why`) }}</p>
    </section>

    <section v-reveal class="section max-w-3xl">
      <h2 class="section-title">{{ $t('detail.how') }}</h2>
      <ol class="mt-4">
        <li v-for="(step, i) in $tm(`${base}.how`)" :key="i" class="flex gap-4 py-3 border-b border-line">
          <span class="flex-none w-8 h-8 grid place-items-center rounded-full bg-tint font-bold text-ink">{{ i + 1 }}</span>
          <span class="text-muted">{{ $rt(step) }}</span>
        </li>
      </ol>
    </section>

    <section v-if="project.id === 'nexus'" v-reveal class="section">
      <h2 class="section-title">{{ $t('detail.shots') }}</h2>
      <div class="mt-6 grid grid-cols-1 sm:grid-cols-3 gap-6 max-w-3xl">
        <img v-for="shot in ['health', 'sport', 'journey']" :key="shot" :src="`/img/nexus/${shot}.png`" :alt="`NEXUS, ${shot}`" width="840" height="1760" loading="lazy" class="w-full h-auto rounded-xl border border-line" />
      </div>
    </section>

    <section v-for="key in ['results', 'limits']" :key="key" v-reveal class="section max-w-3xl">
      <h2 class="section-title">{{ $t(`detail.${key}`) }}</h2>
      <ul class="mt-4 list-disc pl-5 space-y-2 text-muted">
        <li v-for="(line, i) in $tm(`${base}.${key}`)" :key="i">{{ $rt(line) }}</li>
      </ul>
    </section>
  </article>
</template>

<script>
import projects from '@/data/projects.json'
import MetaTags from '@/components/MetaTags.vue'
import VerifyDemo from '@/components/VerifyDemo.vue'

export default {
  name: 'ProjectDetail',
  components: { MetaTags, VerifyDemo },
  computed: {
    project() {
      return projects.find(p => p.id === this.$route.params.id)
    },
    base() {
      return `detail.projects.${this.project.id}`
    },
    title() {
      return this.$t(`projects.items.${this.project.id}.title`)
    }
  }
}
</script>
