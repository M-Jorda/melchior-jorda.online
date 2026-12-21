---
title: "Supply chain attacks, Cisco ASA flaw and Rust in systemd"
date: 2026-12-20
type: weekly
summary: "Supply chain attacks (Vite, Redis, 1Password), an exploited Cisco ASA flaw and Rust in systemd: week 51 in brief."
tags: ["Security", "Supply chain", "Rust", "Linux", "AI"]
sources:
  - title: "Corgea"
    url: "https://corgea.com/research/cve-2026-140097-vite-dev-server-virtual-module-injection-exploited-december-2026"
  - title: "The Hacker News (Vite)"
    url: "https://thehackernews.com/2026/12/hackers-exploit-critical-vite-flaw-to.html"
  - title: "Air Security"
    url: "https://www.air.security/blog-posts/ai-hulud"
  - title: "StepSecurity"
    url: "https://www.stepsecurity.io/blog/zotero-mcp-server-pypi-compromised"
  - title: "The Hacker News (Redis)"
    url: "https://thehackernews.com/2026/12/two-redis-engineers-github-accounts.html"
  - title: "Redis"
    url: "https://redis.io/blog/security-incident-redis-development-systems-122026/"
  - title: "1Password"
    url: "https://1password.com/blog/security-incident-root-cause-remediation-nov-2026"
  - title: "GitHub"
    url: "https://blog.github.com/security/update-on-the-may-2026-github-security-incident/"
  - title: "Rapid7"
    url: "https://www.rapid7.com/blog/post/etr-cve-2026-131524-critical-rce-vulnerability-in-cisco-asa-and-ftd/"
  - title: "Node.js"
    url: "https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability"
  - title: "The Hacker News (Node.js)"
    url: "https://thehackernews.com/2026/12/critical-nodejs-26-jsonparse-flaw-could.html"
  - title: "The Hacker News (Dirty Wrap)"
    url: "https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html"
  - title: "Google Project Zero"
    url: "https://projectzero.google/2026/12/linux-ip-concurrency.html"
  - title: "Dropbear SSH"
    url: "https://matt.ucc.asn.au/dropbear/CHANGES"
  - title: "Linuxiac (systemd 263)"
    url: "https://linuxiac.com/systemd-263-released-with-its-first-rust-written-component/"
  - title: "Linuxiac (Bcachefs)"
    url: "https://linuxiac.com/bcachefs-is-now-an-entirely-rust-based-filesystem/"
  - title: "Next (Discord Phoenix)"
    url: "https://next.ink/brief-article/discord-phoenix-la-version-native-en-rust-est-en-test-chez-les-abonnes-nitro/"
  - title: "Next (application Xbox)"
    url: "https://next.ink/274057/microsoft-degaine-une-preversion-en-rust-de-son-application-xbox/"
  - title: "GitHub (SDK Rust d'Anthropic)"
    url: "https://github.com/anthropics/anthropic-sdk-rust"
  - title: "Git"
    url: "https://git-scm.com/docs/BreakingChanges"
  - title: "SGDSN (INESIA)"
    url: "https://www.sgdsn.gouv.fr/publications/evaluation-des-competences-cyber-dagents-ia-bases-sur-des-modeles-frontiere-travers"
  - title: "Google"
    url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/"
  - title: "The Register (Airbus)"
    url: "https://www.theregister.com/cyber-crime/2026/12/16/airbuss-all-hands-bug-alarms-go-off-65-times-as-ai-flaw-finding-goes-into-overdrive/5316379"
  - title: "libjpeg-turbo"
    url: "https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959"
indexable: true
lang: en
---

Week 51 is marked by attacks on developer tooling and by several critical flaws in the kernel, a runtime and firewalls. Rust is also making its way into system components.

## Key points

- **Developer tooling**: Vite, AI-Hulud, Zotero MCP, Redis and 1Password were hit by attacks that went through exposed servers, stolen tokens or hijacked maintainer accounts.
- **Cisco ASA and FTD**: the CVE-2026-131524 flaw, rated 10 out of 10, is exploited and has no workaround.
- **Linux kernel and Node.js 26**: Dirty Wrap, a TCP flaw and a JSON.parse bug call for updates and reboots.
- **Rust**: systemd 263 ships its first Rust component, and Bcachefs is now written in Rust.
- **AI and security**: INESIA measures agents that are capable but unreliable, and Google gives unverified figures for Gemini Titanium.

