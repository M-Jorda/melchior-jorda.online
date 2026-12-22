// Apparition au défilement. Sans IntersectionObserver ou avec « animations réduites », rien n'est masqué.
export default {
  mounted(el) {
    if (!window.IntersectionObserver || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
    el.classList.add('reveal')
    el._reveal = new IntersectionObserver(([entry]) => {
      if (!entry.isIntersecting) return
      el.classList.replace('reveal', 'reveal-in')
      el._reveal.disconnect()
      // Libère transform/transition pour les effets de survol
      setTimeout(() => el.classList.remove('reveal-in'), 600)
    })
    el._reveal.observe(el)
  },
  unmounted(el) {
    el._reveal?.disconnect()
  }
}
