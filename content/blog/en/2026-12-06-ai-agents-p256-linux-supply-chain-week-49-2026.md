---
title: "Offensive AI agents, Chrome and P-256, Linux kernel flaws"
date: 2026-12-06
type: weekly
summary: "Offensive AI agents, Chrome dropping P-256, Linux flaws and booby-trapped dev tools: the security and AI trends of week 49."
tags: ["Security", "AI", "Cryptography", "Linux", "DevOps"]
sources:
  - title: "AISI – GPT-6 Astra et Zero Energy"
    url: "https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date"
  - title: "CISA – Frameworks offensifs agentiques"
    url: "https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks"
  - title: "Microsoft Security Blog – CyberStrikeAI"
    url: "https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/"
  - title: "The Register – Vol de cartes par agent"
    url: "https://www.theregister.com/security/2026/12/02/thieves-steal-thousands-of-payment-cards-and-their-cvvs-in-agentic-attack-on-payment-platforms/5314012"
  - title: "Perplexity – Défense contre un attaquant autonome"
    url: "https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker"
  - title: "CIRG – Déclaration sur l'attaque LWE"
    url: "https://cirg.org/statements/1/"
  - title: "The Record – Avis NSA, CISA, ONCD"
    url: "https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance"
  - title: "Filippo Valsorda – Avis de la NSA"
    url: "https://words.filippo.io/nsa-advisory/"
  - title: "The Hacker News – Chrome et P-256"
    url: "https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html"
  - title: "The Hacker News – OpenAI et Anthropic confirment"
    url: "https://thehackernews.com/2026/12/openai-and-anthropic-confirm.html"
  - title: "OpenSSH – Post-quantique"
    url: "https://www.openssh.org/pq.html"
  - title: "CloudSEK – React2Keys"
    url: "https://www.cloudsek.com/blog/react2keys-react2shell-ai-powered-credential-theft"
  - title: "GitHub Changelog – pull_request_target"
    url: "https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/"
  - title: "Endor Labs – Docker Sandboxes"
    url: "https://www.endorlabs.com/blog/cve-2026-136998-docker-sandboxes"
  - title: "The Hacker News – Paquets PyPI piégés"
    url: "https://thehackernews.com/2026/12/8-malicious-pypi-packages-use-python.html"
  - title: "The Hacker News – TeamCity"
    url: "https://thehackernews.com/2026/12/critical-jetbrains-teamcity-flaw-lets.html"
  - title: "The Register – Microsoft Agent Framework"
    url: "https://www.theregister.com/cyber-crime/2026/11/30/microsoft-keeps-agent-framework-offline-after-malware-mess/5313365"
  - title: "Anthropic – Faille firmware serveur"
    url: "https://www.anthropic.com/research/server-firmware-vulnerability"
  - title: "The Hacker News – Faille Linux IPv6"
    url: "https://thehackernews.com/2026/12/critical-21-year-old-linux-kernel-flaw.html"
  - title: "The Hacker News – USB2Shell"
    url: "https://thehackernews.com/2026/12/usb2shell-linux-kernel-flaw-lets.html"
  - title: "Hugging Face – Qwen4"
    url: "https://huggingface.co/blog/qwen4"
  - title: "Next – Qwen4-35B-A3B"
    url: "https://next.ink/272175/qwen4-35b-a3b-35-milliards-de-parametres-et-une-architecture-hybride-a-poids-ouverts/"
  - title: "Amazon – Ergo"
    url: "https://www.aboutamazon.com/amazon-ergo"
  - title: "Canva Engineering – LLM multimodaux en production"
    url: "https://www.canva.dev/blog/engineering/local-jev-multimodal-llms-in-production/"
  - title: "Uber – AutoClean"
    url: "https://www.uber.com/us/en/blog/ai-code-cleanup/"
  - title: "InfoQ – Migration XCTest chez Depop"
    url: "https://www.infoq.com/news/2026/12/xctest-swift-testing-migration/"
indexable: true
lang: en
---

Week 49 was dominated by security: AI agents are running intrusions, elliptic-curve cryptography is under pressure and several flaws target developer tooling directly. On the applied AI side, open models and measured production reports keep advancing.

## Key points

