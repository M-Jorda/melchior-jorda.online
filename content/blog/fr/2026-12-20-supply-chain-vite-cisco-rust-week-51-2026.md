---
title: "Chaîne logicielle, Cisco ASA et Rust dans systemd"
date: 2026-12-20
type: weekly
summary: "Chaîne logicielle ciblée (Vite, Redis, 1Password), faille Cisco ASA exploitée et Rust dans systemd : la semaine 51 en bref."
tags: ["Sécurité", "Supply chain", "Rust", "Linux", "IA"]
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
lang: fr
---

La semaine 51 est marquée par des attaques contre les outils des développeurs et par plusieurs failles critiques dans le noyau, le runtime et les pare-feu. Rust s'installe en parallèle dans des composants système.

## L'essentiel

- **Outils de développement** : Vite, AI-Hulud, Zotero MCP, Redis et 1Password ont été visés par des attaques passant par des serveurs exposés, des jetons ou des comptes de mainteneur volés.
- **Cisco ASA et FTD** : la faille CVE-2026-131524, notée 10 sur 10, est exploitée et n'a aucun contournement.
- **Noyau Linux et Node.js 26** : Dirty Wrap, une faille TCP et un bug de JSON.parse demandent des mises à jour et des redémarrages.
- **Rust** : systemd 263 accueille son premier composant Rust, et Bcachefs est désormais écrit en Rust.
- **IA et sécurité** : l'INESIA mesure des agents capables mais peu fiables, et Google avance des chiffres non vérifiés pour Gemini Titanium.

## Outils de développement : jetons volés, serveurs exposés

La plupart de ces attaques détournent un accès légitime. Les attaquants volent un jeton ou un compte, puis publient du code piégé ou font afficher des secrets.

