// Chemin du CV PDF selon la langue (généré par scripts/cv/build.py)
export function cvFilename(locale) {
  const code = { fr: 'FR', en: 'EN', es: 'ES' }[locale] || 'EN'
  return `Melchior_Jorda_AI_Engineer_${code}.pdf`
}

export function cvPath(locale) {
  return `/assets/${cvFilename(locale)}`
}
