<template>
  <dl class="grid grid-cols-1 md:grid-cols-3 gap-4">
    <div v-for="(item, i) in $tm('resume.stack.items')" :key="i" class="bg-accent-50 dark:bg-slate-800 p-4 rounded-lg">
      <dt class="text-sm font-semibold text-orange-600 dark:text-orange-400">{{ $rt(item.label).replace(/\s*:$/, '') }}</dt>
      <dd class="mt-2 text-sm text-slate-600 dark:text-accent-200">{{ $rt(item.text) }}</dd>
    </div>
  </dl>
</template>

<script>
export default { name: 'SkillLevels' }
</script>
