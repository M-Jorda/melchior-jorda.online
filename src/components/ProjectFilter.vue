<template>
  <div
    role="tablist"
    class="mt-6 flex flex-wrap gap-2"
    @keydown="handleKeydown"
  >
    <button
      v-for="tab in tabs"
      :key="tab.value"
      role="tab"
      :aria-selected="activeTab === tab.value"
      :tabindex="activeTab === tab.value ? 0 : -1"
      @click="selectTab(tab.value)"
      :class="tabClass(tab.value)"
    >
      {{ $t(tab.labelKey) }}
    </button>
  </div>
</template>

<script>
export default {
  name: 'ProjectFilter',
  props: {
    modelValue: {
      type: String,
      default: 'ai'
    }
  },
  data() {
    return {
      activeTab: this.modelValue,
      tabs: [
        { value: 'ai',     labelKey: 'projects.filter.ai' },
        { value: '42',     labelKey: 'projects.filter.projets42' },
        { value: 'other',  labelKey: 'projects.filter.other' },
        { value: 'client', labelKey: 'projects.filter.clients' }
      ]
    }
  },
  methods: {
    selectTab(value) {
      this.activeTab = value
      this.$emit('tab-change', value)
    },
    tabClass(value) {
      const base = 'px-4 py-2 text-sm font-semibold border-2 transition-colors duration-200'
      return value === this.activeTab
        ? `${base} bg-ink border-ink text-paper`
        : `${base} border-line text-ink hover:bg-tint`
    },
    handleKeydown(event) {
      if (event.key !== 'ArrowRight' && event.key !== 'ArrowLeft') return
      event.preventDefault()
      const idx = this.tabs.findIndex(t => t.value === this.activeTab)
      let next
      if (event.key === 'ArrowRight') {
        next = this.tabs[(idx + 1) % this.tabs.length]
      } else {
        next = this.tabs[(idx - 1 + this.tabs.length) % this.tabs.length]
      }
      this.selectTab(next.value)
      this.$nextTick(() => {
        const buttons = this.$el.querySelectorAll('[role="tab"]')
        const nextIdx = this.tabs.findIndex(t => t.value === next.value)
        if (buttons[nextIdx]) buttons[nextIdx].focus()
      })
    }
  }
}
</script>
