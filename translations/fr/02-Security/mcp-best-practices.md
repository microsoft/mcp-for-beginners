# Référence rapide sur la sécurité MCP

Cette leçon porte sur la [spécification MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Référence intermédiaire. **Durée estimée:** 30 minutes, hors
configuration.

**Prérequis:** Terminez d’abord la [leçon sur la sécurité](./README.md) . Un
jeton **audience** identifie le service auquel il est destiné ; son **scope**
désigne une opération autorisée. Consultez les [termes avancés](./README.md#terms-for-the-advanced-references)
pour la terminologie OAuth et les requêtes.

## Objectifs d’apprentissage

Après avoir lu cette référence, vous serez en mesure de :

- Repérer les vérifications d’authentification, d’autorisation et de traitement des entrées pour un outil.
- Expliquer pourquoi un identifiant d’état ou un filtre de contenu n’accorde pas d’autorisation.

## Utilisation de cette référence

Pour un premier examen, concentrez-vous sur les contrôles obligatoires, la validation des entrées,
l’authentification et l’état de l’application. Les autres sections présentent des
pistes facultatives pour les déploiements plus complexes, et non une liste de produits à installer.
Par exemple, si un outil lit un fichier, vérifiez que l’appelant est autorisé à lire ce fichier
et que le chemin résolu reste dans le répertoire autorisé.

**Vérification:** Un identifiant de fichier imprévisible suffit-il à autoriser la lecture ?
Non. Vérifiez l’appelant et son accès à ce fichier précis à chaque requête.
Consultez la [référence des contrôles](./mcp-security-controls.md) pour un examen plus approfondi.

Ce guide complet présente les bonnes pratiques de sécurité essentielles pour
la mise en œuvre de systèmes Model Context Protocol (MCP) fondés sur la
**spécification MCP 2026-07-28** et les normes actuelles du secteur. Ces
pratiques répondent aux préoccupations de sécurité classiques ainsi qu’aux menaces propres à l’IA
qui caractérisent les déploiements MCP.

Utilisez la [spécification `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/),
[exigences d’autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
et les [recommandations officielles en matière de sécurité](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
comme sources des exigences du protocole.

## Modèle de requête actuel

Envoyez la version de protocole réservée, l’identité du client et ses capacités
`_meta` dans chaque requête. HTTP exige également `MCP-Protocol-Version`,
`Mcp-Method`, ainsi que `Mcp-Name` pour les opérations nommées. Utilisez `server/discover`;
il n’y a ni négociation ni session de protocole. Validez Host et Origin avant
la distribution. Utilisez `resultType` et des indications de cache privé pour les données dépendant de l’appelant.

Utilisez MRTR pour les entrées supplémentaires, réautorisez chaque nouvelle tentative et associez les données protégées
`requestState` à leur principal, à l’opération et à leur expiration. Considérez les sorties des outils et
le texte des ressources comme des données non fiables. Utilisez des arguments explicites et des identifiants
associés au principal, et non une connexion, pour l’état de l’application. Consultez la
[liste de contrôle complète du modèle de requête](./README.md#secure-the-current-request-model)
et [l’exemple d’autorisation](./samples/cimd-dcr-auth/README.md).

## Exigences de sécurité critiques

### Contrôles de sécurité obligatoires (Exigences MUST)

1. **Validation des jetons**: Les serveurs MCP **MUST NOT** accepter de jetons qui n’ont pas été explicitement émis pour le serveur MCP lui-même
2. **Vérification de l’autorisation**: Les serveurs MCP qui implémentent l’autorisation **MUST** vérifier TOUTES les requêtes entrantes
3. **Consentement de l’utilisateur**: Les serveurs proxy MCP qui utilisent des identifiants client statiques de tiers **MUST** obtenir le consentement explicite de chaque client MCP avant de transférer un flux d’autorisation
4. **Sécurité des identifiants d’état**: Les serveurs MCP **MUST NOT** considérer la possession d’un
	identifiant d’état d’application comme une authentification et **MUST** autoriser chaque
	requête qui l’utilise

## Pratiques de sécurité fondamentales

### 1. Validation et assainissement des entrées
- **Validation des entrées**: Validez les arguments des outils par rapport aux schémas et aux règles métier. Considérez le contenu récupéré comme non fiable ; la validation seule ne peut pas empêcher toutes les injections de prompt.
- **Application des schémas de paramètres**: Mettez en œuvre une validation stricte des schémas JSON pour tous les paramètres d’outils et toutes les entrées d’API
- **Filtrage du contenu**: Utilisez des outils de détection tels que Microsoft Prompt Shields et Azure Content Safety, le cas échéant ; un résultat positif ne garantit pas que le contenu est sûr
- **Assainissement des sorties**: Validez et assainissez toutes les sorties des modèles avant de les présenter aux utilisateurs ou aux systèmes en aval

### 2. Excellence de l’authentification et de l’autorisation  
- **Fournisseurs d’identité externes**: Déléguez l’authentification à des fournisseurs d’identité établis (Microsoft Entra ID, fournisseurs OAuth 2.1) plutôt que de mettre en œuvre une authentification personnalisée
- **Enregistrement des clients**: Privilégiez les documents de métadonnées d’identifiant client ou le préenregistrement ; n’utilisez l’enregistrement dynamique des clients obsolète qu’à des fins de compatibilité
- **Découverte OAuth**: Publiez les métadonnées de ressource RFC 9728 et un
  `resource_metadata` défi. Incluez RFC 8707 `resource` dans les requêtes
  d’autorisation et de jeton
- **PKCE et validation des réponses**: Utilisez S256. Validez la valeur RFC 9207 `iss`
  présente par comparaison exacte avant l’échange du jeton, même sans annonce préalable ;
  rejetez une valeur `iss` manquante lorsque la prise en charge a été annoncée
- **Identifiants associés à l’émetteur**: Associez les enregistrements et les jetons à l’émetteur ;
  effectuez un nouvel enregistrement lors du changement de serveur d’autorisation
- **Récupération des métadonnées**: Appliquez les contrôles d’identité CIMD/de validation des redirections et de SSRF
  aux adresses résolues, aux redirections, aux changements DNS, aux tailles et aux délais d’expiration
- **Autorisations précises**: Mettez en œuvre des autorisations granulaires, propres à chaque outil, conformément au principe du moindre privilège
- **Gestion du cycle de vie des jetons**: Utilisez des jetons d’accès de courte durée, avec une rotation sécurisée et une validation correcte de l’audience
- **Authentification multifacteur**: Exigez l’AMF pour les accès administratifs humains ; utilisez des identifiants non interactifs adaptés aux charges de travail des services

### 3. Protocoles de communication sécurisés
- **Sécurité de la couche transport**: Utilisez HTTPS avec une validation correcte des certificats
	pour les communications MCP HTTP à distance ; utilisez l’isolation des processus et des identifiants d’environnement
	pour les serveurs stdio locaux
- **Chiffrement de bout en bout**: Mettez en œuvre des couches de chiffrement supplémentaires pour les données très sensibles en transit et au repos
- **Gestion des certificats**: Assurez une bonne gestion du cycle de vie des certificats au moyen de processus de renouvellement automatisés
- **Application de la version du protocole**: Utilisez MCP `2026-07-28`, incluez les métadonnées de version requises
	dans chaque requête et rejetez les versions non prises en charge

### 4. Limitation avancée du débit et protection des ressources
- **Limitation du débit à plusieurs niveaux**: Mettez en œuvre une limitation du débit par utilisateur, identifiant,
  opération, outil et ressource afin de prévenir les abus
- **Limitation adaptative du débit**: Utilisez une limitation du débit fondée sur l’apprentissage automatique, qui s’adapte aux habitudes d’utilisation et aux indicateurs de menace
- **Gestion des quotas de ressources**: Définissez des limites appropriées pour les ressources de calcul, l’utilisation de la mémoire et le temps d’exécution
- **Protection contre les attaques DDoS**: Déployez des systèmes complets de protection contre les attaques DDoS et d’analyse du trafic

### 5. Journalisation et surveillance complètes
- **Journalisation d’audit structurée**: Mettez en œuvre des journaux détaillés et consultables pour toutes les opérations MCP, les exécutions d’outils et les événements de sécurité
- **Surveillance de sécurité en temps réel**: Déployez des systèmes SIEM dotés d’une détection des anomalies par l’IA pour les charges de travail MCP
- **Journalisation respectueuse de la confidentialité**: Consignez les événements de sécurité tout en respectant les exigences et réglementations en matière de confidentialité des données
- **Intégration à la réponse aux incidents**: Connectez les systèmes de journalisation aux flux de travail automatisés de réponse aux incidents

### 6. Pratiques renforcées de stockage sécurisé
- **Modules de sécurité matériels**: Utilisez un stockage de clés reposant sur un HSM (Azure Key Vault, AWS CloudHSM) pour les opérations cryptographiques critiques
- **Gestion des clés de chiffrement**: Mettez en œuvre une rotation et une ségrégation adéquates des clés de chiffrement, ainsi que des contrôles d’accès
- **Gestion des secrets**: Stockez toutes les clés API, tous les jetons et tous les identifiants dans des systèmes dédiés de gestion des secrets
- **Classification des données**: Classez les données selon leur niveau de sensibilité et appliquez les mesures de protection appropriées

### 7. Gestion avancée des jetons
- **Prévention du transfert direct de jetons**: Interdisez explicitement les schémas de transfert direct de jetons qui contournent les contrôles de sécurité
- **Validation de l’audience**: Vérifiez toujours que les revendications d’audience des jetons correspondent à l’identité du serveur MCP visé
- **Autorisation fondée sur les revendications**: Mettez en œuvre une autorisation précise fondée sur les revendications des jetons et les attributs des utilisateurs
- **Liaison des jetons**: Vérifiez que les jetons ciblent la ressource MCP prévue et
	associez côté serveur les identifiants d’état de l’application au principal authentifié

### 8. Sécurisation de l’état de l’application

- **Identifiants d’état cryptographiques**: Générez des identifiants opaques et non déterministes
	pour l’état qui persiste d’une requête à l’autre
- **Association propre à l’utilisateur**: Associez chaque identifiant côté serveur au principal
	authentifié ; ne faites pas confiance à un ID utilisateur fourni par le client
- **Contrôles du cycle de vie**: Faites expirer et révoquez les identifiants, et définissez la manière dont les appelants
	peuvent récupérer un état obsolète
- **Autorisation à chaque requête**: Revérifiez l’autorisation chaque fois qu’un identifiant est
	présenté ; un identifiant est un nom, pas un justificatif d’identité

### 9. Contrôles de sécurité propres à l’IA
- **Défense contre l’injection de prompt**: Déployez Microsoft Prompt Shields avec des techniques de mise en évidence, de délimitation et de marquage des données
- **Prévention de l’empoisonnement des outils**: Validez les métadonnées des outils, surveillez les changements dynamiques et vérifiez leur intégrité
- **Validation des sorties du modèle**: Analysez les sorties des modèles afin d’y repérer d’éventuelles fuites de données, du contenu préjudiciable ou des violations des politiques de sécurité
- **Protection de la fenêtre de contexte**: Mettez en œuvre des contrôles pour prévenir les attaques d’empoisonnement et de manipulation de la fenêtre de contexte

### 10. Sécurité de l’exécution des outils
- **Exécution en bac à sable**: Exécutez les outils dans des environnements isolés et conteneurisés, avec des limites de ressources
- **Confinement du système de fichiers**: Canonicalisez les chemins et résolvez les liens symboliques avant d’appliquer
  le répertoire autorisé ; un paramètre de chemin ou un URI de ressource ne constitue pas une autorisation
- **Séparation des privilèges**: Exécutez les outils avec le minimum de privilèges requis et des comptes de service distincts
- **Isolation réseau**: Mettez en œuvre une segmentation du réseau pour les environnements d’exécution des outils
- **Surveillance de l’exécution**: Surveillez l’exécution des outils afin de repérer les comportements anormaux, l’utilisation des ressources et les violations de sécurité

### 11. Validation continue de la sécurité
- **Tests de sécurité automatisés**: Intégrez les tests de sécurité aux pipelines CI/CD à l’aide d’outils tels que GitHub Advanced Security
- **Gestion des vulnérabilités**: Analysez régulièrement toutes les dépendances, y compris les modèles d’IA et les services externes
- **Tests d’intrusion**: Effectuez régulièrement des évaluations de sécurité ciblant spécifiquement les implémentations MCP
- **Revues de code de sécurité**: Rendez obligatoires les revues de sécurité pour toutes les modifications de code liées à MCP

### 12. Sécurité de la chaîne d’approvisionnement de l’IA
- **Vérification des composants**: Vérifiez la provenance, l’intégrité et la sécurité de tous les composants d’IA (modèles, plongements, API)
- **Gestion des dépendances**: Tenez à jour les inventaires de tous les logiciels et de toutes les dépendances d’IA, avec suivi des vulnérabilités
- **Dépôts de confiance**: Utilisez des sources vérifiées et fiables pour tous les modèles, bibliothèques et outils d’IA
- **Surveillance de la chaîne d’approvisionnement**: Surveillez en continu les compromissions chez les fournisseurs de services d’IA et dans les dépôts de modèles

## Modèles de sécurité avancés

### Notes sur les anciens éléments

[Roots, Sampling, Logging et DCR sont obsolètes, mais pas supprimés](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Privilégiez les arguments explicites, les API directes des fournisseurs LLM, stderr/OpenTelemetry,
et CIMD ou le préenregistrement. La journalisation de protocole conservée utilise des identifiants par requête
`_meta["io.modelcontextprotocol/logLevel"]`, et non `logging/setLevel`.

### Architecture Zero Trust pour MCP
- **Ne jamais faire confiance, toujours vérifier**: Mettez en œuvre une vérification continue de tous les participants MCP
- **Microsegmentation**: Isolez les composants MCP au moyen de contrôles réseau et d’identité granulaires
- **Accès conditionnel**: Mettez en œuvre des contrôles d’accès fondés sur le risque, qui s’adaptent au contexte et au comportement
- **Évaluation continue des risques**: Évaluez dynamiquement la posture de sécurité en fonction des indicateurs de menace actuels

### Mise en œuvre de l’IA respectueuse de la confidentialité
- **Minimisation des données**: N’exposez que les données strictement nécessaires à chaque opération MCP
- **Confidentialité différentielle**: Mettez en œuvre des techniques de protection de la confidentialité pour le traitement des données sensibles
- **Chiffrement homomorphe**: Utilisez des techniques de chiffrement avancées pour effectuer des calculs sécurisés sur des données chiffrées
- **Apprentissage fédéré**: Mettez en œuvre des approches d’apprentissage distribué qui préservent la localité des données et la confidentialité

### Réponse aux incidents pour les systèmes d’IA
- **Procédures d’incident propres à l’IA**: Élaborez des procédures de réponse aux incidents adaptées aux menaces propres à l’IA et à MCP
- **Réponse automatisée**: Mettez en œuvre le confinement et la correction automatisés des incidents de sécurité courants liés à l’IA  
- **Capacités d’analyse forensique**: Maintenez votre capacité à mener des analyses forensiques en cas de compromission de systèmes d’IA ou de violation de données
- **Procédures de récupération**: Établissez des procédures de récupération après l’empoisonnement d’un modèle d’IA, des attaques par injection de prompt et des compromissions de service

## Ressources et normes de mise en œuvre

### 🏔️ Formation pratique à la sécurité
- **[Atelier MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - Atelier pratique complet sur la sécurisation des serveurs MCP dans Azure
- **[Guide de sécurité OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)** - Architecture de référence et recommandations de mise en œuvre de l’OWASP MCP Top 10

### Documentation officielle MCP
- [Spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Spécification actuelle du protocole MCP
- [Bonnes pratiques de sécurité MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Recommandations officielles en matière de sécurité
- [Spécification d’autorisation MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Modèles d’autorisation HTTP
- [Transports MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Exigences relatives aux transports

### Solutions de sécurité Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Protection avancée contre les injections de prompt
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Filtrage complet du contenu d’IA
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Gestion des identités et des accès en entreprise
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Gestion sécurisée des secrets et des identifiants
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Analyse de la sécurité du code et de la chaîne d’approvisionnement

### Normes et cadres de sécurité
- [Bonnes pratiques de sécurité OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Recommandations actuelles en matière de sécurité OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Risques liés à la sécurité des applications Web
- [OWASP Top 10 pour les LLM](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Risques de sécurité propres à l’IA
- [Cadre de gestion des risques liés à l’IA du NIST](https://www.nist.gov/itl/ai-risk-management-framework) - Gestion complète des risques liés à l’IA
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Systèmes de management de la sécurité de l’information

### Guides de mise en œuvre et tutoriels
- [Azure API Management comme passerelle d’authentification MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Modèles d’authentification pour les entreprises
- [Microsoft Entra ID avec les serveurs MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Intégration du fournisseur d’identité
- [Mise en œuvre du stockage sécurisé des jetons](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Bonnes pratiques de gestion des jetons
- [IA confidentielle](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Protégez les données et les modèles pendant leur utilisation grâce à l’informatique confidentielle

### Ressources avancées sur la sécurité
- [Cycle de vie de développement de la sécurité Microsoft](https://www.microsoft.com/sdl) - Pratiques de développement sécurisé
- [Guide de l’équipe rouge pour l’IA](https://learn.microsoft.com/security/ai-red-team/) - Tests de sécurité spécifiques à l’IA
- [Modélisation des menaces pour les systèmes d’IA](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Méthodologie de modélisation des menaces liées à l’IA
- [Ingénierie de la confidentialité pour l’IA](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Techniques d’IA respectueuses de la confidentialité

### Conformité et gouvernance
- [Conformité au RGPD pour l’IA](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Conformité en matière de confidentialité dans les systèmes d’IA
- [Cadre de gouvernance de l’IA](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Mise en œuvre d’une IA responsable
- [SOC 2 pour les services d’IA](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Contrôles de sécurité pour les fournisseurs de services d’IA
- [Conformité HIPAA pour l’IA](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Exigences de conformité pour l’IA dans le domaine de la santé

### DevSecOps et automatisation
- [Pipeline DevSecOps pour l’IA](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Pipelines de développement d’IA sécurisés
- [Tests de sécurité automatisés](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Validation continue de la sécurité
- [Sécurité de l’infrastructure en tant que code](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Déploiement sécurisé de l’infrastructure
- [Sécurité des conteneurs pour l’IA](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Sécurité de la conteneurisation des charges de travail d’IA

### Surveillance et réponse aux incidents  
- [Azure Monitor pour les charges de travail d’IA](https://learn.microsoft.com/azure/azure-monitor/overview) - Solutions de surveillance complètes
- [Réponse aux incidents de sécurité liés à l’IA](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Procédures d’incident propres à l’IA
- [SIEM pour les systèmes d’IA](https://learn.microsoft.com/azure/sentinel/overview) - Gestion des informations et des événements de sécurité
- [Renseignements sur les menaces de Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Intégrez des flux de renseignements sur les menaces à la surveillance de la sécurité

## 🔄 Amélioration continue

### Restez à jour face à l’évolution des normes
- **Mises à jour de la spécification MCP**: Suivez les modifications officielles de la spécification MCP et les avis de sécurité
- **Renseignements sur les menaces**: Abonnez-vous aux flux de menaces de sécurité de l’IA et aux bases de données de vulnérabilités  
- **Participation de la communauté**: Participez aux discussions et aux groupes de travail de la communauté sur la sécurité MCP
- **Évaluations régulières**: Évaluez votre posture de sécurité chaque trimestre et mettez à jour vos pratiques en conséquence

### Contribuer à la sécurité MCP
- **Recherche en sécurité**: Contribuez à la recherche sur la sécurité MCP et aux programmes de divulgation des vulnérabilités
- **Partage des bonnes pratiques**: Partagez avec la communauté vos mises en œuvre en matière de sécurité et les leçons tirées
- **Élaboration de normes**: Participez à l’élaboration de la spécification MCP et à la création de normes de sécurité
- **Développement d’outils**: Développez et partagez des outils et des bibliothèques de sécurité pour l’écosystème MCP

---

*Ce document présente les bonnes pratiques de sécurité MCP en vigueur au 9 septembre 2026,
d’après la spécification MCP `2026-07-28`. Les pratiques de sécurité doivent être régulièrement
réexaminées à mesure que le protocole et le paysage des menaces évoluent.*

## À retenir

Autorisez chaque opération indépendamment, considérez tout contenu externe comme non fiable,
et protégez l’état sans vous fier à la possession d’un identifiant.

## Et ensuite ?

- Précédent : [Leçon de sécurité](./README.md)
- Étape suivante facultative : [Bonnes pratiques de sécurité MCP](./mcp-security-best-practices.md)
- Retour à : [Présentation du module de sécurité](./README.md)
- Poursuivez le parcours principal : [Authentification simple](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->