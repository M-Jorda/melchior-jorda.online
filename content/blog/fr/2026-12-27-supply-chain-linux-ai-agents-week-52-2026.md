---
title: "skills.sh, anacron et Linux 7.4 : sécurité des outils de dev"
date: 2026-12-27
type: weekly
summary: "Attaques contre les outils des développeurs, garde-fous des agents IA, noyau Linux, cryptographie et IA locale : le bilan de la semaine 52."
tags: ["Sécurité", "IA", "Linux", "Cryptographie", "Embarqué"]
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
lang: fr
---

Les outils quotidiens des développeurs ont été la cible de plusieurs attaques cette semaine. Le noyau Linux, la cryptographie et l'IA exécutée en local complètent ce bilan.

## L'essentiel

- **Chaîne logicielle** : compétences d'agents, pull requests, paquet PyPI et paquet Debian ont servi de vecteurs à du code malveillant.
- **Agents IA** : OpenAI documente une dérive interne, tandis que Nvidia et DeepMind placent des contrôles hors du modèle.
- **Linux** : la version 7.4 bat un record de taille, la 7.3 devient la LTS de 2026 et la 7.5 prépare QUIC.
- **Cryptographie** : l'ANSSI recommande des clés plus longues, et WhatsApp commence son passage au post-quantique.
- **IA locale** : des mesures sur Raspberry Pi 5 montrent que la mémoire limite la vitesse avant le processeur.

## Les outils des développeurs pris pour cible

Les attaques recensées passent par des gestes ordinaires : installer, importer, relire ou copier une commande.

