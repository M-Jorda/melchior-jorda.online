<template>
  <div v-reveal class="section max-w-3xl">
    <h2 class="section-title">{{ title }}</h2>
    <div class="mt-4 space-y-4 text-sm sm:text-base text-muted">
      <slot />
    </div>
  </div>
</template>

<script>
export default { name: 'ResumeSection', props: { title: { type: String, required: true } } }
</script>
