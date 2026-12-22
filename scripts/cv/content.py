# Contenu des CV (une entrée par langue). Aucun numéro de téléphone : ces PDF sont publics.
CV = {
 "EN": {
  "title": "Junior AI Engineer", "place": "Málaga, Spain", "avail": "Available January 2027",
  "h": ["Profile", "AI Skills", "AI Projects", "Experience", "Technical Stack", "Education & Award", "Languages"],
  "profile": "Junior AI engineer focused on making LLM features reliable: grounding outputs in real data, verifying every fact a model cites, testing against prompt injection and comparing local and cloud models. I design AI features, direct AI coding agents and test what they produce. École 42 student (C/C++, Unix).",
  "skills": [("Reliability & evaluation:", "grounding, structured outputs, fact verification against a database, retry-then-reject, LLM-as-judge, prompt-injection tests"),
             ("Models & tooling:", "Ollama, Claude and Gemini APIs, self-hosted Whisper, multi-agent Claude Code workflows, MCP server configuration, BMAD Method")],
  "projects": [
   ("Sentinel — Verified AI incident briefings", "Dec 2026", "github.com/M-Jorda/sentinel", [
     "An LLM writes incident briefings from attacks detected in server logs; every IP, ID and count it cites is checked against the database, otherwise retried once, then rejected.",
     "Prompt-injection payloads in log fields are part of the tests; a benchmark compares local models (Ollama) on invented facts and injection resistance, scored by an LLM judge.",
     "Built with Claude Code; my role: design, test scenarios and checking results."]),
   ("NEXUS — Self-hosted AI assistant (Android, alpha)", "Jun 2026 – present", "", [
     "LLM sorts voice notes into tasks; photo meal recognition; coaching with JSON outputs and health guardrails.",
     "Fixed a grounding bug: offline notes dated on server arrival made the model schedule “tomorrow” a day late.",
     "Multi-agent workflow (Opus review, Sonnet implementation, Haiku build): 4 features in one session, 826/827 API tests passing at the time (the suite now has 1,094); estimated 27–53% fewer tokens than a single-agent run (simulated)."])],
  "job": ("Linguistic QA Tester — Localsoft, Málaga", "Jan 2025 – present", "1,000+ hours of QA on 15+ localisation projects; coordinated 5–6 testers."),
  "stack": [("Proficient:", "C, C++, Git, Linux command line"), ("Working knowledge:", "Java, JavaScript, HTML/CSS, PHP/Symfony, MySQL"),
            ("Beginner, used in my AI projects:", "Python, Django, PostgreSQL, Redis, Docker Compose")],
  "edu": [("École 42 Málaga", "Common Core, advanced stage (2024 – present)"), ("ENI Informatique", "Web & Mobile Development Diploma (2023 – 2024)"),
          ("1st Prize, NASA Space Apps Challenge Málaga 2025", "Re-Fresh Earth, team of four")],
  "lang": "French (native) · English (fluent) · Spanish (intermediate)",
 },
 "FR": {
  "title": "Ingénieur IA junior", "place": "Málaga, Espagne", "avail": "Disponible en janvier 2027",
  "h": ["Profil", "Compétences IA", "Projets IA", "Expérience", "Stack technique", "Formation & distinction", "Langues"],
  "profile": "Ingénieur IA junior, je me concentre sur la fiabilité des fonctionnalités à base de LLM : ancrer les réponses dans des données réelles, vérifier chaque fait cité par un modèle, tester la résistance à l’injection de prompt et comparer modèles locaux et cloud. Je conçois des fonctionnalités IA, je pilote des agents de code et je teste ce qu’ils produisent. Étudiant à l’École 42 (C/C++, Unix).",
  "skills": [("Fiabilité et évaluation :", "ancrage (grounding), sorties structurées, vérification des faits en base, nouvel essai puis rejet, LLM juge, tests d’injection de prompt"),
             ("Modèles et outils :", "Ollama, API Claude et Gemini, Whisper auto-hébergé, workflows multi-agents avec Claude Code, configuration de serveurs MCP, méthode BMAD")],
  "projects": [
   ("Sentinel — Rapports d’incident IA vérifiés", "Déc. 2026", "github.com/M-Jorda/sentinel", [
     "Un LLM rédige des rapports sur les attaques détectées dans des logs serveur ; chaque IP, identifiant et décompte cité est vérifié en base, sinon un nouvel essai, puis rejet.",
     "Les tests incluent des injections de prompt dans les champs des logs ; un benchmark compare des modèles locaux (Ollama) sur les faits inventés et la résistance à l’injection, noté par un LLM juge.",
     "Construit avec Claude Code ; mon rôle : conception, scénarios de test et contrôle des résultats."]),
   ("NEXUS — Assistant IA auto-hébergé (Android, alpha)", "Juin 2026 – présent", "", [
     "Un LLM transforme les notes vocales en tâches ; reconnaissance de repas sur photo ; coaching avec sorties JSON et garde-fous santé.",
     "Correction d’un bug d’ancrage : les notes hors ligne, datées à leur arrivée au serveur, faisaient planifier «\u00a0demain\u00a0» avec un jour de retard.",
     "Workflow multi-agents (revue Opus, implémentation Sonnet, build Haiku) : 4 fonctionnalités en une session, 826/827 tests d’API réussis à ce moment-là (la suite en compte 1 094 aujourd’hui) ; environ 27 à 53 % de tokens en moins qu’avec un seul agent (estimation simulée)."])],
  "job": ("Testeur linguistique (LQA) — Localsoft, Málaga", "Janv. 2025 – présent", "Plus de 1 000 heures de QA sur plus de 15 projets de localisation ; coordination de 5 à 6 testeurs."),
  "stack": [("Maîtrise :", "C, C++, Git, ligne de commande Linux"), ("Connaissances pratiques :", "Java, JavaScript, HTML/CSS, PHP/Symfony, MySQL"),
            ("Débutant, utilisé dans mes projets IA :", "Python, Django, PostgreSQL, Redis, Docker Compose")],
  "edu": [("École 42 Málaga", "Tronc commun, stade avancé (2024 – présent)"), ("ENI Informatique", "Diplôme de développeur web et mobile (2023 – 2024)"),
          ("1er prix, NASA Space Apps Challenge Málaga 2025", "Re-Fresh Earth, équipe de quatre")],
  "lang": "Français (natif) · Anglais (courant) · Espagnol (intermédiaire)",
 },
 "ES": {
  "title": "Ingeniero de IA junior", "place": "Málaga, España", "avail": "Disponible en enero de 2027",
  "h": ["Perfil", "Competencias en IA", "Proyectos de IA", "Experiencia", "Stack técnico", "Formación y premio", "Idiomas"],
  "profile": "Ingeniero de IA junior centrado en la fiabilidad de las funciones basadas en LLM: anclar las respuestas en datos reales, verificar cada dato que cita un modelo, probar la resistencia a la inyección de prompts y comparar modelos locales y en la nube. Diseño funciones de IA, dirijo agentes de programación y pruebo lo que producen. Estudiante de la Escuela 42 (C/C++, Unix).",
  "skills": [("Fiabilidad y evaluación:", "anclaje (grounding), salidas estructuradas, verificación de datos contra la base, reintento y rechazo, LLM como juez, pruebas de inyección de prompts"),
             ("Modelos y herramientas:", "Ollama, APIs de Claude y Gemini, Whisper autoalojado, flujos multiagente con Claude Code, configuración de servidores MCP, método BMAD")],
  "projects": [
   ("Sentinel — Informes de incidentes verificados", "Dic. 2026", "github.com/M-Jorda/sentinel", [
     "Un LLM redacta informes sobre los ataques detectados en logs de servidor; cada IP, identificador y recuento citado se comprueba en la base de datos; si falla, un reintento y después rechazo.",
     "Las pruebas incluyen inyecciones de prompt en los campos de los logs; un benchmark compara modelos locales (Ollama) en datos inventados y resistencia a la inyección, puntuado por un LLM juez.",
     "Desarrollado con Claude Code; mi papel: diseño, escenarios de prueba y comprobación de resultados."]),
   ("NEXUS — Asistente de IA autoalojado (Android, alfa)", "Jun. 2026 – actualidad", "", [
     "Un LLM convierte las notas de voz en tareas; reconocimiento de comidas por foto; coaching con salidas JSON y límites de seguridad en salud.",
     "Corregido un fallo de anclaje: las notas sin conexión, fechadas al llegar al servidor, hacían que el modelo programara «mañana» con un día de retraso.",
     "Flujo multiagente (revisión Opus, implementación Sonnet, build Haiku): 4 funciones en una sesión, 826/827 pruebas de API superadas en ese momento (la suite tiene hoy 1094); entre un 27 y un 53 % menos de tokens que con un solo agente (estimación simulada)."])],
  "job": ("Tester lingüístico (LQA) — Localsoft, Málaga", "Ene. 2025 – actualidad", "Más de 1.000 horas de QA en más de 15 proyectos de localización; coordinación de 5 a 6 testers."),
  "stack": [("Dominio:", "C, C++, Git, línea de comandos de Linux"), ("Conocimientos prácticos:", "Java, JavaScript, HTML/CSS, PHP/Symfony, MySQL"),
            ("Principiante, usado en mis proyectos de IA:", "Python, Django, PostgreSQL, Redis, Docker Compose")],
  "edu": [("Escuela 42 Málaga", "Tronco común, fase avanzada (2024 – actualidad)"), ("ENI Informatique", "Diploma de desarrollo web y móvil (2023 – 2024)"),
          ("1.er premio, NASA Space Apps Challenge Málaga 2025", "Re-Fresh Earth, equipo de cuatro")],
  "lang": "Francés (nativo) · Inglés (fluido) · Español (intermedio)",
 },
}
