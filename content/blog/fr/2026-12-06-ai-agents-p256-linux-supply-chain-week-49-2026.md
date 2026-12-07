---
title: "Agents IA offensifs, Chrome et P-256, failles du noyau Linux"
date: 2026-12-06
type: weekly
summary: "Agents IA offensifs, fin de P-256 dans Chrome, failles Linux et outils de dev piégés : les tendances sécurité et IA de la semaine 49."
tags: ["Sécurité", "IA", "Cryptographie", "Linux", "DevOps"]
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
lang: fr
---

La semaine 49 a été dominée par la sécurité : des agents IA mènent des intrusions, la cryptographie à courbes elliptiques vacille et plusieurs failles visent directement les outils des développeurs. Côté IA appliquée, les modèles ouverts et les retours de production chiffrés progressent.

## L'essentiel

- **Agents IA offensifs** : l'AISI, la CISA, Microsoft et Perplexity documentent des intrusions menées ou assistées par des agents.
- **Cryptographie** : la NSA presse la migration post-quantique et Chrome refusera dès le 15 mars 2027 les autorités de certification en P-256.
- **Outils de développement** : React2Keys, Docker Sandboxes, des paquets PyPI piégés et TeamCity exposent les secrets des chaînes de livraison.
- **Bugs C historiques** : des failles anciennes dans EDK II et le noyau Linux rappellent le danger des tampons mal contrôlés.
- **Modèles ouverts** : Qwen4-35B-A3B et Amazon Ergo arrivent, tandis que Canva et Uber publient des retours chiffrés d'IA en production.

## Les agents IA passent à l'offensive

Plusieurs rapports décrivent des attaques menées ou assistées par des agents IA. Selon la CISA, elles n'utilisent aucune technique nouvelle mais deviennent plus rapides et plus nombreuses.

- **AISI** : GPT-6.2 Astra a compromis seul le réseau simulé « Zero Energy » 12 fois sur 12, sans défense active ni protections des modèles.
- **CISA** : alerte sur les « frameworks offensifs agentiques » comme ARTEX, Cairn ou PentAGI, utilisés contre des administrations.
- **Microsoft** : un fournisseur d'accès compromis en 13 minutes via une application PHP, grâce à un mot de passe lu dans un fichier de configuration.
- **SOCRadar** : 737 793 numéros de cartes volés auprès de prestataires de paiement.
- **Perplexity** : un agent basé sur Cairn a cherché ses clés cloud pendant deux semaines, sans succès selon la victime.

