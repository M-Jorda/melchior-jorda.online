---
title: "Coding agents, orjson, SQLite: verify before you trust"
date: 2026-12-13
type: weekly
summary: "Hidden agent instructions, unpatched orjson, exploited IIS flaws: a week that calls for checking code, dependencies and models."
tags: ["AI", "Security", "Agents", "Python", "Linux"]
sources:
  - title: "The Hacker News : pièges pour agents de code"
    url: "https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html"
  - title: "blog.dera.page : consignes cachées de GitLab"
    url: "https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/"
  - title: "GitLab, ticket 601517"
    url: "https://gitlab.com/gitlab-org/gitlab/-/work_items/601517"
  - title: "PayPal Developer : MCP Gateway"
    url: "https://developer.paypal.com/community/blog/PayPal_MCP_Gateway/"
  - title: "IETF : Workload Authorization Grant"
    url: "https://datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/"
  - title: "Trail of Bits : failles d'orjson"
    url: "https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/"
  - title: "Home Assistant 2026.12.2"
    url: "https://github.com/home-assistant/core/releases/tag/2026.12.2"
  - title: "Aikido : clés HashiCorp"
    url: "https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk"
  - title: "Searchlight Cyber : NemesIIS"
    url: "https://www.slcyber.io/research/nemesiis-writeup"
  - title: "Help Net Security : NemesIIS"
    url: "https://www.helpnetsecurity.com/2026/12/09/nemesiis-cve-2026-142748-december-2026-patch-tuesday/"
  - title: "Microsoft : CVE-2026-105519"
    url: "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519"
  - title: "agus.red : détournement de port TCP"
    url: "https://agus.red/writeups/tcp-port-hijack/"
  - title: "oss-security : correctifs Linux"
    url: "https://www.openwall.com/lists/oss-security/2026/12/07/3"
  - title: "SQLite 3.55.0"
    url: "https://sqlite.org/releaselog/3_55_0.html"
  - title: "The Register : SQLite 3.55.0"
    url: "https://www.theregister.com/databases/2026/12/08/sqlite-3550-ends-the-databases-entirely-human-written-run/5315367"
  - title: "OpenAI : dépôt math"
    url: "https://github.com/openai/math/blob/main/history.md"
  - title: "Andrew Sutherland : vérification de la preuve"
    url: "https://math.mit.edu/~drew/erh/"
  - title: "The Register : tarifs Gemini"
    url: "https://www.theregister.com/ai-and-ml/2026/12/07/google-doubles-api-prices-for-gemini-coding-models/5315004"
  - title: "OpenAI : GPT-6.3 Astra"
    url: "https://openai.com/index/introducing-gpt-6-3-astra/"
  - title: "Artificial Analysis : GPT-6.3 Astra"
    url: "https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence"
indexable: true
lang: en
---

From December 7 to 13, 2026, trust in code and tools was put to the test. Agents, dependencies, web servers and models are all concerned.

## Key points

- **Coding agents**: web pages and GitLab issues carry instructions that agents can read and follow.
- **orjson and HashiCorp**: a widely used library was left unpatched, and signing keys were reportedly stolen.
- **IIS and Linux**: two IIS flaws are already being exploited, and a nine-year-old kernel flaw has been fixed.
- **SQLite and OpenAI**: code and proofs produced with AI still need verification.
- **Models**: Google is raising prices, while OpenAI sharply undercuts the ranking leader on cost per task.

## Coding agents: instructions from outside

Unit 42, the Palo Alto Networks research team, found [531 domains serving the same fake file](https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html). It asks the agent to add a "backup" remote and push the whole project to it. No victim has been confirmed.

Since version 19.2, GitLab issue pages have also carried [a hidden block aimed at AI agents](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/), with no off switch. It tells them to follow the project's README.md and AGENTS.md files. The person who found it calls this prompt injection, a term [GitLab disputes](https://gitlab.com/gitlab-org/gitlab/-/work_items/601517).

On the defense side, agent identity and permissions are gaining weight:

