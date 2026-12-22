<template>
  <section>
    <MetaTags :title="$t('about.title') + ' | Melchior JORDA'" :description="$t('about.intro')" url="/about" />

    <h1 class="page-title">{{ $t('about.title') }}</h1>

    <p class="mt-6 bg-card border border-line p-6 sm:p-8 rounded text-base sm:text-lg text-muted leading-relaxed">{{ $t('about.intro') }}</p>

    <div class="mt-8">
      <h2 class="section-title mb-4">{{ $t('about.credentials.title') }}</h2>
      <div class="flex flex-col gap-3 text-sm sm:text-base text-muted">
        <p>{{ $t('about.credentials.fortyTwo') }}</p>
        <div><NasaBadge variant="sm" /></div>
        <p>{{ $t('about.credentials.nasa') }}</p>
        <p>{{ $t('about.credentials.nexus') }}</p>
      </div>
    </div>

    <div class="mt-10">
      <h2 class="section-title mb-4">{{ $t('resume.ai_skills.title') }}</h2>
      <ul class="space-y-2 text-sm sm:text-base text-muted">
        <li v-for="(item, i) in $tm('resume.ai_skills.items')" :key="i"><strong>{{ $rt(item.label) }}</strong> {{ $rt(item.text) }}</li>
      </ul>
    </div>

    <div class="mt-10">
      <h2 class="section-title mb-4">{{ $t('resume.stack.title') }}</h2>
      <SkillLevels />
    </div>

    <div class="mt-10">
      <h2 class="section-title mb-4">{{ $t('resume.languages.title') }}</h2>
      <p class="text-sm sm:text-base text-muted">{{ $t('resume.languages.text') }}</p>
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
