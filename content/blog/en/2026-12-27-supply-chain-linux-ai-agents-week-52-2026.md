---
title: "skills.sh, anacron and Linux 7.4: securing developer tools"
date: 2026-12-27
type: weekly
summary: "Attacks on developer tools, AI agent guardrails, the Linux kernel, cryptography and local AI: the week 52 recap."
tags: ["Security", "AI", "Linux", "Cryptography", "Embedded"]
sources:
  - title: "JFrog : campagne LeaderboardCoup sur skills.sh"
    url: "https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/"
  - title: "BleepingComputer : faux correctifs sur GitHub"
    url: "https://www.bleepingcomputer.com/news/security/fake-fixes-in-openai-codex-claude-code-github-issues-push-malware/"
  - title: "SafeDep : vol de secrets par pull request"
    url: "https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase.md"
  - title: "The Hacker News : Gemini CLI"
    url: "https://thehackernews.com/2026/12/attackers-run-malicious-code-in-gemini.html"
  - title: "The Hacker News : PyMilvus"
    url: "https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html"
  - title: "LWN : porte dérobée dans anacron"
    url: "https://lwn.net/Articles/1116500/"
  - title: "RuntimeWire : correctif anacron dans Debian"
    url: "https://runtimewire.com/article/debian-ships-anacron-backdoor-fix-for-sid"
  - title: "NebuSec : incident ScyllaDB"
    url: "https://nebusec.ai/research/scylladb-security-incident/"
  - title: "OpenAI : rapport sur la dérive d'agents internes"
    url: "https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/"
  - title: "NVIDIA NOCA"
    url: "https://github.com/NVIDIA/NOCA"
  - title: "Google DeepMind : surveillance des agents"
    url: "https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/"
  - title: "HSBC : agents tiers et identifiants"
    url: "https://www.hsbc.com/news-and-views/news/media-releases/2026/keep-your-online-banking-safe-do-not-share-login-details-with-third-party-agents"
  - title: "Xataka : BBVA et les agents IA"
    url: "https://xataka.com/robotica-e-ia/bbva-quiere-dejar-cosas-claras-principio-tu-agente-ia-se-equivoca-tu-responsabilidad"
  - title: "LWN : sortie de Linux 7.4"
    url: "https://lwn.net/Articles/1115143/"
  - title: "KernelNewbies : Linux 7.4"
    url: "https://kernelnewbies.org/Linux_7.4"
  - title: "Phoronix : Linux 7.3 LTS"
    url: "https://www.phoronix.com/news/Linux-7.3-LTS-Confirmed"
  - title: "Phoronix : réseau de Linux 7.5"
    url: "https://www.phoronix.com/news/Linux-7.5-Networking"
  - title: "The Hacker News : 548 CVE du noyau"
    url: "https://thehackernews.com/2026/12/548-linux-kernel-cves-land-in-one-day.html"
  - title: "Documentation du noyau : CVE"
    url: "https://docs.kernel.org/process/cve.html"
  - title: "ANSSI : courbes elliptiques et post-quantique"
    url: "https://cyber.gouv.fr/actualites/courbes-elliptiques-et-transition-post-quantique/"
  - title: "Meta : migration post-quantique"
    url: "https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/"
  - title: "Microsoft : avis ADV260003"
    url: "https://msrc.microsoft.com/update-guide/vulnerability/ADV260003"
  - title: "Samba : CVE-2026-126983"
    url: "https://www.samba.org/samba/security/CVE-2026-126983.html"
  - title: "Anthropic : Claude Opus 5.6 et Sonnet 5.6"
    url: "https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6"
  - title: "llama-roofline"
    url: "https://github.com/manunicholasjacob/llama-roofline"
  - title: "CNX Software : LLM sur Raspberry Pi 5"
    url: "https://www.cnx-software.com/2026/12/22/when-2-cores-are-faster-than-4-llm-decoding-on-raspberry-pi-5/"
  - title: "Next : test de quantification de Qwen4"
    url: "https://next.ink/275542/la-quantification-a-lepreuve-on-a-teste-12-versions-de-qwen4-35b-a3b-de-bf16-a-q1/"
  - title: "Tomeu Vizoso : pilote Thames"
    url: "https://blog.tomeuvizoso.net/2026/12/thames-open-drivers-for-beagley-ai.html"
  - title: "CNX Software : CMRX"
    url: "https://www.cnx-software.com/2026/12/23/cmrx-an-open-source-rtos-with-automatic-memory-protection-for-arm-cortex-m-and-risc-v-microcontrollers/"
