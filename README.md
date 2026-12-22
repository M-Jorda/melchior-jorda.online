# melchior-jorda.online

Source of my personal website: **[melchior-jorda.online](https://melchior-jorda.online)** — projects, School 42 work,
résumé and a tech blog.

## Stack

- Vue 3, Vue Router, vue-i18n (English, French, Spanish)
- Vite and Tailwind CSS
- Blog built from Markdown files at build time (English and French)
- EmailJS for the contact form
- Firebase Hosting

## The blog pipeline

A script ([`scripts/blog-digest/`](scripts/blog-digest)) turns a daily tech digest received by email into blog posts:

1. it reads the digest over IMAP, read-only;
2. Claude writes the post in English and French, with no tools and a JSON schema for the output;
3. code checks the result: links that are neither in the digest nor among my projects are removed, and a post that
   fails validation twice is not published;
4. it builds the site, commits the posts, deploys and pushes.

It runs on my own machine as a scheduled task, not in GitHub Actions. Details, in French:
[scripts/blog-digest/README.md](scripts/blog-digest/README.md).

## Run it locally

Requires Node.js 22.

```bash
npm ci
cp src/config/emailjs.config.example.js src/config/emailjs.config.js   # the contact form needs real values
npm run dev
```

```bash
npm run build     # production build in dist/
npm run preview   # serve that build
npm run lint      # blog build, blog pipeline and header
```
