<template>
  <component
    :is="hasPage ? 'router-link' : 'button'"
    v-bind="hasPage ? { to: `/projects/${project.id}` } : { type: 'button' }"
    class="row md:grid md:grid-cols-[14rem_1fr_15rem] md:gap-6"
    @click="hasPage || (showModal = true)"
  >
    <span class="block text-2xl font-bold text-ink">{{ title }}</span>
    <span class="block text-muted">
      {{ description }}
      <span class="block mt-1 text-sm font-semibold text-link">{{ $t(hasPage ? 'detail.read' : 'projects.seeMore') }}</span>
    </span>
    <span class="block mt-2 md:mt-1 text-sm text-muted">{{ project.technologies.join(', ') }}</span>
  </component>
  <ProjectModal v-if="!hasPage" :project="showModal ? project : null" @close="showModal = false" />
</template>

<script>
import ProjectModal from '@/components/ProjectModal.vue'

export default {
  name: 'ProjectCard',
  components: { ProjectModal },
  props: { project: { type: Object, required: true } },
  data() {
    return { showModal: false }
  },
  computed: {
    hasPage() {
      return this.$te(`detail.projects.${this.project.id}.why`)
    },
    title() {
      const key = `projects.items.${this.project.id}.title`
      return this.$te(key) ? this.$t(key) : this.project.title
    },
    description() {
      const base = `projects.items.${this.project.id}.`
      if (this.$te(base + 'clientContext')) return this.$t(base + 'clientContext')
      return this.$te(base + 'description') ? this.$t(base + 'description') : this.project.description
    }
  }
}
</script>
