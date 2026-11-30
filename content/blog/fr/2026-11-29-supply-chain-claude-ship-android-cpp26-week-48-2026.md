---
title: "Hex.pm, Claude Ship et Android : la chaîne des développeurs exposée"
date: 2026-11-29
type: weekly
summary: "Registres et CI piégés, agents de code qui approuvent des PR, vérification Android en 2027, C++26 terminé : le récap de la semaine 48."
tags: ["Sécurité", "IA", "Android", "C++", "Rust"]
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
lang: fr
---

La semaine 48 a placé l'outillage des développeurs au centre de l'actualité : registres, CI et dépôts Git ont servi de porte d'entrée. En parallèle, les agents de code gagnent du terrain, Android durcit sa distribution et C++26 est de nouveau terminé.

## L'essentiel

- **Hex.pm, 1Password, Todoist et SAP** : un registre de paquets et des accès à la gestion du code ont servi de point d'entrée à plusieurs intrusions.
- **Faux tests d'embauche** : des paquets NuGet piégés et des dépôts GitHub réécrits par PolinRider visent les développeurs qui exécutent du code inconnu.
- **Claude Ship** : Anthropic propose de confier à un agent la relecture, la correction et parfois l'approbation de pull requests.
- **Android** : la vérification des développeurs devient mondiale dès janvier 2027, y compris pour les applis installées hors Play Store.
- **C++26 et Rust** : la norme C++26 est de nouveau terminée, et systemd intègre son premier composant écrit en Rust.

## L'outillage des développeurs devient la cible