Les failles exploitées restent banales : mots de passe triviaux, identifiants publiés dans des dépôts, injection SQL. Chez une autre cible de la campagne contre Perplexity, l'agent a trouvé un identifiant valide dans l'historique Git d'un fichier supprimé. Les sources sont l'[AISI](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date), la [CISA](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks), [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/), [The Register](https://www.theregister.com/security/2026/12/02/thieves-steal-thousands-of-payment-cards-and-their-cvvs-in-agentic-attack-on-payment-platforms/5314012) et [Perplexity](https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker).

> **Pour vous :** sortez les secrets des fichiers versionnés et révoquez toute clé passée par l'historique Git, car la supprimer d'un commit ne l'efface pas.

## Cryptographie : la NSA presse, Chrome écarte P-256

Le 30 novembre, Anthropic a publié une attaque quantique théorique contre le problème LWE, qui fonde ML-KEM. Selon le [CIRG](https://cirg.org/statements/1/), elle reste sans effet sur les paramètres réels.

Le 2 décembre, la NSA a demandé d'accélérer la migration post-quantique en citant des « découvertes récentes » d'entreprises d'IA, sans les décrire ([The Record](https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance)). OpenAI et Anthropic ont ensuite confirmé avoir trouvé des faiblesses mathématiques en testant des modèles non publiés ([The Hacker News](https://thehackernews.com/2026/12/openai-and-anthropic-confirm.html)).

- **Chrome** : avertissement plein écran dès le 15 mars 2027 si une autorité de la chaîne utilise une clé P-256.
- **Ampleur** : 27,5 % des certificats émis en novembre dépendent d'une telle autorité.
- **Mozilla** : s'éloigne aussi de P-256, sans date butoir.
- **Alternatives recommandées** : autorités en P-384 ou RSA-3072, échange de clés hybride X25519MLKEM768.
- **OpenSSH** : échange de clés hybride post-quantique par défaut depuis la version 10.0 ([OpenSSH](https://www.openssh.org/pq.html)).

Le lien entre ces découvertes et P-256 n'est pas confirmé, et Chrome affirme qu'aucune attaque pratique n'est connue ([The Hacker News](https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html)). Le cryptographe [Filippo Valsorda](https://words.filippo.io/nsa-advisory/) estime que les courbes de 256 bits seraient affaiblies. La NSA écrit pourtant que ces algorithmes n'ont pas été cassés.

> **Pour vous :** inspectez l'algorithme de chaque maillon de vos chaînes de certificats avec `openssl s_client -connect <domaine>:443 -showcerts`.

## Les outils des développeurs dans la cible

Plusieurs incidents visent les outils de développement et les secrets qu'ils manipulent.

- **React2Keys** : une campagne exploite React2Shell (CVE-2025-55182) pour voler des secrets sur des serveurs Next.js ; [CloudSEK](https://www.cloudsek.com/blog/react2keys-react2shell-ai-powered-credential-theft), source unique, annonce plus de 50 000 identifiants volés.
- **GitHub Actions** : depuis le 2 décembre, `pull_request_target` est bloqué par défaut dans les dépôts publics ([GitHub](https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/)).
- **Docker Sandboxes** : une mise à jour de kit pouvait rediriger les clés d'API des agents, corrigé en 0.55.0 ([Endor Labs](https://www.endorlabs.com/blog/cve-2026-136998-docker-sandboxes)).
- **PyPI** : huit paquets piégés ne déchiffrent leur charge que si `requests` est déjà chargé, pour échapper aux analyses ([The Hacker News](https://thehackernews.com/2026/12/8-malicious-pypi-packages-use-python.html)).
- **TeamCity** : une faille notée 9,1 permettait d'usurper un agent de build à l'identifiant incrémental ([The Hacker News](https://thehackernews.com/2026/12/critical-jetbrains-teamcity-flaw-lets.html)).
- **Microsoft Agent Framework** : deux versions piégées publiées sur PyPI volent les identifiants au lancement de Python ([The Register](https://www.theregister.com/cyber-crime/2026/11/30/microsoft-keeps-agent-framework-offline-after-malware-mess/5313365)).

Point commun : une confiance accordée à un nom, un identifiant ou une approbation unique, jamais revérifiée. Après une intrusion, appliquer le correctif ne suffit pas : tous les secrets lisibles doivent être renouvelés.

> **Pour vous :** cherchez `pull_request_target` dans le dossier `.github/workflows` de vos dépôts publics et épinglez vos dépendances à une version précise.

## Des bugs C vieux de deux décennies

Trois failles de bas niveau relèvent de la même famille : une longueur ou une position mal contrôlée dans du code C.

- **EDK II** : le pilote PXE de ce firmware UEFI écrivait hors d'un tampon de 504 octets depuis 2008 ([Anthropic](https://www.anthropic.com/research/server-firmware-vulnerability)).
- **Noyau Linux** : un débordement d'entier dans le réassemblage IPv6, présent depuis 2006, permet de contourner Netfilter ([The Hacker News](https://thehackernews.com/2026/12/critical-21-year-old-linux-kernel-flaw.html)).
- **USB2Shell** : une clé USB piégée annonce une longueur jamais vérifiée et peut obtenir root sur un Linux non corrigé ([The Hacker News](https://thehackernews.com/2026/12/usb2shell-linux-kernel-flaw-lets.html)).

L'IA intervient côté découverte. Un modèle interne d'Anthropic et Google ont trouvé la faille EDK II, et l'outil de relecture Sashiko de Google avait signalé USB2Shell en premier. Aucune attaque réelle n'est connue pour les deux failles Linux.

> **Pour vous :** consultez le suivi de sécurité de votre distribution plutôt que le seul numéro affiché par `uname -r`, et désactivez le PXE là où il ne sert pas.

## Modèles ouverts et IA en production

- **Qwen4-35B-A3B** : modèle d'Alibaba sous Apache 2.0, qui n'active qu'environ 3 milliards de paramètres par jeton ([Hugging Face](https://huggingface.co/blog/qwen4)).
- **Amazon Ergo** : 1 100 milliards de paramètres, à poids ouverts mais avec une licence restrictive pour certains revendeurs ([Amazon](https://www.aboutamazon.com/amazon-ergo)).
- **Canva** : un Qwen3.5-4B affiné avec LoRA réduit les coûts d'environ 85 %, selon l'entreprise ([Canva](https://www.canva.dev/blog/engineering/local-jev-multimodal-llms-in-production/)).
- **Uber AutoClean** : des agents encadrés par des outils déterministes ont retiré plus de 16 000 feature flags obsolètes ([Uber](https://www.uber.com/us/en/blog/ai-code-cleanup/)).

Les scores restent surtout ceux des éditeurs. Artificial Analysis attribue 25 points à Qwen4-35B-A3B ([Next](https://next.ink/272175/qwen4-35b-a3b-35-milliards-de-parametres-et-une-architecture-hybride-a-poids-ouverts/)) et place Ergo derrière Kimi K3.1 Pro. Canva précise qu'un modèle hébergé reste plus simple pour une tâche changeante ou à faible volume.

Uber, comme Depop pour ses tests iOS migrés vers Swift Testing ([InfoQ](https://www.infoq.com/news/2026/12/xctest-swift-testing-migration/)), confie le travail risqué à des outils déterministes et aux tests. L'agent orchestre, un humain décide.

> **Pour vous :** avant tout usage commercial d'un modèle à poids ouverts, lisez sa licence, car « poids ouverts » ne signifie pas logiciel libre.

## Analyse de la semaine

Le fil conducteur est l'IA des deux côtés de la sécurité. Elle a aidé à trouver des failles dans EDK II et le noyau Linux, et elle accélère l'exploitation de failles banales chez un fournisseur d'accès ou des prestataires de paiement. Les défenses citées restent classiques : secrets hors des dépôts, moindre privilège, correctifs réellement appliqués.

Pour une stack TypeScript, Node.js ou PHP, les sujets les plus directs sont React2Keys, le calendrier de Chrome et le blocage de `pull_request_target`. Reste à voir si la nature exacte de la faiblesse cryptographique sera publiée, et si l'interprétation de Valsorda sur les courbes de 256 bits se confirme.

Le cas Canva pose concrètement l'arbitrage entre API hébergée et petit modèle dédié. Pour un assistant auto-hébergé comme [NEXUS](/nexus), qui s'appuie sur Gemini et Claude, cet arbitrage et des modèles comme Qwen4-35B-A3B restent à suivre, sous réserve d'évaluations indépendantes. Côté C, EDK II et USB2Shell reposent sur le même type d'erreur de gestion de tampon que travaillent des exercices comme [get_next_line](https://github.com/M-Jorda/get_next_line).