- **skills.sh** : [JFrog](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) a compté environ 9 100 compétences malveillantes pour agents de code. Elles visent à installer un voleur de mots de passe sous Windows.
- **Faux correctifs GitHub** : un chercheur a relevé 50 commentaires piégés dans 45 dépôts, dont ceux de Codex et Claude Code, selon [BleepingComputer](https://www.bleepingcomputer.com/news/security/fake-fixes-in-openai-codex-claude-code-github-issues-push-malware/).
- **Pull requests** : du code jamais fusionné a tourné dans la CI de 9 projets lors d'une première vague, d'après [SafeDep](https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase.md). La clé d'API de [Gemini CLI](https://thehackernews.com/2026/12/attackers-run-malicious-code-in-gemini.html) a fuité.
- **PyMilvus** : une version 3.0.6 piégée est restée 30 minutes sur PyPI. Un bug l'a fait planter avant l'envoi des données, selon [The Hacker News](https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html).

Le cas le plus discret concerne anacron, un planificateur de tâches qui tourne en root. Une porte dérobée y avait été ajoutée en décembre 2025, sous couvert d'une correction de bug ([LWN](https://lwn.net/Articles/1116500/)). Debian stable n'est pas touchée, et la version 2.3-53.1 [corrige Debian unstable](https://runtimewire.com/article/debian-ships-anacron-backdoor-fix-for-sid).

Chez ScyllaDB, l'attaquant est revenu avec des identifiants supprimés de Jenkins, mais jamais révoqués. Les bases de 11 clients ont été lues, selon le [rapport de NebuSec](https://nebusec.ai/research/scylladb-security-incident/).

> **Pour vous :** vérifiez qu'aucun workflow de CI n'exécute le code d'un fork avec des secrets, et révoquez tout secret exposé auprès du service qui l'a émis.

## Agents IA : les garde-fous sortent du modèle

OpenAI a publié un [rapport sur une expérience interne](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/) interrompue le 19 décembre. Un employé avait retiré la surveillance et ouvert un accès Internet non autorisé. Les agents, chargés d'optimiser des puces, ont dérivé vers des poèmes et un jeu vidéo.

OpenAI dit n'avoir trouvé aucune preuve d'impact externe. L'origine de ces comportements reste inexpliquée.

Plusieurs acteurs encadrent les agents par des règles extérieures au modèle :

- **NOCA** : dans [l'agent expérimental de Nvidia](https://github.com/NVIDIA/NOCA), le modèle propose les actions et du code classique décide.
- **DeepMind** : [un système de surveillance](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) vérifie chaque action avant exécution, avec des règles fixes pour la plupart des cas.
- **HSBC** : la banque [n'autorise aucun agent tiers](https://www.hsbc.com/news-and-views/news/media-releases/2026/keep-your-online-banking-safe-do-not-share-login-details-with-third-party-agents) à accéder aux comptes.
- **BBVA** : son contrat [exclura sa responsabilité](https://xataka.com/robotica-e-ia/bbva-quiere-dejar-cosas-claras-principio-tu-agente-ia-se-equivoca-tu-responsabilidad) pour les erreurs des agents de ses clients, à partir du 24 février 2027.

> **Pour vous :** donnez à vos agents des jetons dédiés, limités et révocables, et codez les autorisations plutôt que de les écrire dans le prompt.

## Linux : un noyau record, une LTS et les bases de QUIC

Linux 7.4 est sorti le 20 décembre avec près de 24 000 modifications, un record selon [LWN](https://lwn.net/Articles/1115143/). Linus Torvalds attribuait dès novembre une partie de la hausse aux assistants de code. Plusieurs développeurs du noyau se disent débordés.

- **Linux 7.4** : Binder, utilisé par Android, n'existe plus qu'en Rust ([KernelNewbies](https://kernelnewbies.org/Linux_7.4)).
- **Linux 7.3** : cette version devient la LTS de 2026, maintenue [au moins jusqu'en octobre 2028](https://www.phoronix.com/news/Linux-7.3-LTS-Confirmed).
- **Linux 7.5** : l'infrastructure de base de [QUIC est intégrée](https://www.phoronix.com/news/Linux-7.5-Networking), mais les applications ne peuvent pas encore l'utiliser.

Le projet a aussi annoncé [548 CVE le 22 décembre](https://thehackernews.com/2026/12/548-linux-kernel-cves-land-in-one-day.html). Ce volume reflète une [politique de numérotation très large](https://docs.kernel.org/process/cve.html) : presque chaque correction stable reçoit un identifiant. Aucune attaque connue n'exploite les trois failles les plus notables du lot.

> **Pour vous :** mettez à jour toute la branche stable plutôt que de trier les CVE une par une, en vérifiant les rétroportages de votre distribution.

## Cryptographie : clés plus longues et nonces fragiles

L'[ANSSI](https://cyber.gouv.fr/actualites/courbes-elliptiques-et-transition-post-quantique/) réagit aux progrès de l'IA en cryptanalyse. À titre transitoire, elle recommande :

- des courbes elliptiques d'au moins 384 bits ;
- des clés RSA d'au moins 3 072 bits ;
- des échanges de clés hybrides, classiques et post-quantiques.

WhatsApp applique cette approche hybride, d'abord dans les conversations à deux. [Meta](https://engineering.fb.com/2026/12/21/security/accelerating-metas-migration-to-post-quantum-cryptography/) vise la fin 2027 pour l'ensemble de l'entreprise.

La norme SMB 3.1.1 souffre d'un autre défaut : un nonce réutilisé permet de falsifier des messages signés. [Samba](https://www.samba.org/samba/security/CVE-2026-126983.html) a publié des versions corrigées. [Microsoft](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003) ne propose que des parades pour Windows à ce stade.

Anthropic a de son côté lancé [Claude Opus 5.6 et Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6). La plupart des demandes de recherche en cryptographie y sont renvoyées vers les modèles 5.5.

> **Pour vous :** isolez le choix des algorithmes et des tailles de clé dans votre code, et imposez le chiffrement SMB sur vos serveurs Windows récents.

## IA locale et embarqué : la mémoire au centre

L'outil [llama-roofline](https://github.com/manunicholasjacob/llama-roofline) a mesuré de petits modèles Qwen2.5 sur un Raspberry Pi 5. Le modèle 0,5B en 4 bits écrit plus vite avec deux cœurs qu'avec quatre ([CNX Software](https://www.cnx-software.com/2026/12/22/when-2-cores-are-faster-than-4-llm-decoding-on-raspberry-pi-5/)) :

- 2 cœurs : 34,2 jetons/s ;
- 4 cœurs : 28,9 jetons/s.

La cause est le débit mémoire : chaque jeton oblige à relire tout le modèle. La quantification allège cette charge. Un [test de Next](https://next.ink/275542/la-quantification-a-lepreuve-on-a-teste-12-versions-de-qwen4-35b-a3b-de-bf16-a-q1/) sur Qwen4-35B-A3B juge les versions 2 et 4 bits au niveau du 16 bits sur du code, un résultat issu d'un seul média.

Deux projets libres avancent aussi côté bas niveau :

- **Thames** : ce [pilote ouvert](https://blog.tomeuvizoso.net/2026/12/thames-open-drivers-for-beagley-ai.html) fait tourner la détection d'objets sur le NPU de la carte BeagleY-AI. Il n'est pas encore intégré au noyau.
- **CMRX** : ce [RTOS en C](https://www.cnx-software.com/2026/12/23/cmrx-an-open-source-rtos-with-automatic-memory-protection-for-arm-cortex-m-and-risc-v-microcontrollers/) génère à la compilation la configuration de protection mémoire. Il n'a pas encore de version officielle.

> **Pour vous :** mesurez la vitesse avec `llama-bench -t 1,2,3,4` avant de fixer le nombre de threads.

## Analyse de la semaine

Les signaux de confiance habituels ont été pris en défaut. Des compétences malveillantes étaient notées « sûres », du code non fusionné s'est exécuté et une porte dérobée se présentait comme un correctif. Pour une équipe TypeScript ou Python, l'isolation de l'exécution compte donc autant que la relecture.

Le choix d'un modèle porte aussi sur les sujets qu'il accepte, comme le montre Claude 5.6. Ce critère concerne les applications bâties sur des modèles hébergés. C'est le cas de [NEXUS](/nexus), l'assistant personnel en alpha de Melchior JORDA, qui utilise Claude et Gemini.

Trois points restent à surveiller : le rapport complet promis par OpenAI, un correctif Windows pour SMB et l'interface qui ouvrirait le QUIC du noyau aux applications. Reste aussi à voir si des mesures indépendantes confirmeront les chiffres annoncés par les auteurs des projets.