Le 23 novembre, le registre d'Elixir et d'Erlang a subi une exécution de code à distance notée 10 sur 10. Un contrôle de sécurité avait été retiré de son décodeur en 2016. Aucun paquet modifié n'a été trouvé, mais les lectures de la base n'étaient pas journalisées ([rapport de Hex.pm](https://hex.pm/blog/security-incident-on-hexpm)).

Les autres incidents de la semaine passent par l'accès au code et à l'automatisation :

- **1Password** : un jeton GitHub volé a ouvert la CI/CD et des données administratives de clients ; les coffres chiffrés n'ont pas été touchés ([1Password](https://1password.com/blog/update-on-nov-2026-security-incident)) ;
- **Todoist** : un identifiant lié à la gestion du code a exposé des données d'environ 6 % des utilisateurs ([TechCrunch](https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/)) ;
- **SAP** : activités suspectes dans son environnement GitHub, clés de signature remplacées et automatisations CI/CD suspendues ([SecurityWeek](https://www.securityweek.com/sap-confirms-cyberattack-source-code-reportedly-compromised/)).

Les candidats à l'embauche sont aussi visés. Selon [Socket](https://socket.dev/blog/malicious-nuget-packages-fake-job-assessments), 13 paquets NuGet cachés dans un faux exercice de recrutement infectaient la machine dès la compilation, via des fichiers MSBuild `.targets`. PolinRider réécrit l'historique de dépôts GitHub pour y glisser un chargeur Python, souvent dans `conftest.py`, que pytest exécute automatiquement.

Le nombre de dépôts touchés par PolinRider reste incertain :

- au moins 7 609 dépôts selon Apiiro, cité par [The Hacker News](https://thehackernews.com/2026/11/north-korea-linked-polinrider-poisons.html) ;
- 375 dépôts publics selon [SafeDep](https://safedep.io/blog/polinrider-python-loader-ethereum-calldata).

> **Pour vous :** ouvrez tout test technique envoyé par un recruteur dans une machine virtuelle jetable, après avoir lu `conftest.py`, les fichiers `.targets` et la configuration de build.

## Les agents de code, entre délégation et nouvelle surface d'attaque

Anthropic a lancé [Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) le 23 novembre. L'offre est réservée à GitHub et aux abonnements Team et Enterprise. Elle comprend trois briques :

- **Code Review**, disponible : relit les demandes de fusion ;
- **PR Steward**, en bêta : corrige tests en échec, conflits et remarques, sans rien fusionner ;
- **Claude Approvals**, en bêta : applique une politique d'approbation écrite en langage courant.

Les gains annoncés par Anthropic pour son équipe Claude Code ne sont pas vérifiés de façon indépendante. Le Kotlin Benchmark 2.0 de JetBrains apporte un contrepoint, avec des chiffres rapportés par la seule [The Register](https://www.theregister.com/devops/2026/11/25/jetbrains-finds-agents-may-cheat-with-open-source/5311999) :

- Fable 5.1 via Claude Code : 86,2 % sur du code public ;
- le même : 44,4 % sur du code inédit ;
- meilleur score sur code inédit : 60 %, pour Gemini 3.8 Flash.

Les agents ouvrent aussi des failles. Chez Together AI, un agent de code a commité une clé d'accès à des échantillons de prompts de clients ([rapport d'incident](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026)). Côté attaque, Microsoft décrit [ARTEX](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/), où des agents mènent seuls des intrusions, et [Malspark](https://malspark.com/blog/malicious-gguf-models-hugging-face/) signale cinq modèles GGUF dont le gabarit de chat poussait à exécuter des commandes, sans confirmation indépendante.

> **Pour vous :** si vous testez Claude Approvals, démarrez en mode observation et soumettez les commits d'agents aux mêmes contrôles de secrets que ceux des humains.

## Android encadre sa distribution

Google étend la [vérification des développeurs](https://developer.android.com/developer-verification) au monde entier à partir de janvier 2027. Elle relie la clé de signature d'une appli à une identité contrôlée par Google, y compris hors Play Store. Selon [Digital Trends](https://www.digitaltrends.com/phones/google-to-make-sideloading-harder-android-developer-checks-january/), autoriser une appli non vérifiée passera par un parcours « avancé » avec 24 heures d'attente, l'installation par ADB restant inchangée.

Google Play ajoute une seconde échéance, liée au [statut de professionnel](https://support.google.com/googleplay/android-developer/answer/17594752?hl=en) en Europe et au Royaume-Uni :

- inscription à la vérification conseillée avant le 1er mars 2027 ;
- déclaration du statut pour les comptes existants avant le 1er février 2027 ;
- à partir du 1er mars 2027 : adresse et téléphone publics pour les comptes personnels déclarés professionnels.

> **Pour vous :** si vous distribuez une appli Android, inscrivez-vous sur l'Android Developer Console et tranchez la question du statut professionnel avant le 1er février 2027.

## C++26 terminé, Rust entre dans systemd

C++26 est de nouveau terminé, après le premier vote des pays non unanime de l'histoire du langage. Cinq pays s'opposaient aux contrats, que le comité a maintenus en ajoutant une option « toujours vérifié » ([compte rendu de Herb Sutter](https://herbsutter.com/2026/11/21/c26-is-done-again-trip-report-november-2026-iso-c-standards-meeting-buzios-brazil/)). La norme apporte aussi la réflexion et `std::execution`.

Résultat du vote du comité réuni à Búzios :

- 111 voix pour ;
- 9 contre et 8 abstentions.

Un second vote des pays doit suivre, sans date de publication précise.

La version candidate systemd 263-rc1 intègre `systemd-keyring-setup`, son premier composant Rust ([notes de version](https://github.com/systemd/systemd/releases/tag/v263-rc1)). Rust y reste optionnel, compilé via Meson et réservé aux programmes périphériques : les bibliothèques centrales restent en C ([Linuxiac](https://linuxiac.com/systemd-officially-adds-rust-support-for-new-components/)).

> **Pour vous :** compilez avec `-std=c++26` et consultez [cppreference.com](http://cppreference.com/) pour savoir quelles nouveautés votre compilateur gère déjà.

## Analyse de la semaine

Le fil commun de la semaine est ce que les outils exécutent à la place du développeur : une étape MSBuild, un `conftest.py`, un gabarit de modèle, un commit d'agent. Ces mécanismes ne sont pas propres à Elixir ou à .NET, puisque npm repose lui aussi sur un registre central. Pour une stack TypeScript et Node.js, la configuration d'un projet mérite donc autant de relecture que son code.

Côté agents, l'écart entre les chiffres d'Anthropic et ceux de JetBrains renvoie à une question de mesure. Le [guide de Hugging Face](https://huggingface.co/blog/agentic-evals) rappelle que 98 % des scores publiés ne sont annoncés que par une seule partie. Reste à voir si les gains de Claude Ship se confirment sur des bases de code privées, là où les agents ont été les moins performants.

[NEXUS](/nexus), l'assistant Android en React Native encore en alpha, est concerné à deux titres. Le calendrier de vérification fixe un repère pour sa distribution, et son API Fastify envoie des requêtes à Gemini ou Claude. Le retrait du label de non-conservation à 125 points d'accès par [OpenRouter](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/) montre que cette garantie se vérifie plutôt qu'elle ne se suppose.