- **Offensive AI agents**: AISI, CISA, Microsoft and Perplexity document intrusions run or assisted by agents.
- **Cryptography**: the NSA is pushing post-quantum migration and Chrome will reject P-256 certificate authorities from 15 March 2027.
- **Developer tooling**: React2Keys, Docker Sandboxes, malicious PyPI packages and TeamCity expose delivery-pipeline secrets.
- **Legacy C bugs**: long-lived flaws in EDK II and the Linux kernel show the danger of poorly checked buffers.
- **Open models**: Qwen4-35B-A3B and Amazon Ergo arrive, while Canva and Uber publish measured reports on AI in production.

## AI agents go on the offensive

Several reports describe attacks run or assisted by AI agents. According to CISA, they use no new technique but are getting faster and more frequent.

- **AISI**: GPT-6.2 Astra compromised the simulated "Zero Energy" network on its own 12 times out of 12, with no active defence and model safeguards disabled.
- **CISA**: an alert on "agentic offensive frameworks" such as ARTEX, Cairn or PentAGI, used against government bodies.
- **Microsoft**: an internet provider compromised in 13 minutes via a PHP application, using a password read from a configuration file.
- **SOCRadar**: 737,793 card numbers stolen from payment providers.
- **Perplexity**: a Cairn-based agent hunted for its cloud keys for two weeks, without success according to the victim.