Vite est le cas le plus direct pour les développeurs web, d'après l'analyse de [Corgea](https://corgea.com/research/cve-2026-140097-vite-dev-server-virtual-module-injection-exploited-december-2026) :

- La faille CVE-2026-140097, notée 9,1 sur 10, vient de texte de la requête inséré sans échappement dans le JavaScript généré.
- Elle touche les serveurs de développement exposés avec `--host`, pas les sites produits par `vite build`.
- L'exploitation a débuté le 1er décembre, avec plus de 700 adresses IP, selon [The Hacker News](https://thehackernews.com/2026/12/hackers-exploit-critical-vite-flaw-to.html).
- La CISA l'a ajoutée à sa liste des failles exploitées le 11 décembre.
- Des correctifs existent, dont 6.4.6, 7.3.8, 8.1.7 et 8.3.7 ; les branches 4.x et 5.x n'en ont pas.

Les autres cas touchent les dépôts et les pipelines :

- **AI-Hulud** : décrit par [Air Security](https://www.air.security/blog-posts/ai-hulud) le 10 décembre, ce ver ajoute dans les dépôts des hooks Claude Code et Gemini CLI, une règle Cursor et une tâche VS Code. Environ 385 dépôts sont touchés. Révoquer un jeton peut déclencher l'effacement du dossier personnel : les chercheurs conseillent de nettoyer la machine d'abord.
- **Zotero MCP** : la version 0.18.1 piégée est passée par le système officiel de PyPI avec une attestation de provenance valide ([StepSecurity](https://www.stepsecurity.io/blog/zotero-mcp-server-pypi-compromised)). La dernière version saine est la 0.18.0. L'attestation indique où un paquet a été construit, pas que son code est sain.
- **Redis** : le 14 décembre, 27 modifications ont touché 9 dépôts publics, d'après [The Hacker News](https://thehackernews.com/2026/12/two-redis-engineers-github-accounts.html). Les workflows affichaient les secrets sous forme encodée, ce qui échappe au masquage de GitHub. Redis n'a trouvé aucune trace de paquet modifié et a remplacé sa clé de signature ([communiqué de Redis](https://redis.io/blog/security-incident-redis-development-systems-122026/)).
- **1Password** : un faux recruteur a envoyé un exercice de code piégé à un développeur, ce qui a mené au vol d'un jeton GitHub ([1Password](https://1password.com/blog/security-incident-root-cause-remediation-nov-2026)). Créer une étiquette de version n'exigeait aucune relecture, et du code non relu a tourné 24 minutes en production. Selon l'entreprise, les coffres chiffrés sont intacts.

GitHub a aussi publié le bilan de son incident de mai : environ 4 300 dépôts internes ont été copiés ([GitHub](https://blog.github.com/security/update-on-the-may-2026-github-security-incident/)).

> **Pour vous :** Relisez les dossiers `.claude/`, `.cursor/`, `.vscode/` et `.github/` d'un dépôt inconnu comme du code, et réservez `--host` à un réseau de confiance.

## Failles critiques : pare-feu, noyau et runtime

Plusieurs failles très graves ont été publiées ou exploitées dans des couches bas niveau :

- **Cisco ASA et FTD** : la CVE-2026-131524 est un dépassement de tampon dans le tas, avec le VPN SSL activé. Aucune authentification n'est requise et Cisco indique qu'il n'existe aucun contournement. Le correctif date de septembre, mais Cisco n'a appris l'exploitation qu'en novembre. [Rapid7](https://www.rapid7.com/blog/post/etr-cve-2026-131524-critical-rce-vulnerability-in-cisco-asa-and-ftd/) recommande une mise à jour d'urgence, puis la recherche de traces d'intrusion.
- **Node.js 26** : la CVE-2026-143945 (9,8 sur 10) est un use-after-free dans V8, qui touche toutes les versions jusqu'à 26.15.0. Le correctif est la 26.15.1, et un `try/catch` ne protège pas ([avis Node.js](https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability)). Les versions 22 et 24 ne sont pas concernées.
- **Dirty Wrap** : la CVE-2026-145930 permet à un utilisateur local de devenir root via kTLS, sur les noyaux 4.20 à 7.4-rc6. Un code de démonstration est public, et aucune attaque réelle n'est signalée ([The Hacker News](https://thehackernews.com/2026/12/new-linux-dirty-wrap-exploit-lets.html)). Debian 12 restait vulnérable à la publication.
- **Faille TCP** : pour la CVE-2026-98432, Project Zero montre un déclenchement sur une connexion TCP ordinaire. Désactiver MPTCP ne suffit donc pas ([Project Zero](https://projectzero.google/2026/12/linux-ip-concurrency.html)). Ni prise de contrôle ni attaque réelle n'est démontrée.
- **Dropbear** : la version 2026.95 corrige une attaque par chronométrage sur les signatures ECDSA (CVE-2026-146431), d'après le [journal des modifications](https://matt.ucc.asn.au/dropbear/CHANGES). Aucune exploitation n'est connue.

Pour Node.js, le correctif existait dans V8 depuis le 1er octobre, selon [The Hacker News](https://thehackernews.com/2026/12/critical-nodejs-26-jsonparse-flaw-could.html). Le chercheur Tyler Nighswander dit avoir trouvé la faille avec Claude et Anthropic Research.

> **Pour vous :** Mettez à jour les pare-feu ASA et FTD sans attendre, passez Node.js 26 en 26.15.1 et installez le noyau corrigé de votre distribution avant de redémarrer.

## Rust dans les couches basses

Rust avance dans des logiciels très répandus, par petites étapes :

- **systemd 263** : premier code Rust, limité au composant expérimental et optionnel systemd-keyring-setup. Il exige Rust 1.85 ou plus récent, et le cœur reste en C ([Linuxiac](https://linuxiac.com/systemd-263-released-with-its-first-rust-written-component/)).
- **Bcachefs 1.40** : environ 150 000 lignes sont passées en Rust. Les blocs `unsafe` passent de plus de 2 000 à environ 430, donc « 100 % Rust » ne veut pas dire « 100 % sûr » ([Linuxiac](https://linuxiac.com/bcachefs-is-now-an-entirely-rust-based-filesystem/)).
- **Discord Phoenix** : l'application native testée par les abonnés Nitro depuis le 10 décembre repose sur GPUI, qui n'a pas atteint la 1.0 ([Next](https://next.ink/brief-article/discord-phoenix-la-version-native-en-rust-est-en-test-chez-les-abonnes-nitro/)).
- **Application Xbox** : la préversion en Rust annonce jusqu'à 70 % de mémoire en moins, selon Microsoft. Next a mesuré 60 à 100 Mo pour la préversion. L'application actuelle en consomme 300 à 400 Mo ([Next](https://next.ink/274057/microsoft-degaine-une-preversion-en-rust-de-son-application-xbox/)).
- **SDK Rust d'Anthropic** : en bêta publique, il exige Rust 1.94.1 ou plus récent, et son interface peut changer avant la 1.0 ([GitHub](https://github.com/anthropics/anthropic-sdk-rust)).
- **Git 3.0** : Rust sera nécessaire pour compiler Git, sans date de sortie fixée ([documentation Git](https://git-scm.com/docs/BreakingChanges)).

> **Pour vous :** Si vous compilez vous-même systemd ou Git, prévoyez une chaîne Rust : le composant de systemd 263 exige Rust 1.85 ou plus récent, et Git 3.0 en aura besoin.

## IA et sécurité : des capacités réelles, des chiffres à recouper

L'INESIA, qui réunit l'ANSSI, Inria, le LNE et le PEReN, a testé des agents IA sur dix épreuves du France Cybersecurity Challenge ([rapport](https://www.sgdsn.gouv.fr/publications/evaluation-des-competences-cyber-dagents-ia-bases-sur-des-modeles-frontiere-travers)). Les résultats montrent une capacité réelle mais irrégulière :

- Claude Opus 4.8 : 67 % des épreuves réussies ;
- GLM 5.3 : 52 % ;
- Mistral Large 4 : 39 %.

Sur 60 combinaisons agent-épreuve, seules 15 réussissent à chaque essai. La moyenne passe de 53 % à 75 % avec la meilleure de plusieurs tentatives. Un CTF n'est pas une vraie intrusion, et les modèles testés ne sont pas les plus récents.

Google présente Gemini Titanium, réservé au programme Fairwind Beacon. L'entreprise annonce 140 failles jusque-là inconnues dans Chrome, un chiffre non vérifié par des tiers ([Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)).

Chez Airbus, la vice-présidente numérique Catherine Jestin compte 65 failles de priorité zéro fin août. L'année 2025 entière en comptait 10 ([The Register](https://www.theregister.com/cyber-crime/2026/12/16/airbuss-all-hands-bug-alarms-go-off-65-times-as-ai-flaw-finding-goes-into-overdrive/5316379)). Ce sont les chiffres d'une seule entreprise.

Côté open source, le mainteneur de libjpeg-turbo gèle les nouveautés jusqu'en 2028. Il affirme que le rythme des rapports de bugs générés par IA a été multiplié par au moins 10 ([discussion GitHub](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959)).

> **Pour vous :** Les épreuves en ligne du FCSC, avec des niveaux débutants, permettent de s'exercer à la sécurité.

## Analyse de la semaine

Le fil conducteur est l'accès légitime détourné. Chez Zotero MCP, l'attestation de provenance était valide malgré le code piégé. Chez Redis, le masquage de GitHub n'a pas retenu des secrets encodés. Les contrôles existants ne suffisent donc pas toujours, et la configuration des agents, des workflows et des extensions mérite la même relecture que le code.

Côté failles, l'écart entre correctif et protection réelle ressort. Cisco avait corrigé en septembre une faille dont l'exploitation n'a été connue qu'en novembre, et Debian 12 restait vulnérable à Dirty Wrap à la publication. Le projet [Miss Boat](/miss-boat/index.html), construit avec Vue.js et Vite, justifie de vérifier la version de Vite utilisée pour son serveur de développement. Rust progresse par petites étapes : un seul composant optionnel dans systemd, et GPUI sans version 1.0 chez Discord.

À surveiller : le nombre d'appareils Cisco touchés et les auteurs des attaques, qui restent inconnus. Reste aussi à voir si les notes de sécurité des prochaines versions de Chrome confirmeront les 140 failles annoncées par Google, et à quelle fréquence la course TCP se produit sur un serveur réel.
