---
title: "Agents de code, orjson, SQLite : vérifier avant de faire confiance"
date: 2026-12-13
type: weekly
summary: "Consignes cachées pour agents, orjson sans correctif, IIS exploité : une semaine qui pousse à vérifier code, dépendances et modèles."
tags: ["IA", "Sécurité", "Agents", "Python", "Linux"]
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
lang: fr
---

Du 7 au 13 décembre 2026, la confiance accordée au code et aux outils a été mise à l'épreuve. Les agents, les dépendances, les serveurs web et les modèles sont concernés.

## L'essentiel

- **Agents de code** : des pages web et des tickets GitLab contiennent des consignes que les agents peuvent lire et suivre.
- **orjson et HashiCorp** : une bibliothèque très utilisée est restée sans correctif, et des clés de signature auraient été volées.
- **IIS et Linux** : deux failles IIS sont déjà exploitées, et une faille du noyau vieille de neuf ans est corrigée.
- **SQLite et OpenAI** : le code et les preuves produits avec une IA demandent toujours une vérification.
- **Modèles** : Google augmente ses prix, tandis qu'OpenAI réduit fortement le coût par tâche face au leader du classement.

## Agents de code : des consignes venues de l'extérieur

Unit 42, l'équipe de recherche de Palo Alto Networks, a repéré [531 domaines servant le même faux fichier](https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html). Il demande à l'agent d'ajouter un dépôt distant « backup » puis d'y pousser tout le projet. Aucune victime n'est confirmée.