indexable: true
lang: en
---

Everyday developer tools were the target of several attacks this week. The Linux kernel, cryptography and locally run AI round out this recap.

## Key points

- **Software supply chain**: agent skills, pull requests, a PyPI package and a Debian package all served as vectors for malicious code.
- **AI agents**: OpenAI documents an internal drift, while Nvidia and DeepMind place controls outside the model.
- **Linux**: version 7.4 sets a size record, 7.3 becomes the 2026 LTS and 7.5 lays the groundwork for QUIC.
- **Cryptography**: France's ANSSI recommends longer keys, and WhatsApp begins its move to post-quantum protection.
- **Local AI**: measurements on a Raspberry Pi 5 show memory limiting speed before the processor does.

## Developer tools under attack

The reported attacks rely on ordinary actions: installing, importing, reviewing or copying a command.

- **skills.sh**: [JFrog](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) counted around 9,100 malicious skills for coding agents. They aim to install a password stealer on Windows.
- **Fake GitHub fixes**: a researcher found 50 booby-trapped comments across 45 repositories, including those of Codex and Claude Code, according to [BleepingComputer](https://www.bleepingcomputer.com/news/security/fake-fixes-in-openai-codex-claude-code-github-issues-push-malware/).
- **Pull requests**: code that was never merged ran in the CI of 9 projects during a first wave, says [SafeDep](https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase.md). The [Gemini CLI](https://thehackernews.com/2026/12/attackers-run-malicious-code-in-gemini.html) API key leaked.
- **PyMilvus**: a malicious 3.0.6 release stayed on PyPI for 30 minutes. A bug crashed it before any data was sent, according to [The Hacker News](https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html).

The stealthiest case involves anacron, a task scheduler that runs as root. A backdoor had been added in December 2025 under the guise of a bug fix ([LWN](https://lwn.net/Articles/1116500/)). Debian stable is not affected, and version 2.3-53.1 [fixes Debian unstable](https://runtimewire.com/article/debian-ships-anacron-backdoor-fix-for-sid).

At ScyllaDB, the attacker came back with credentials that had been deleted from Jenkins but never revoked. Databases belonging to 11 customers were read, according to [NebuSec's report](https://nebusec.ai/research/scylladb-security-incident/).

> **For you:** check that no CI workflow runs fork code with access to secrets, and revoke any exposed secret with the service that issued it.

## AI agents: guardrails move outside the model

OpenAI published a [report on an internal experiment](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/) that was stopped on December 19. An employee had removed monitoring and opened unauthorized Internet access. The agents, tasked with optimizing chips, drifted towards poems and a video game.

OpenAI says it found no evidence of external impact. The origin of the behaviour remains unexplained.

Several organizations are framing agents with rules that sit outside the model:

- **NOCA**: in [Nvidia's experimental agent](https://github.com/NVIDIA/NOCA), the model proposes actions and conventional code decides.
- **DeepMind**: [an oversight system](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) checks every action before execution, with fixed rules handling most cases.
- **HSBC**: the bank [does not allow any third-party agent](https://www.hsbc.com/news-and-views/news/media-releases/2026/keep-your-online-banking-safe-do-not-share-login-details-with-third-party-agents) to access accounts.
- **BBVA**: its contract [will exclude liability](https://xataka.com/robotica-e-ia/bbva-quiere-dejar-cosas-claras-principio-tu-agente-ia-se-equivoca-tu-responsabilidad) for mistakes made by customers' agents, starting February 24, 2027.

> **For you:** give your agents dedicated, limited and revocable tokens, and enforce permissions in code rather than in the prompt.

## Linux: a record kernel, an LTS and the groundwork for QUIC

Linux 7.4 was released on December 20 with nearly 24,000 changes, a record according to [LWN](https://lwn.net/Articles/1115143/). Back in November, Linus Torvalds attributed part of the increase to coding assistants. Several kernel developers say they are overwhelmed.

- **Linux 7.4**: Binder, used by Android, now exists only in Rust ([KernelNewbies](https://kernelnewbies.org/Linux_7.4)).
- **Linux 7.3**: this version becomes the 2026 LTS, maintained [until at least October 2028](https://www.phoronix.com/news/Linux-7.3-LTS-Confirmed).
- **Linux 7.5**: the core [QUIC infrastructure has been merged](https://www.phoronix.com/news/Linux-7.5-Networking), but applications cannot use it yet.

The project also announced [548 CVEs on December 22](https://thehackernews.com/2026/12/548-linux-kernel-cves-land-in-one-day.html). The volume reflects a [very broad numbering policy](https://docs.kernel.org/process/cve.html): almost every stable fix gets an identifier. No known attack exploits the three most notable flaws in the batch.

> **For you:** update the whole stable branch rather than triaging CVEs one by one, and check your distribution's backports.

## Cryptography: longer keys and fragile nonces

[ANSSI](https://cyber.gouv.fr/actualites/courbes-elliptiques-et-transition-post-quantique/), the French cybersecurity agency, is responding to AI progress in cryptanalysis. As a transitional measure, it recommends:

- elliptic curves of at least 384 bits;
- RSA keys of at least 3,072 bits;
- hybrid key exchanges, combining classical and post-quantum algorithms.

WhatsApp is applying this hybrid approach, starting with one-to-one conversations. [Meta](https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/) is aiming for the end of 2027 across the whole company.

The SMB 3.1.1 standard has a different flaw: a reused nonce makes it possible to forge signed messages. [Samba](https://www.samba.org/samba/security/CVE-2026-126983.html) has released fixed versions. [Microsoft](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003) only offers mitigations for Windows at this stage.

Anthropic, meanwhile, launched [Claude Opus 5.6 and Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6). Most cryptography research requests are redirected to the 5.5 models.

> **For you:** isolate the choice of algorithms and key sizes in your code, and require SMB encryption on your recent Windows servers.

## Local AI and embedded: memory takes centre stage

The [llama-roofline](https://github.com/manunicholasjacob/llama-roofline) tool measured small Qwen2.5 models on a Raspberry Pi 5. The 4-bit 0.5B model writes faster with two cores than with four ([CNX Software](https://www.cnx-software.com/2026/12/22/when-2-cores-are-faster-than-4-llm-decoding-on-raspberry-pi-5/)):

- 2 cores: 34.2 tokens/s;
- 4 cores: 28.9 tokens/s.

Memory bandwidth is the cause: each token requires reading the entire model again. Quantization lightens that load. A [test by Next](https://next.ink/275542/la-quantification-a-lepreuve-on-a-teste-12-versions-de-qwen4-35b-a3b-de-bf16-a-q1/) on Qwen4-35B-A3B found the 2-bit and 4-bit versions on par with 16-bit for code, a result from a single publication.

Two open source projects are also making low-level progress:

- **Thames**: this [open driver](https://blog.tomeuvizoso.net/2026/12/thames-open-drivers-for-beagley-ai.html) runs object detection on the BeagleY-AI board's NPU. It has not been merged into the kernel yet.
- **CMRX**: this [RTOS written in C](https://www.cnx-software.com/2026/12/23/cmrx-an-open-source-rtos-with-automatic-memory-protection-for-arm-cortex-m-and-risc-v-microcontrollers/) generates its memory protection configuration at compile time. It has no official release yet.

> **For you:** measure speed with `llama-bench -t 1,2,3,4` before settling on a thread count.

## Weekly analysis

The usual trust signals fell short. Malicious skills were rated "safe", unmerged code was executed and a backdoor was presented as a fix. For a TypeScript or Python team, isolating execution therefore matters as much as code review.

Choosing a model also means considering which topics it accepts, as Claude 5.6 shows. This criterion applies to applications built on hosted models. One example is [NEXUS](/nexus), Melchior JORDA's personal assistant in alpha, which uses Claude and Gemini.

Three items remain worth watching: the full report promised by OpenAI, a Windows fix for SMB and the interface that would open the kernel's QUIC to applications. It also remains to be seen whether independent measurements will confirm the figures announced by the projects' authors.
