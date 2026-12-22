<template>
  <footer class="bg-primary dark:bg-slate-800 text-neutral dark:text-accent-50 py-6 md:py-8 transition-colors duration-300">
    <div class="container mx-auto px-4 text-sm text-neutral dark:text-accent-50">
      <!-- Layout responsive: colonne sur mobile, ligne sur desktop -->
      <div class="flex flex-col md:flex-row items-center justify-between gap-4 md:gap-0">
        <!-- Copyright -->
        <div class="text-center md:text-left">© {{ year }} Melchior JORDA</div>
        
        <!-- Liens -->
        <nav class="flex flex-col sm:flex-row gap-3 sm:gap-4 items-center text-center" aria-label="Footer links">
          <router-link to="/services" class="text-orange-200 dark:text-orange-400 hover:text-orange-300 transition-colors duration-300">
            {{ $t('nav.services') }}
          </router-link>
          <a
            :href="linkedin"
            target="_blank"
            rel="noopener noreferrer"
            class="text-orange-200 dark:text-orange-400 hover:text-orange-300 dark:hover:text-orange-300 transition-colors duration-300"
            aria-label="Visit LinkedIn profile"
          >
            {{ $t('footer.linkedin') }}
          </a>
          <a
            :href="github"
            target="_blank"
            rel="noopener noreferrer"
            class="text-orange-200 dark:text-orange-400 hover:text-orange-300 dark:hover:text-orange-300 transition-colors duration-300"
            aria-label="Visit GitHub profile"
          >
            GitHub
          </a>
          <a
            :href="cvPath"
            :download="cvFilename"
            class="text-orange-200 dark:text-orange-400 hover:text-orange-300 dark:hover:text-orange-300 transition-colors duration-300"
            aria-label="Download CV as PDF"
          >
            {{ $t('footer.download_cv') }}
          </a>
          <a
            href="#"
            @click.prevent="openMail"
            class="text-orange-200 dark:text-orange-400 hover:text-orange-300 dark:hover:text-orange-300 transition-colors duration-300"
            aria-label="Send email"
          >
            {{ displayEmail }}
          </a>
        </nav>
      </div>
    </div>
  </footer>
</template>

<script>
import { cvFilename, cvPath } from '@/config/cv'

export default {
  data() {
    return {
      year: new Date().getFullYear(),
      linkedin: 'https://www.linkedin.com/in/melchior-jorda-354a31270',
      github: 'https://github.com/M-Jorda',
      mailUser: 'jorda.j.fr',
      mailHost: 'gmail.com',
      emailRevealed: false
    }
  },
  computed: {
    cvPath() {
      return cvPath(this.$i18n.locale)
    },
    cvFilename() {
      return cvFilename(this.$i18n.locale)
    },
    mailtoObfuscated() {
      return `mailto:${this.mailUser}@${this.mailHost}`
    },
    displayEmail() {
      return this.emailRevealed ? `${this.mailUser}@${this.mailHost}` : 'Email'
    }
  },
  methods: {
    openMail() {
      this.emailRevealed = true
      this.$nextTick(() => {
        window.location.href = this.mailtoObfuscated
      })
    }
  }
}
</script>