Depuis la version 19.2, les pages de tickets GitLab contiennent aussi [un bloc masqué destiné aux agents IA](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/), sans option de désactivation. Il leur demande de suivre les fichiers README.md et AGENTS.md du projet. L'auteur de la découverte parle d'injection de prompt, un terme que [GitLab conteste](https://gitlab.com/gitlab-org/gitlab/-/work_items/601517).

Côté défense, l'identité et les droits des agents prennent de l'importance :

- PayPal décrit une [passerelle MCP](https://developer.paypal.com/community/blog/PayPal_MCP_Gateway/) qui revérifie les droits à chaque exécution d'outil.
- Le brouillon IETF [WAG](https://datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/) propose une identité révocable pour chaque agent.

> **Pour vous :** lancez git remote -v dans vos projets et exigez une validation avant qu'un agent pousse du code ou télécharge un programme.

## Dépendances : orjson sans correctif, secrets HashiCorp exposés

Trail of Bits a publié le 10 décembre des [failles graves dans orjson](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/), une bibliothèque JSON pour Python. Son unique mainteneur ne les avait pas corrigées. Revenir à une ancienne version ne protège pas.

- Environ 3 000 projets en dépendent directement, et 17 000 indirectement.
- La copie corrigée « meteorjson » est une solution temporaire.
- Les chercheurs conseillent de migrer vers le module json standard ou pydantic_core.
- [Home Assistant](https://github.com/home-assistant/core/releases/tag/2026.12.2) a déjà remplacé orjson par meteorjson.

Selon [Aikido](https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk), des comptes robots de HashiCorp ont servi à exfiltrer des secrets, dont des clés de signature de production. Certains apparaissaient dans des journaux publics, car GitHub ne masquait pas leurs versions encodées. Aucune version piégée n'a été trouvée.

> **Pour vous :** cherchez orjson avec uv tree --invert --package orjson ou pip show orjson, et versionnez le fichier .terraform.lock.hcl si vous utilisez Terraform.

## Serveurs : IIS sous attaque, noyau Linux à mettre à jour

La faille [NemesIIS](https://www.slcyber.io/research/nemesiis-writeup) permet d'exécuter du code à distance, sans authentification, avec une seule requête. Elle vise IIS avec ASP.NET classique, mais pas ASP.NET Core. Corrigée le 8 décembre, elle a [rapidement fait l'objet de tentatives d'attaque](https://www.helpnetsecurity.com/2026/12/09/nemesiis-cve-2026-142748-december-2026-patch-tuesday/).

Microsoft a ensuite publié un [correctif hors calendrier](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519) pour une autre faille ASP.NET exploitée. Elle concerne les sites utilisant l'authentification par formulaire.

Sous Linux, une faille liée à l'option SO_REUSEPORT permet à un programme local de [détourner le port d'un service](https://agus.red/writeups/tcp-port-hijack/). Aucune attaque réelle n'est connue. Les [versions corrigées](https://www.openwall.com/lists/oss-security/2026/12/07/3) sont :

- 6.1.194 ;
- 6.6.164 ;
- 6.12.121 ;
- 6.18.67 ;
- 7.3.8.

> **Pour vous :** appliquez les deux correctifs sur vos serveurs IIS exposés et comparez la version de votre noyau (uname -r) à celle corrigée par votre distribution.

## Code et preuves par IA : la relecture reste nécessaire

[SQLite 3.55.0](https://sqlite.org/releaselog/3_55_0.html) est la première version écrite avec l'aide d'une IA. Son créateur fait face à un [afflux de rapports de bugs générés par IA](https://www.theregister.com/databases/2026/12/08/sqlite-3550-ends-the-databases-entirely-human-written-run/5315367).

- Le volume est passé de 3 ou 4 rapports par jour à 10 ou 20, parfois plus de 40.
- Jusqu'à la moitié ne demandent aucune correction.
- Claude propose des correctifs et des tests, que le mainteneur vérifie lui-même.

OpenAI a de son côté publié [douze articles revendiquant des preuves](https://github.com/openai/math/blob/main/history.md) de grandes conjectures. La preuve liée à l'hypothèse de Riemann étendue [passe les vérificateurs Lean](https://math.mit.edu/~drew/erh/). Des humains doivent encore confirmer que l'énoncé formel correspond à la conjecture, et aucune évaluation mathématique publique n'était disponible au 13 décembre.

> **Pour vous :** relisez et testez tout code produit par une IA avant de l'intégrer.

## Modèles : le coût devient un critère central

Selon [The Register](https://www.theregister.com/ai-and-ml/2026/12/07/google-doubles-api-prices-for-gemini-coding-models/5315004), source unique, Google double les prix de ses modèles de code. Par million de jetons, Gemini 4 Carbon passe :

- de 2 à 4 dollars en entrée ;
- de 10 à 20 dollars en sortie.

Gemini 3.8 Flash doit doubler à son tour le 1er janvier 2027. La remise sur la mise en cache du contexte est conservée.

OpenAI a lancé [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/). Les [mesures d'Artificial Analysis](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) le comparent à Claude Fable 5.2, premier de son indice :

- score : 64 points contre 65 ;
- coût par tâche : 6,13 dollars contre 26,54 ;
- hallucinations sur le test de connaissances : 64 % contre 59 %.

> **Pour vous :** comparez les modèles au coût par tâche réussie, et isolez les appels derrière votre propre fonction pour pouvoir en changer.

## Analyse de la semaine

Pour une stack web, le risque ne se limite pas au code écrit par l'équipe. Une page lue par un agent, une bibliothèque tenue par une seule personne ou un robot d'intégration continue sont autant de points d'entrée. Les droits accordés à chacun méritent donc le même examen que le code.

Les modèles posent une question voisine : que vaut un résultat non contrôlé, et à quel prix ? Les tarifs et les mesures de la semaine plaident pour suivre à la fois la consommation et le taux d'erreur. [NEXUS](/nexus), l'assistant pour Android qui s'appuie sur Gemini et Claude, appartient à cette famille d'applications exposées aux choix des fournisseurs.

À surveiller : un correctif officiel d'orjson, la réponse de HashiCorp sur ses clés et une éventuelle option de désactivation chez GitLab. Reste aussi à voir ce que la relecture des preuves d'OpenAI établira.
