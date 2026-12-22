<template>
  <section class="pb-8">
    <MetaTags :title="$t('resume.title') + ' | Melchior JORDA'" :description="$t('resume.profile.description')" url="/resume" />

    <h1 class="text-xl sm:text-2xl md:text-3xl font-bold text-primary dark:text-accent-50">{{ $t('resume.title') }}</h1>
    <p class="mt-3 text-sm sm:text-base text-slate-600 dark:text-accent-200">{{ $t('resume.download') }}</p>

    <div class="mt-3 flex flex-wrap gap-3">
      <a class="inline-block px-5 py-2.5 rounded-lg bg-orange-500 dark:bg-orange-400 text-white dark:text-primary hover:bg-orange-600 font-medium" :href="pdf" :download="filename">{{ $t('resume.download_link') }}</a>
      <a class="inline-block px-5 py-2.5 rounded-lg border-2 border-orange-500 text-orange-600 dark:text-orange-400 font-medium" :href="pdf" target="_blank" rel="noopener">{{ $t('resume.open_link') }}</a>
    </div>

    <div class="mt-4 rounded-lg overflow-hidden border border-slate-200 dark:border-slate-700 bg-accent-50 dark:bg-slate-800">
      <object :key="pdf" :data="`${pdf}#view=FitH`" type="application/pdf" class="w-full h-[75vh] min-h-[480px]" :aria-label="$t('resume.viewer_title')">
        <p class="p-6 text-center text-slate-600 dark:text-accent-200">{{ $t('resume.viewer_fallback') }}</p>
      </object>
    </div>

    <ResumeSection :title="$t('resume.profile.title')">
      <p>{{ $t('resume.profile.description') }}</p>
    </ResumeSection>

    <ResumeSection :title="$t('resume.ai_skills.title')">
      <p v-for="(item, i) in $tm('resume.ai_skills.items')" :key="i"><strong>{{ $rt(item.label) }}</strong> {{ $rt(item.text) }}</p>
    </ResumeSection>

    <ResumeSection :title="$t('resume.ai_projects.title')">
      <article v-for="(project, i) in $tm('resume.ai_projects.items')" :key="i">
        <h3 class="font-semibold text-primary dark:text-accent-50">{{ $rt(project.name) }} · {{ $rt(project.date) }}</h3>
        <ul class="mt-1 list-disc pl-5">
          <li v-for="(point, j) in project.points" :key="j">{{ $rt(point) }}</li>
        </ul>
      </article>
    </ResumeSection>

    <ResumeSection :title="$t('resume.experience.title')">
      <article v-for="key in ['lqa_tester', 'nainvert', 'internship']" :key="key">
        <h3 class="font-semibold text-primary dark:text-accent-50">{{ $t(`resume.experience.${key}.title`) }}</h3>
        <p class="text-xs sm:text-sm">{{ $t(`resume.experience.${key}.date`) }}</p>
        <p class="mt-1">{{ $t(`resume.experience.${key}.description`) }}</p>
      </article>
    </ResumeSection>

    <ResumeSection :title="$t('resume.stack.title')">
      <SkillLevels />
    </ResumeSection>

    <ResumeSection :title="$t('resume.education.title')">
      <article v-for="key in ['school42', 'eni']" :key="key">
        <h3 class="font-semibold text-primary dark:text-accent-50">{{ $t(`resume.education.${key}.title`) }}</h3>
        <p>{{ $t(`resume.education.${key}.description`) }}</p>
      </article>
      <article>
        <h3 class="font-semibold text-primary dark:text-accent-50">{{ $t('resume.hackathons.nasa.title') }}</h3>
        <p>Re-Fresh Earth · {{ $t('resume.hackathons.nasa.date') }}</p>
      </article>
    </ResumeSection>

    <ResumeSection :title="$t('resume.languages.title')">
      <p>{{ $t('resume.languages.text') }}</p>
    </ResumeSection>

    <ResumeSection :title="$t('resume.hobbies.title')">
      <p>{{ $t('resume.hobbies.description') }}</p>
    </ResumeSection>
  </section>
</template>

<script>
import MetaTags from '@/components/MetaTags.vue'
import ResumeSection from '@/components/ResumeSection.vue'
import SkillLevels from '@/components/SkillLevels.vue'
import { cvFilename, cvPath } from '@/config/cv'

export default {
  name: 'Resume',
  components: { MetaTags, ResumeSection, SkillLevels },
  computed: {
    filename() {
      return cvFilename(this.$i18n.locale)
    },
    pdf() {
      return cvPath(this.$i18n.locale)
    }
  }
}
</script>
