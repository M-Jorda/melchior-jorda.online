<template>
  <section>
    <MetaTags :title="$t('about.title') + ' | Melchior JORDA'" :description="$t('about.intro')" url="/about" />

    <h1 class="text-xl sm:text-2xl md:text-3xl font-bold text-primary dark:text-accent-50">{{ $t('about.title') }}</h1>

    <p class="mt-6 bg-accent-50 dark:bg-slate-800 p-6 sm:p-8 rounded-lg text-base sm:text-lg text-slate-600 dark:text-accent-200 leading-relaxed">{{ $t('about.intro') }}</p>

    <div class="mt-8">
      <h2 class="text-lg sm:text-xl font-semibold text-primary dark:text-accent-50 mb-4">{{ $t('about.credentials.title') }}</h2>
      <div class="flex flex-col gap-3 text-sm sm:text-base text-slate-600 dark:text-accent-200">
        <p>{{ $t('about.credentials.fortyTwo') }}</p>
        <div><NasaBadge variant="sm" /></div>
        <p>{{ $t('about.credentials.nasa') }}</p>
        <p>{{ $t('about.credentials.nexus') }}</p>
      </div>
    </div>

    <div class="mt-10">
      <h2 class="text-lg sm:text-xl md:text-2xl font-semibold text-primary dark:text-accent-50 mb-4">{{ $t('resume.ai_skills.title') }}</h2>
      <ul class="space-y-2 text-sm sm:text-base text-slate-600 dark:text-accent-200">
        <li v-for="(item, i) in $tm('resume.ai_skills.items')" :key="i"><strong>{{ $rt(item.label) }}</strong> {{ $rt(item.text) }}</li>
      </ul>
    </div>

    <div class="mt-10">
      <h2 class="text-lg sm:text-xl md:text-2xl font-semibold text-primary dark:text-accent-50 mb-4">{{ $t('resume.stack.title') }}</h2>
      <SkillLevels />
    </div>

    <div class="mt-10">
      <h2 class="text-lg sm:text-xl md:text-2xl font-semibold text-primary dark:text-accent-50 mb-2">{{ $t('resume.languages.title') }}</h2>
      <p class="text-sm sm:text-base text-slate-600 dark:text-accent-200">{{ $t('resume.languages.text') }}</p>
    </div>
  </section>
</template>

<script>
import MetaTags from '@/components/MetaTags.vue'
import NasaBadge from '@/components/NasaBadge.vue'
import SkillLevels from '@/components/SkillLevels.vue'

export default {
  name: 'About',
  components: { MetaTags, NasaBadge, SkillLevels }
}
</script>
