<template>
  <section>
    <MetaTags :title="$t('services.title')" :description="$t('services.rates')" url="/services" />

    <h1 class="page-title">{{ $t('services.title') }}</h1>
    <p class="mt-2 text-sm font-medium text-orange-500 dark:text-orange-400">{{ $t('services.rates') }}</p>

    <OffreBlock />

    <div class="mt-10 sm:mt-12">
      <h2 class="text-lg sm:text-xl md:text-2xl font-semibold text-ink mb-2">{{ $t('about.additionalServices.title') }}</h2>
      <p class="text-sm text-muted mb-6">{{ $t('about.additionalServices.subtitle') }}</p>
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 sm:gap-6">
        <article v-for="key in ['adminPanel', 'maintenance']" :key="key" class="bg-card border border-line p-6 rounded">
          <h3 class="text-base font-semibold text-ink mb-2">{{ $t(`about.additionalServices.${key}.title`) }}</h3>
          <p class="text-sm text-muted mb-4">{{ $t(`about.additionalServices.${key}.description`) }}</p>
          <router-link to="/contact" class="inline-block px-4 py-2 rounded bg-orange-500 dark:bg-orange-400 text-white dark:text-primary hover:bg-orange-600 transition-colors font-medium text-sm">
            {{ $t(`about.additionalServices.${key}.cta`) }}
          </router-link>
        </article>
      </div>
    </div>
  </section>
</template>

<script>
import MetaTags from '@/components/MetaTags.vue'
import OffreBlock from '@/components/OffreBlock.vue'

export default {
  name: 'Services',
  components: { MetaTags, OffreBlock }
}
</script>
