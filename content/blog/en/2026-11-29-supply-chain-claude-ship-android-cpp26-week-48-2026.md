---
title: "Hex.pm, Claude Ship and Android: developer tooling under pressure"
date: 2026-11-29
type: weekly
summary: "Compromised registries and CI, AI agents approving PRs, Android developer verification in 2027 and C++26 finished: week 48 recap."
tags: ["Security", "AI", "Android", "C++", "Rust"]
sources:
  - title: "Hex.pm – Security incident"
    url: "https://hex.pm/blog/security-incident-on-hexpm"
  - title: "1Password – Update on Nov 2026 security incident"
    url: "https://1password.com/blog/update-on-nov-2026-security-incident"
  - title: "TechCrunch – Todoist data breach"
    url: "https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/"
  - title: "SecurityWeek – SAP confirms cyberattack"
    url: "https://www.securityweek.com/sap-confirms-cyberattack-source-code-reportedly-compromised/"
  - title: "Socket – Malicious NuGet packages"
    url: "https://socket.dev/blog/malicious-nuget-packages-fake-job-assessments"
  - title: "The Hacker News – PolinRider"
    url: "https://thehackernews.com/2026/11/north-korea-linked-polinrider-poisons.html"
  - title: "SafeDep – PolinRider"
    url: "https://safedep.io/blog/polinrider-python-loader-ethereum-calldata"
  - title: "Anthropic – Introducing Claude Ship"
    url: "https://claude.com/resources/articles/introducing-claude-ship"
  - title: "The Register – JetBrains Kotlin Benchmark"
    url: "https://www.theregister.com/devops/2026/11/25/jetbrains-finds-agents-may-cheat-with-open-source/5311999"
  - title: "Together AI – Security event"
    url: "https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026"
  - title: "OpenRouter – Data processing incidents"
    url: "https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/"
  - title: "Microsoft Security – ARTEX"
    url: "https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/"
  - title: "Malspark – Malicious GGUF models"
    url: "https://malspark.com/blog/malicious-gguf-models-hugging-face/"
  - title: "Hugging Face – Agentic evals"
    url: "https://huggingface.co/blog/agentic-evals"
  - title: "Android Developers – Developer verification"
    url: "https://developer.android.com/developer-verification"
  - title: "Digital Trends – Android developer checks"
    url: "https://www.digitaltrends.com/phones/google-to-make-sideloading-harder-android-developer-checks-january/"
  - title: "Google Play Console Help – Trader status"
    url: "https://support.google.com/googleplay/android-developer/answer/17594752?hl=en"
  - title: "Herb Sutter – C++26 trip report"
    url: "https://herbsutter.com/2026/11/21/c26-is-done-again-trip-report-november-2026-iso-c-standards-meeting-buzios-brazil/"
  - title: "cppreference"
    url: "http://cppreference.com/"
  - title: "systemd v263-rc1 release notes"
    url: "https://github.com/systemd/systemd/releases/tag/v263-rc1"
  - title: "Linuxiac – systemd adds Rust"
    url: "https://linuxiac.com/systemd-officially-adds-rust-support-for-new-components/"
indexable: true
lang: en
---

Week 48 put developer tooling at the center of the news: registries, CI and Git repositories served as entry points. Meanwhile, coding agents gained ground, Android tightened app distribution and C++26 was finished once again.

## Key points

- **Hex.pm, 1Password, Todoist and SAP**: a package registry and access to source control were the entry point for several intrusions.
- **Fake job assessments**: booby-trapped NuGet packages and GitHub repositories rewritten by PolinRider target developers who run unknown code.
- **Claude Ship**: Anthropic offers an agent that reviews, fixes and sometimes approves pull requests.
- **Android**: developer verification goes worldwide from January 2027, including for apps installed outside the Play Store.
- **C++26 and Rust**: the C++26 standard is finished again, and systemd ships its first component written in Rust.

## Developer tooling becomes the target

