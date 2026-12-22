<template>
  <div class="sheet">
    <h2 class="text-lg font-bold text-ink border-b-2 border-ink pb-2">{{ $t('demo.title') }}</h2>
    <p class="mt-4 text-lg leading-[2.2] text-ink">
      <span :class="cls(0)">203.0.113.42</span> {{ $t('demo.made') }}
      <span :class="cls(1)">{{ count }} {{ $t('demo.logins') }}</span> {{ $t('demo.against') }}
      <span :class="cls(2)">{{ $t('demo.user') }}</span>, {{ $t('demo.at') }}
      <span :class="cls(3)">02:14 UTC</span>. {{ $t('demo.see') }}
      <span :class="cls(4)">#4117</span>.
    </p>
    <p class="mt-4 mb-4 min-h-[3.2rem] font-bold text-ink" aria-live="polite">{{ message }}</p>
    <div class="flex flex-wrap gap-3">
      <button type="button" class="action action-main action-small" @click="check(true)">{{ $t('demo.inject') }}</button>
      <button type="button" class="action action-small" @click="check(false)">{{ $t('demo.replay') }}</button>
    </div>
    <p class="mt-4 text-xs text-muted">{{ $t('demo.note') }}</p>
  </div>
</template>

<script>
// Illustration du vérificateur de Sentinel : données fictives, aucune requête.
export default {
  name: 'VerifyDemo',
  data() {
    return { states: ['', '', '', '', ''], count: 37, status: null }
  },
  computed: {
    message() {
      if (!this.status) return ''
      if (this.status === 'rejected') return this.$t('demo.rejected', { fact: `${this.count} ${this.$t('demo.logins')}` })
      return this.$t(`demo.${this.status}`, { n: this.states.length })
    }
  },
  mounted() {
    this.check(false)
  },
  beforeUnmount() {
    this.run++
  },
  created() {
    this.run = 0
  },
  methods: {
    cls(i) {
      return ['fact', this.states[i] && `fact-${this.states[i]}`]
    },
    sleep(ms) {
      const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches
      return new Promise(resolve => setTimeout(resolve, still ? 0 : ms))
    },
    async check(lie) {
      const me = ++this.run
      this.states = ['', '', '', '', '']
      this.count = lie ? 370 : 37
      for (let i = 0; i < this.states.length; i++) {
        this.status = 'checking'
        this.states[i] = 'check'
        await this.sleep(550)
        if (me !== this.run) return
        if (lie && i === 1) {
          this.states[i] = 'bad'
          this.status = 'rejected'
          // Avec « animations réduites », on garde le temps de lire le rejet
          await new Promise(resolve => setTimeout(resolve, 2200))
          if (me !== this.run) return
          this.count = 37
        }
        this.states[i] = 'ok'
      }
      this.status = 'ok'
    }
  }
}
</script>

<style scoped>
.fact { border-bottom: 2px dashed #94a3b8; padding: 0 2px; transition: background .3s, border-color .3s; }
.fact-check { background: var(--tint); border-color: #ff7a18; }
.fact-ok { background: rgba(34, 197, 94, .18); border-bottom: 2px solid #15803d; }
.fact-bad { background: rgba(239, 68, 68, .2); border-bottom: 2px solid #dc2626; text-decoration: line-through; }
</style>
