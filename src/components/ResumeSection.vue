<template>
  <div class="mt-6 sm:mt-8">
    <h2 class="text-lg sm:text-xl md:text-2xl font-semibold text-primary dark:text-accent-50 border-b-2 border-primary dark:border-accent-100 pb-2">{{ title }}</h2>
    <div class="mt-4 space-y-4 text-sm sm:text-base text-slate-600 dark:text-accent-200">
      <slot />
    </div>
  </div>
</template>

<script>
export default { name: 'ResumeSection', props: { title: { type: String, required: true } } }
</script>