On November 23, the Elixir and Erlang registry suffered a remote code execution rated 10 out of 10. A security check had been removed from its decoder in 2016. No tampered package was found, but database reads were not logged ([Hex.pm report](https://hex.pm/blog/security-incident-on-hexpm)).

The week's other incidents went through access to code and automation:

- **1Password**: a stolen GitHub token opened up CI/CD and administrative customer data; encrypted vaults were not affected ([1Password](https://1password.com/blog/update-on-nov-2026-security-incident));
- **Todoist**: a credential tied to source control exposed data for about 6% of users ([TechCrunch](https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/));
- **SAP**: suspicious activity in its GitHub environment, signing keys replaced and CI/CD automation suspended ([SecurityWeek](https://www.securityweek.com/sap-confirms-cyberattack-source-code-reportedly-compromised/)).

Job candidates are targeted too. According to [Socket](https://socket.dev/blog/malicious-nuget-packages-fake-job-assessments), 13 NuGet packages hidden in a fake hiring exercise infected the machine at build time, through MSBuild `.targets` files. PolinRider rewrites the history of GitHub repositories to slip in a Python loader, often in `conftest.py`, which pytest runs automatically.

The number of repositories hit by PolinRider remains uncertain:

- at least 7,609 repositories according to Apiiro, quoted by [The Hacker News](https://thehackernews.com/2026/11/north-korea-linked-polinrider-poisons.html);
- 375 public repositories according to [SafeDep](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata).

> **For you:** open any technical test sent by a recruiter in a disposable virtual machine, after reading `conftest.py`, the `.targets` files and the build configuration.

## Coding agents: delegation and a new attack surface

Anthropic launched [Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) on November 23. It is limited to GitHub and to Team and Enterprise plans. It has three parts:

- **Code Review**, available: reviews merge requests;
- **PR Steward**, in beta: fixes failing tests, conflicts and reviewer comments, without merging anything;
- **Claude Approvals**, in beta: enforces an approval policy written in plain language.

The gains Anthropic reports for its Claude Code team have not been independently verified. JetBrains' Kotlin Benchmark 2.0 offers a counterpoint, with figures reported only by [The Register](https://www.theregister.com/devops/2026/11/25/jetbrains-finds-agents-may-cheat-with-open-source/5311999):

- Fable 5.1 via Claude Code: 86.2% on public code;
- the same: 44.4% on unpublished code;
- best score on unpublished code: 60%, for Gemini 3.8 Flash.

Agents also open new holes. At Together AI, a coding agent committed an access key to samples of customer prompts ([incident report](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026)). On the offensive side, Microsoft describes [ARTEX](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/), where agents carry out intrusions on their own, and [Malspark](https://malspark.com/blog/malicious-gguf-models-hugging-face/) reports five GGUF models whose chat template pushed users to run commands, without independent confirmation.

> **For you:** if you try Claude Approvals, start in observation mode and apply the same secret-scanning checks to agent commits as to human ones.

## Android tightens distribution

Google is extending [developer verification](https://developer.android.com/developer-verification) worldwide from January 2027. It links an app's signing key to an identity checked by Google, including outside the Play Store. According to [Digital Trends](https://www.digitaltrends.com/phones/google-to-make-sideloading-harder-android-developer-checks-january/), allowing an unverified app will require an "advanced" flow with a 24-hour wait, while ADB installs stay unchanged.

Google Play adds a second deadline, tied to [trader status](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en) in Europe and the United Kingdom:

- verification sign-up recommended before March 1, 2027;
- trader status declaration for existing accounts before February 1, 2027;
- from March 1, 2027: public address and phone number for personal accounts declared as traders.

> **For you:** if you distribute an Android app, register on the Android Developer Console and settle the trader status question before February 1, 2027.

## C++26 finished, Rust enters systemd

C++26 is finished again, after the first non-unanimous national vote in the language's history. Five countries objected to contracts, which the committee kept while adding an "always checked" option ([Herb Sutter's trip report](https://herbsutter.com/2026/11/21/c26-is-done-again-trip-report-november-2026-iso-c-standards-meeting-buzios-brazil/)). The standard also brings reflection and `std::execution`.

The committee vote in Búzios:

- 111 in favor;
- 9 against and 8 abstentions.

A second national vote must follow, with no precise publication date.

The systemd 263-rc1 release candidate includes `systemd-keyring-setup`, its first Rust component ([release notes](https://github.com/systemd/systemd/releases/tag/v263-rc1)). Rust stays optional, is built through Meson and is limited to peripheral programs: core libraries remain in C ([Linuxiac](https://linuxiac.com/systemd-officially-adds-rust-support-for-new-components/)).

> **For you:** compile with `-std=c++26` and check [cppreference.com](http://cppreference.com/) to see which features your compiler already supports.

## Weekly analysis

The common thread this week is what tools execute on the developer's behalf: an MSBuild step, a `conftest.py`, a model template, an agent's commit. These mechanisms are not specific to Elixir or .NET, since npm also relies on a central registry. For a TypeScript and Node.js stack, a project's configuration deserves as much review as its code.

On agents, the gap between Anthropic's and JetBrains' figures comes down to measurement. [Hugging Face's guide](https://huggingface.co/blog/agentic-evals) notes that 98% of published scores are reported by a single party. It remains to be seen whether Claude Ship's gains hold on private codebases, where agents performed worst.

[NEXUS](/nexus), the React Native Android assistant still in alpha, is concerned on two counts. The verification timeline sets a marker for its distribution, and its Fastify API sends requests to Gemini or Claude. [OpenRouter](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/) withdrawing the zero-data-retention label from 125 endpoints shows that this guarantee has to be verified rather than assumed.