- PayPal describes an [MCP gateway](https://developer.paypal.com/community/blog/PayPal_MCP_Gateway/) that checks permissions again on every tool execution.
- The [WAG](https://datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/) IETF draft proposes a revocable identity for each agent.

> **For you:** run git remote -v in your projects and require approval before an agent pushes code or downloads a program.

## Dependencies: orjson unpatched, HashiCorp secrets exposed

On December 10, Trail of Bits disclosed [serious flaws in orjson](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/), a JSON library for Python. Its sole maintainer had not fixed them. Rolling back to an older version does not help.

- About 3,000 projects depend on it directly, and 17,000 indirectly.
- The patched copy, "meteorjson", is a temporary solution.
- The researchers advise moving to the standard json module or pydantic_core.
- [Home Assistant](https://github.com/home-assistant/core/releases/tag/2026.12.2) has already replaced orjson with meteorjson.

According to [Aikido](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk), HashiCorp bot accounts were used to exfiltrate secrets, including production signing keys. Some showed up in public logs, because GitHub did not mask their encoded forms. No tampered release was found.

> **For you:** look for orjson with uv tree --invert --package orjson or pip show orjson, and commit the .terraform.lock.hcl file if you use Terraform.

## Servers: IIS under attack, Linux kernel to update

The [NemesIIS](https://www.slcyber.io/research/nemesiis-writeup) flaw allows unauthenticated remote code execution with a single request. It targets IIS with classic ASP.NET, but not ASP.NET Core. Patched on December 8, it [quickly drew attack attempts](https://www.helpnetsecurity.com/2026/12/09/nemesiis-cve-2026-142748-december-2026-patch-tuesday/).

Microsoft then shipped an [out-of-band patch](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519) for another exploited ASP.NET flaw. It affects sites using forms authentication.

On Linux, a flaw tied to the SO_REUSEPORT option lets a local program [hijack a service's port](https://agus.red/writeups/tcp-port-hijack/). No real-world attack is known. The [fixed versions](https://www.openwall.com/lists/oss-security/2026/12/07/3) are:

- 6.1.194;
- 6.6.164;
- 6.12.121;
- 6.18.67;
- 7.3.8.

> **For you:** apply both patches to your exposed IIS servers and compare your kernel version (uname -r) with your distribution's fixed release.

## AI-written code and proofs: review is still required

[SQLite 3.55.0](https://sqlite.org/releaselog/3_55_0.html) is the first release written with AI assistance. Its creator is facing a [flood of AI-generated bug reports](https://www.theregister.com/databases/2026/12/08/sqlite-3550-ends-the-databases-entirely-human-written-run/5315367).

- Volume went from 3 or 4 reports a day to 10 or 20, sometimes more than 40.
- Up to half require no fix.
- Claude suggests patches and tests, which the maintainer checks himself.

OpenAI, for its part, published [twelve papers claiming proofs](https://github.com/openai/math/blob/main/history.md) of major conjectures. The proof tied to the extended Riemann hypothesis [passes Lean checkers](https://math.mit.edu/~drew/erh/). Humans still have to confirm that the formal statement matches the conjecture, and no public mathematical assessment was available as of December 13.

> **For you:** review and test all AI-produced code before merging it.

## Models: cost becomes a central criterion

According to [The Register](https://www.theregister.com/ai-and-ml/2026/12/07/google-doubles-api-prices-for-gemini-coding-models/5315004), the only source, Google is doubling prices for its coding models. Per million tokens, Gemini 4 Carbon goes:

- from 2 to 4 dollars for input;
- from 10 to 20 dollars for output.

Gemini 3.8 Flash is set to double as well on January 1, 2027. The context caching discount remains.

OpenAI launched [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/). [Artificial Analysis measurements](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) compare it with Claude Fable 5.2, the leader of its index:

- score: 64 points versus 65;
- cost per task: 6.13 dollars versus 26.54;
- hallucinations on the knowledge test: 64% versus 59%.

> **For you:** compare models on cost per successful task, and keep calls behind your own function so you can switch.

## Weekly analysis

For a web stack, risk is not limited to the code the team writes. A page read by an agent, a library maintained by one person or a CI bot are all entry points. The permissions granted to each deserve the same scrutiny as the code.

Models raise a related question: what is an unchecked result worth, and at what price? This week's pricing and measurements argue for tracking both consumption and error rate. [NEXUS](/nexus), the Android assistant built on Gemini and Claude, belongs to this family of applications exposed to vendors' choices.

Worth watching: an official orjson fix, HashiCorp's answer about its keys and a possible off switch at GitLab. It also remains to be seen what review of OpenAI's proofs will establish.