## Developer tooling: stolen tokens, exposed servers

Most of these attacks divert legitimate access. Attackers steal a token or an account, then publish trojaned code or print secrets.

Vite is the most direct case for web developers, according to the [Corgea](https://corgea.com/research/cve-2026-140097-vite-dev-server-virtual-module-injection-exploited-december-2026) analysis:

- The CVE-2026-140097 flaw, rated 9.1 out of 10, comes from request text inserted unescaped into generated JavaScript.
- It affects development servers exposed with `--host`, not sites built with `vite build`.
- Exploitation began on 1 December, with more than 700 IP addresses, according to [The Hacker News](https://thehackernews.com/2026/12/hackers-exploit-critical-vite-flaw-to.html).
- CISA added it to its known exploited vulnerabilities list on 11 December.
- Fixes exist, including 6.4.6, 7.3.8, 8.1.7 and 8.3.7; the 4.x and 5.x branches have none.

The other cases target repositories and pipelines:

- **AI-Hulud**: described by [Air Security](https://www.air.security/blog-posts/ai-hulud) on 10 December, this worm adds Claude Code and Gemini CLI hooks, a Cursor rule and a VS Code task to repositories. About 385 repositories are affected. Revoking a token can trigger a wipe of the home directory, so researchers advise cleaning the machine first.
- **Zotero MCP**: the trojaned version 0.18.1 went out through PyPI's official release system with a valid provenance attestation ([StepSecurity](https://www.stepsecurity.io/blog/zotero-mcp-server-pypi-compromised)). The last clean version is 0.18.0. The attestation shows where a package was built, not that its code is safe.
- **Redis**: on 14 December, 27 changes hit 9 public repositories, according to [The Hacker News](https://thehackernews.com/2026/12/two-redis-engineers-github-accounts.html). The workflows printed secrets in encoded form, which slips past GitHub's masking. Redis found no trace of a modified package and replaced its signing key ([Redis statement](https://redis.io/blog/security-incident-redis-development-systems-122026/)).
- **1Password**: a fake recruiter sent a developer a trojaned coding exercise, which led to the theft of a GitHub token ([1Password](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)). Creating a release tag required no review, and unreviewed code ran for 24 minutes in production. According to the company, the encrypted vaults are intact.

GitHub also published the outcome of its May incident: about 4,300 internal repositories were copied ([GitHub](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)).

> **For you:** Review the `.claude/`, `.cursor/`, `.vscode/` and `.github/` folders of an unfamiliar repository as you would code, and keep `--host` for a trusted network.

## Critical flaws: firewalls, kernel and runtime

Several very serious flaws were published or exploited in low-level layers:

- **Cisco ASA and FTD**: CVE-2026-131524 is a heap buffer overflow, reachable with SSL VPN enabled. No authentication is required and Cisco states there is no workaround. The fix dates from September, but Cisco only learned of the exploitation in November. [Rapid7](https://www.rapid7.com/blog/post/etr-cve-2026-131524-critical-rce-vulnerability-in-cisco-asa-and-ftd/) recommends an urgent update, then a search for signs of intrusion.
- **Node.js 26**: CVE-2026-143945 (9.8 out of 10) is a use-after-free in V8 that affects every version up to 26.15.0. The fix is 26.15.1, and a `try/catch` does not protect ([Node.js advisory](https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability)). Versions 22 and 24 are not affected.
- **Dirty Wrap**: CVE-2026-145930 lets a local user become root through kTLS, on kernels 4.20 to 7.4-rc6. A proof-of-concept is public, and no real attack is reported ([The Hacker News](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)). Debian 12 was still vulnerable at publication.
- **TCP flaw**: for CVE-2026-98432, Project Zero shows a trigger over a plain TCP connection. Disabling MPTCP is therefore not enough ([Project Zero](https://projectzero.google/2026/12/linux-ip-concurrency.html)). Neither a takeover nor a real attack has been demonstrated.
- **Dropbear**: version 2026.95 fixes a timing attack on ECDSA signatures (CVE-2026-146431), per the [changelog](https://matt.ucc.asn.au/dropbear/CHANGES). No exploitation is known.

For Node.js, the fix had existed in V8 since 1 October, according to [The Hacker News](https://thehackernews.com/2026/12/critical-nodejs-26-jsonparse-flaw-could.html). Researcher Tyler Nighswander says he found the flaw with Claude and Anthropic Research.

> **For you:** Update ASA and FTD firewalls without delay, move Node.js 26 to 26.15.1 and install your distribution's patched kernel before rebooting.

## Rust in the low-level layers

Rust is advancing in widely used software, in small steps:

- **systemd 263**: first Rust code, limited to the experimental, optional systemd-keyring-setup component. It requires Rust 1.85 or newer, and the core stays in C ([Linuxiac](https://linuxiac.com/systemd-263-released-with-its-first-rust-written-component/)).
- **Bcachefs 1.40**: about 150,000 lines moved to Rust. `unsafe` blocks drop from over 2,000 to about 430, so "100% Rust" does not mean "100% safe" ([Linuxiac](https://linuxiac.com/bcachefs-is-now-an-entirely-rust-based-filesystem/)).
- **Discord Phoenix**: the native app Nitro subscribers have been testing since 10 December is built on GPUI, which has not reached 1.0 ([Next](https://next.ink/brief-article/discord-phoenix-la-version-native-en-rust-est-en-test-chez-les-abonnes-nitro/)).
- **Xbox app**: the Rust preview claims up to 70% less memory, according to Microsoft. Next measured 60 to 100 MB for the preview. The current app uses 300 to 400 MB ([Next](https://next.ink/274057/microsoft-degaine-une-preversion-en-rust-de-son-application-xbox/)).
- **Anthropic's Rust SDK**: in public beta, it requires Rust 1.94.1 or newer, and its interface may change before 1.0 ([GitHub](https://github.com/anthropics/anthropic-sdk-rust)).
- **Git 3.0**: Rust will be required to build Git, with no release date set ([Git documentation](https://git-scm.com/docs/BreakingChanges)).

> **For you:** If you build systemd or Git yourself, plan for a Rust toolchain: systemd 263's component requires Rust 1.85 or newer, and Git 3.0 will need it.

## AI and security: real capabilities, figures to cross-check

INESIA, which brings together ANSSI, Inria, LNE and PEReN, tested AI agents on ten France Cybersecurity Challenge exercises ([report](https://www.sgdsn.gouv.fr/publications/evaluation-des-competences-cyber-dagents-ia-bases-sur-des-modeles-frontiere-travers)). The results show a real but uneven capability:

- Claude Opus 4.8: 67% of challenges solved;
- GLM 5.3: 52%;
- Mistral Large 4: 39%.

Out of 60 agent-challenge pairs, only 15 succeed on every attempt. The average rises from 53% to 75% when the best of several attempts is kept. A CTF is not a real intrusion, and the models tested are not the most recent ones.

Google presents Gemini Titanium, reserved for the Fairwind Beacon program. The company announces 140 previously unknown flaws in Chrome, a figure not verified by third parties ([Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)).

At Airbus, digital vice-president Catherine Jestin counts 65 priority-zero flaws by the end of August. The whole of 2025 had 10 ([The Register](https://www.theregister.com/cyber-crime/2026/12/16/airbuss-all-hands-bug-alarms-go-off-65-times-as-ai-flaw-finding-goes-into-overdrive/5316379)). These are figures from a single company.

In open source, the libjpeg-turbo maintainer is freezing new features until 2028. He says the rate of AI-generated bug reports has multiplied by at least 10 ([GitHub discussion](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959)).

> **For you:** FCSC's online challenges, which include beginner levels, are a way to practice security skills.

## Weekly analysis

The common thread is legitimate access being hijacked. With Zotero MCP, the provenance attestation was valid despite the trojaned code. With Redis, GitHub's masking did not catch encoded secrets. Existing controls are therefore not always enough, and the configuration of agents, workflows and extensions deserves the same review as code.

On flaws, the gap between a fix and real protection stands out. Cisco had patched in September a flaw whose exploitation was only known in November, and Debian 12 was still vulnerable to Dirty Wrap at publication. The [Miss Boat](/miss-boat/index.html) project, built with Vue.js and Vite, is a reason to check which Vite version its development server uses. Rust is progressing in small steps: a single optional component in systemd, and GPUI without a 1.0 release at Discord.

To watch: the number of Cisco devices affected and the identity of the attackers, both still unknown. It also remains to be seen whether the security notes of upcoming Chrome releases will confirm the 140 flaws Google announced, and how often the TCP race occurs on a real server.