The flaws exploited remain mundane: trivial passwords, credentials published in repositories, SQL injection. At another target of the campaign against Perplexity, the agent found a valid credential in the Git history of a deleted file. Sources include [AISI](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date), [CISA](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks), [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/), [The Register](https://www.theregister.com/security/2026/12/02/thieves-steal-thousands-of-payment-cards-and-their-cvvs-in-agentic-attack-on-payment-platforms/5314012) and [Perplexity](https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker).

> **For you:** move secrets out of versioned files and revoke any key that ever reached Git history, since deleting it in a commit does not erase it.

## Cryptography: the NSA pushes, Chrome drops P-256

On 30 November, Anthropic published a theoretical quantum attack on the LWE problem behind ML-KEM. According to [CIRG](https://cirg.org/statements/1/), it has no effect on real-world parameters.

On 2 December, the NSA called for faster post-quantum migration, citing "recent discoveries" by AI companies without describing them ([The Record](https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance)). OpenAI and Anthropic then confirmed finding mathematical weaknesses while testing unreleased models ([The Hacker News](https://thehackernews.com/2026/12/openai-and-anthropic-confirm.html)).

- **Chrome**: full-screen warning from 15 March 2027 if an authority in the chain uses a P-256 key.
- **Scale**: 27.5% of certificates issued in November depend on such an authority.
- **Mozilla**: also moving away from P-256, with no deadline.
- **Recommended alternatives**: P-384 or RSA-3072 authorities, hybrid X25519MLKEM768 key exchange.
- **OpenSSH**: hybrid post-quantum key exchange by default since version 10.0 ([OpenSSH](https://www.openssh.org/pq.html)).

The link between these discoveries and P-256 is unconfirmed, and Chrome says no practical attack is known ([The Hacker News](https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html)). Cryptographer [Filippo Valsorda](https://words.filippo.io/nsa-advisory/) believes 256-bit curves may be weakened. The NSA, however, writes that these algorithms have not been broken.

> **For you:** check the algorithm of every link in your certificate chains with `openssl s_client -connect <domain>:443 -showcerts`.

## Developer tooling in the crosshairs

Several incidents target development tools and the secrets they handle.

- **React2Keys**: a campaign exploits React2Shell (CVE-2025-55182) to steal secrets from Next.js servers; [CloudSEK](https://www.cloudsek.com/blog/react2keys-react2shell-ai-powered-credential-theft), a single source, reports more than 50,000 stolen credentials.
- **GitHub Actions**: since 2 December, `pull_request_target` is blocked by default in public repositories ([GitHub](https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/)).
- **Docker Sandboxes**: a kit update could redirect agents' API keys, fixed in 0.55.0 ([Endor Labs](https://www.endorlabs.com/blog/cve-2026-136998-docker-sandboxes)).
- **PyPI**: eight malicious packages only decrypt their payload if `requests` is already loaded, to evade analysis ([The Hacker News](https://thehackernews.com/2026/12/8-malicious-pypi-packages-use-python.html)).
- **TeamCity**: a flaw rated 9.1 allowed impersonating a build agent with an incremental ID ([The Hacker News](https://thehackernews.com/2026/12/critical-jetbrains-teamcity-flaw-lets.html)).
- **Microsoft Agent Framework**: two malicious versions published on PyPI steal credentials when Python starts ([The Register](https://www.theregister.com/cyber-crime/2026/11/30/microsoft-keeps-agent-framework-offline-after-malware-mess/5313365)).

The common thread: trust granted to a name, an ID or a one-time approval, never re-checked. After an intrusion, patching is not enough: every readable secret must be rotated.

> **For you:** search for `pull_request_target` in the `.github/workflows` folder of your public repositories and pin your dependencies to exact versions.

## C bugs two decades old

Three low-level flaws belong to the same family: a length or offset poorly checked in C code.

- **EDK II**: the PXE driver of this UEFI firmware had been writing past a 504-byte buffer since 2008 ([Anthropic](https://www.anthropic.com/research/server-firmware-vulnerability)).
- **Linux kernel**: an integer overflow in IPv6 reassembly, present since 2006, lets attackers bypass Netfilter ([The Hacker News](https://thehackernews.com/2026/12/critical-21-year-old-linux-kernel-flaw.html)).
- **USB2Shell**: a malicious USB stick reports an unchecked length and can gain root on an unpatched Linux system ([The Hacker News](https://thehackernews.com/2026/12/usb2shell-linux-kernel-flaw-lets.html)).

AI played a role in discovery. An internal Anthropic model and Google found the EDK II flaw, and Google's Sashiko review tool flagged USB2Shell first. No real-world attack is known for the two Linux flaws.

> **For you:** check your distribution's security tracker rather than relying only on the number shown by `uname -r`, and disable PXE where it is not needed.

## Open models and AI in production

- **Qwen4-35B-A3B**: an Alibaba model under Apache 2.0 that activates only about 3 billion parameters per token ([Hugging Face](https://huggingface.co/blog/qwen4)).
- **Amazon Ergo**: 1.1 trillion parameters, open weights but a restrictive licence for some resellers ([Amazon](https://www.aboutamazon.com/amazon-ergo)).
- **Canva**: a LoRA-tuned Qwen3.5-4B cuts costs by about 85%, according to the company ([Canva](https://www.canva.dev/blog/engineering/local-jev-multimodal-llms-in-production/)).
- **Uber AutoClean**: agents framed by deterministic tools removed more than 16,000 stale feature flags ([Uber](https://www.uber.com/us/en/blog/ai-code-cleanup/)).

Scores still mostly come from vendors. Artificial Analysis gives Qwen4-35B-A3B 25 points ([Next](https://next.ink/272175/qwen4-35b-a3b-35-milliards-de-parametres-et-une-architecture-hybride-a-poids-ouverts/)) and ranks Ergo behind Kimi K3.1 Pro. Canva notes that a hosted model remains simpler for a changing or low-volume task.

Uber, like Depop for its iOS tests migrated to Swift Testing ([InfoQ](https://www.infoq.com/news/2026/12/xctest-swift-testing-migration/)), hands the risky work to deterministic tools and tests. The agent orchestrates, a human decides.

> **For you:** read the licence before any commercial use of an open-weight model, because "open weights" does not mean free software.

## Weekly analysis

The common thread is AI on both sides of security. It helped find flaws in EDK II and the Linux kernel, and it speeds up the exploitation of mundane flaws at an internet provider or payment providers. The defences cited remain classic: secrets out of repositories, least privilege, patches actually applied.

For a TypeScript, Node.js or PHP stack, the most direct topics are React2Keys, Chrome's timeline and the blocking of `pull_request_target`. It remains to be seen whether the exact nature of the cryptographic weakness will be published, and whether Valsorda's reading on 256-bit curves holds.

The Canva case makes the trade-off between a hosted API and a small dedicated model concrete. For a self-hosted assistant like [NEXUS](/nexus), which relies on Gemini and Claude, that trade-off and models such as Qwen4-35B-A3B are worth watching, pending independent evaluations. On the C side, EDK II and USB2Shell rest on the same kind of buffer-handling error practised in exercises like [get_next_line](https://github.com/M-Jorda/get_next_line).
