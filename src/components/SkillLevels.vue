<template>
  <dl>
    <div v-for="(item, i) in $tm('resume.stack.items')" :key="i" class="py-3 border-b border-line sm:grid sm:grid-cols-[17rem_1fr] sm:gap-4">
      <dt class="font-bold text-ink">{{ $rt(item.label).replace(/\s*:$/, '') }}</dt>
      <dd class="text-muted">{{ $rt(item.text) }}</dd>
    </div>
  </dl>
</template>

<script>
export default { name: 'SkillLevels' }
</script>
