// Lancé avant chaque build : un site client absent serait retiré du site en ligne sans erreur,
// Firebase répondant alors 200 avec la page du portfolio.
import fs from 'node:fs'

const required = [
  'public/minata/index.html',
  'public/trixie/index.html',
  'public/les-planches/index.html',
  'public/miss-boat/dist/index.html'
]
const missing = required.filter(file => !fs.existsSync(file))
if (missing.length) {
  console.error(`Sites clients absents :\n  ${missing.join('\n  ')}\nLancer : git submodule update --init`)
  process.exit(1)
}
