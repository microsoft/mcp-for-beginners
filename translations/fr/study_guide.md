# Guide d’étude MCP pour débutants

Suivez cinq étapes, de la compréhension de MCP à la création, la sécurisation et l’utilisation
de votre propre intégration. Commencez par le [README principal](./README.md), utilisez le
plan des leçons ci-dessous pour organiser votre étude et gardez le
[glossaire](./00-Introduction/glossary.md) à portée de main pour les termes inconnus.

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
La spécification et les points d’entrée du programme qui y sont associés ont été vérifiés le
3 décembre 2026. La révision ciblée par une leçon ne garantit pas que chaque
hôte ou service externe la prenne en charge ; consultez les notes de compatibilité de cette leçon.

## Choisissez votre parcours

- **Vous découvrez MCP :** Commencez par [Comprendre](#stage-1-understand), puis terminez
  [Créer](#stage-2-build), [Sécuriser](#stage-3-secure) et
  [Appliquer](#stage-4-apply) avant de choisir un sujet pour [Aller plus loin](#stage-5-go-further).
- **Parcours accéléré facultatif :** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Durée estimée : 180 à 345 minutes (environ 3 à 6 heures), hors configuration.** Ce parcours
  passe les leçons de création ; reprenez-les depuis [l’étape 2](#stage-2-build) avant
  de vous fier aux clients LLM, aux intégrations d’hôtes ou aux transports distants.
- **Vous avez déjà créé un serveur local :** Vérifiez les étapes clés Comprendre et Créer,
  puis commencez par Sécuriser. Choisissez un langage, pas toutes les implémentations.
- **Vous explorez sans accès au cloud :** Suivez Comprendre et les exercices locaux
  de serveur/client dans Créer. Les exercices faisant appel à un fournisseur de modèle, à un fournisseur d’identité et au
  déploiement ont des prérequis distincts ; ne configurez pas de services
  uniquement pour lire le programme.

## Avant de commencer

Comprendre ne nécessite aucune expérience de MCP ni compte cloud. Pour Créer, sachez
modifier un fichier et exécuter une commande de terminal dans l’un des langages pris en charge.
Utilisez [Bien démarrer](./03-GettingStarted/README.md) pour préparer l’environnement d’exécution,
le gestionnaire de paquets et l’éditeur de ce langage. Le README de chaque exemple fournit ses propres
dépendances et commandes.

Un [hôte](./00-Introduction/glossary.md#host) gère l’accès au modèle et les autorisations ;
ses [clients](./00-Introduction/glossary.md#client) communiquent avec les
[serveurs](./00-Introduction/glossary.md#server). Le modèle peut proposer un appel à un
[outil](./00-Introduction/glossary.md#tool), mais il n’est pas le client MCP.
Commencez avec une calculatrice locale avant de connecter de vraies données ou des outils capables d’écrire.

**Les niveaux décrivent les compétences requises :** Débutant signifie aucune expérience préalable de MCP ;
intermédiaire signifie que vous pouvez créer et examiner un outil local ; avancé signifie que vous
pouvez aussi le tester et expliquer ses limites d’autorisation.

**Toutes les durées sont des estimations de planification, et non des durées mesurées.** Prévoyez
20 à 40 minutes pour la lecture d’un concept ou d’une étude de cas, 45 à 90 minutes pour une leçon pratique ordinaire
et 60 à 120 minutes pour une intégration avancée. Les exceptions
sont indiquées ci-dessous. Les durées excluent l’installation de l’environnement d’exécution, les téléchargements, la configuration du cloud
et le dépannage. Les index de navigation et les solutions dans d’autres langages
ne sont pas des leçons supplémentaires chronométrées.

## Parcours d’apprentissage en cinq étapes

| Étape | Objectif | Vous pouvez passer à la suite lorsque vous savez... |
| --- | --- | --- |
| [1. Comprendre](#stage-1-understand) | Expliquer le protocole et ses limites | Distinguer l’hôte, le client, le serveur, l’outil, la ressource et le prompt. |
| [2. Créer](#stage-2-build) | Exécuter et examiner un serveur et un client locaux | Appeler un outil, examiner ses arguments et son résultat, et expliquer le transport. |
| [3. Sécuriser](#stage-3-secure) | Protéger l’accès avant de partager une intégration | Distinguer l’authentification de l’autorisation et refuser une opération non autorisée. |
| [4. Appliquer](#stage-4-apply) | Tester et utiliser l’intégration dans un scénario réel | Présenter un test réussi, expliquer un échec et justifier les contrôles de déploiement. |
| [5. Aller plus loin](#stage-5-go-further) | Choisir une spécialisation ou contribuer | Terminer une branche choisie et documenter ses hypothèses et ses limites. |

Chaque leçon a ci-dessous une seule **étape principale**. Les numéros de dossier restent stables :
l’ordre d’apprentissage ne correspond pas simplement à l’ordre des répertoires. Les README des exemples et des solutions
complémentaires font partie de la même étape que leur leçon parente. Les références et le
glossaire peuvent être consultés à n’importe quelle étape.

## Étape 1 : Comprendre

**Prérequis :** Aucune expérience de MCP. **Niveau :** Débutant.
Lisez dans l’ordre ; utilisez le glossaire comme référence plutôt que comme exercice de mémorisation.

| Ordre | Leçon | Durée estimée |
| --- | --- | --- |
| 1 | [00 Introduction](./00-Introduction/README.md) | 20-40 min |
| 2 | [01 Concepts fondamentaux](./01-CoreConcepts/README.md) | 20-40 min |
| 3 | [La spécification 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 min |

**Point de contrôle :** Décrivez comment un hôte utilise un client pour appeler un serveur, et donnez
un exemple de [ressource](./00-Introduction/glossary.md#resource),
de [prompt](./00-Introduction/glossary.md#prompt) et d’outil. Expliquez pourquoi la
description d’un outil ne donne pas la permission de l’exécuter. Passez à Créer.

## Étape 2 : Créer

**Prérequis :** Point de contrôle Comprendre et un environnement de programmation configuré.
**Niveau :** Débutant. Commencez par la
[configuration de l’environnement](./03-GettingStarted/README.md), puis suivez l’ordre principal.
Le client LLM nécessite la configuration du fournisseur décrite dans cette leçon ;
ne placez pas d’identifiants dans les fichiers source.

| Ordre | Leçon | Durée estimée |
| --- | --- | --- |
| 1 | [03.01 Votre premier serveur](./03-GettingStarted/01-first-server/README.md) | 45-90 min |
| 2 | [03.02 Client](./03-GettingStarted/02-client/README.md) | 45-90 min |
| 3 | [03.03 Client avec un LLM](./03-GettingStarted/03-llm-client/README.md) | 45-90 min |
| 4 | [03.04 Intégration à VS Code](./03-GettingStarted/04-vscode/README.md) | 45-90 min |
| 5 | [03.05 Transport stdio](./03-GettingStarted/05-stdio-server/README.md) | 45-90 min |
| 6 | [03.06 HTTP en continu](./03-GettingStarted/06-http-streaming/README.md) | 45-90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30-45 min |
| Facultatif | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45-90 min |
| Facultatif | [03.12 Configurer les hôtes MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45-90 min |
| Facultatif – cloud requis | [03.16 Qu’est-ce que Foundry Toolbox ?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, ressources payantes) | 30-45 min |

Pour 03.02, les [exemples complets de clients](./03-GettingStarted/02-client/complete_examples.md)
sont des ressources complémentaires facultatives, et non une autre étape principale chronométrée.

Les leçons facultatives proposent des exercices avec d’autres hôtes/outils ; elles ne sont pas des prérequis
pour toutes les leçons suivantes. Respectez les exigences indiquées en matière d’éditeur et de compte.
Si vous n’avez pas de compte auprès d’un fournisseur de modèle, terminez d’abord les exercices locaux de serveur/client
et de transport, puis revenez plus tard à l’exercice LLM.

Pour Inspector, utilisez la version corrigée 2.18.0 et sélectionnez le protocole moderne.
Si votre registre ne propose pas cette version, le
[guide Inspector](./03-GettingStarted/13-mcp-inspector/README.md) renvoie vers une
alternative CLI compilée à partir des sources. Ne remplacez pas par la version concernée 2.17.0.

**Point de contrôle :** Effectuez un appel à la calculatrice via votre client, examinez le résultat
et expliquez la différence entre [stdio](./00-Introduction/glossary.md#stdio) et
[HTTP en continu](./00-Introduction/glossary.md#streamable-http).
Si cela vous est utile, exercez-vous dès maintenant aux vérifications locales de [03.08 Tests](./03-GettingStarted/08-testing/README.md) ;
cette leçon fait partie de l’étape Appliquer. Gardez les exemples sans authentification en local,
puis passez à Sécuriser avant d’utiliser des données sensibles ou de partager un serveur.

## Étape 3 : Sécuriser

**Prérequis :** Point de contrôle Créer. **Niveau :** Intermédiaire pour les exercices pratiques ;
la présentation de la sécurité est accessible aux débutants. Les lectures complémentaires ont
leur propre niveau indiqué ci-dessous.
Lisez la présentation avant d’ajouter des identifiants à votre application.

| Ordre | Leçon | Durée estimée |
| --- | --- | --- |
| 1 | [02 Présentation de la sécurité](./02-Security/README.md) | 20-40 min |
| 2 | [03.11 Authentification simple](./03-GettingStarted/11-simple-auth/README.md) | 60-120 min |
| 3 | [05 Autorisation OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 min |

L’exercice Entra nécessite la configuration du locataire/de l’application décrite dans son
README. Étudiez la conception sans provisionner de ressources si vous n’y avez pas accès.
L’authentification de base ou une démonstration autonome de
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) ne remplace pas
le flux d’autorisation HTTP de MCP.

Utilisez au besoin les lectures complémentaires suivantes ; elles font toutes partie de Sécuriser. Les listes de contrôle
destinées aux entreprises sont des références facultatives, et non des prérequis pour un premier serveur local.

| Lecture ou exercice | Niveau | Durée estimée |
| --- | --- | --- |
| [Bonnes pratiques de sécurité](./02-Security/mcp-security-best-practices.md) | Intermédiaire à avancé | 30 min |
| [Contrôles de sécurité](./02-Security/mcp-security-controls.md) | Avancé | 40 min |
| [Référence rapide des bonnes pratiques](./02-Security/mcp-best-practices.md) | Intermédiaire | 30 min |
| [Concepts d’Azure Content Safety](./02-Security/azure-content-safety.md) | Débutant à intermédiaire | 20 min |
| [Mise en œuvre d’Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (référence de conception) | Intermédiaire | 20 min |
| [Comparaison entre CIMD et l’ancien DCR](./02-Security/samples/cimd-dcr-auth/README.md) | Avancé | 60-120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) décrit les métadonnées
du client ; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
est l’alternative d’enregistrement obsolète.

**Point de contrôle :** Expliquez la différence entre [authentification](./00-Introduction/glossary.md#authentication)
et [autorisation](./00-Introduction/glossary.md#authorization), identifiez
le service auquel un jeton d’accès est destiné et démontrez le refus d’une requête
non autorisée dans votre exercice local. Les leçons OAuth et Entra se trouvent
ici, même si elles sont stockées dans le module 05. Reprenez-les avant la
leçon sur le déploiement et toute intégration « Aller plus loin » dépendant d’une identité.

## Étape 4 : Appliquer

**Prérequis :** Point de contrôle Sécuriser. **Niveau :** Intermédiaire.
Revenez au module 03 pour les tests et le déploiement, puis appliquez ces compétences dans
le module 04, étudiez la fiabilité dans le module 08 et choisissez une étude de cas dans le module 09.
Le déploiement nécessite les prérequis propres à la plateforme indiqués dans sa leçon et peut
entraîner des frais ; une conception de déploiement ne prouve pas qu’un environnement est prêt.

| Ordre | Leçon | Durée estimée |
| --- | --- | --- |
| 1 | [03.08 Tests](./03-GettingStarted/08-testing/README.md) | 45-90 min |
| 2 | [03.09 Déploiement](./03-GettingStarted/09-deployment/README.md) | 60-120 min |
| 3 | [04 Mise en œuvre pratique](./04-PracticalImplementation/README.md) | 60-120 min |
| 4 | [04 Pagination](./04-PracticalImplementation/pagination/README.md) | 45-90 min |
| Exercices facultatifs | [04 Mise en cache](./04-PracticalImplementation/caching/README.md) | 30-45 min |
| 5 | [08 Bonnes pratiques](./08-BestPractices/README.md) | 20-40 min |
| Exercices facultatifs | [08 Composants auxiliaires de fiabilité](./08-BestPractices/reliability-sidecars/README.md) | 60-120 min |
| Exercices facultatifs | [08 Conception des outils](./08-BestPractices/tool-design/README.md) | 60-90 min |
| 6 | [09 Présentation des études de cas](./09-CaseStudy/README.md) | 20-40 min |

Choisissez une étude de cas après les exercices principaux. Ce sont des options, et non une
obligation de déployer tous les services mentionnés :

| Étude de cas | Durée estimée |
| --- | --- |
| [Agents de voyage](./09-CaseStudy/travelagentsample.md) | 20-40 min |
| [Azure DevOps et YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 min |
| [Récupération de documentation, plans d’étude et intégration à l’éditeur](./09-CaseStudy/docs-mcp/README.md) | 45-90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20-40 min |
| [Registre MCP de GitHub](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20-40 min |
| [Publication sur les réseaux sociaux](./09-CaseStudy/publora-social-publishing.md) | 20-40 min |

**Point de contrôle :** Exécutez les vérifications pour l’exemple choisi, expliquez un échec attendu
et identifiez les exigences en matière de services externes et d’autorisations.
Avant de le partager, revenez à Sécuriser et répétez les tests après les changements de configuration
. Continuez vers une branche Aller plus loin ; vous n’avez pas besoin de terminer chaque branche.

## Étape 5 : Aller plus loin

**Prérequis :** Appliquer les points de contrôle, ainsi que les prérequis des branches ci-dessous.
Choisissez des sujets qui soutiennent votre objectif plutôt que de lire toutes les leçons avancées
dans l’ordre des répertoires. L’[index des sujets avancés](./05-AdvancedTopics/README.md)
et l’[index des exemples](./05-AdvancedTopics/samples/README.md) mettent en relation les lectures et
leurs implémentations. OAuth et Entra restent dans la section Sécuriser.

### Étendre votre implémentation

**Niveau:** Avancé. Utilisez votre serveur local testé comme point de départ.
Les sujets reposant sur un fournisseur nécessitent les identifiants et les ressources indiqués dans chaque
leçon ; la génération directe par fournisseur n'est pas la fonctionnalité obsolète MCP Sampling.
Pour l'exercice de génération directe, choisissez un déploiement pris en charge et compatible
avec l'API Responses et les paramètres d'effort de raisonnement. Consultez les
prérequis et les coûts de la leçon ; les tests locaux ne nécessitent pas de compte cloud.

| Leçon | Prérequis ou objectif supplémentaire | Durée estimée |
| --- | --- | --- |
| [03.10 Utilisation avancée du serveur](./03-GettingStarted/10-advanced/README.md) | Outils, ressources et invites | 60-120 min |
| [03.14 Demander à un utilisateur ou à un modèle (déplacé)](./03-GettingStarted/14-sampling/README.md) | Conservé pour les anciens favoris ; renvoie vers 3.18 (demander à un utilisateur) et 5.6 ou 3.3 (demander à un modèle) | 5 min |
| [03.15 Applications MCP](./03-GettingStarted/15-mcp-apps/README.md) | Hôte compatible avec la prise en charge des applications | 60-120 min |
| [03.16 Qu’est-ce que Foundry Toolbox ?](./03-GettingStarted/16-foundry-toolbox/README.md) (facultatif – cloud requis) | Abonnement Azure et projet Foundry avec une boîte à outils (ressources payantes) | 30-45 min |
| [03.17 Requêtes sans état et handles explicites](./03-GettingStarted/17-stateless-core/README.md) | Premières leçons sur les serveurs/clients ; Python, TypeScript ou C# (les ports Java et Rust couvrent uniquement l’échange de base) ; aucune dépendance au cloud | 45-60 min |
| [03.18 Saisie utilisateur en plusieurs allers-retours](./03-GettingStarted/18-multi-round-trip/README.md) | Requêtes sans état ; Python, TypeScript ou C# ; saisie locale non sensible ; mode URL en Python, avec un client Java équivalent en mode URL | 45-60 min |
| [03.19 Abonnements et événements de modification](./03-GettingStarted/19-subscriptions/README.md) | Requêtes sans état et atelier de mise en cache ; Python uniquement ; aucune dépendance au cloud | 30-45 min |
| [03.20 Migrer un pair de novembre et prouver quel protocole a été utilisé](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Requêtes sans état ; atelier Python, avec des fiches de migration pour Python, TypeScript, C#, Java et Rust ; aucune dépendance au cloud | 60-75 min |
| [05 Intégration Azure](./05-AdvancedTopics/mcp-integration/README.md) | Configuration Azure pour un travail réel | 60-120 min |
| [05 Multimodalité](./05-AdvancedTopics/mcp-multi-modality/README.md) | Prise en charge des médias sélectionnés par le modèle/fournisseur | 60-120 min |
| [05 Annexe sur la conception du déploiement OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (facultatif) | [Leçon OAuth locale](./05-AdvancedTopics/mcp-oauth2-demo/README.md) et [études de cas](./09-CaseStudy/README.md) | 60-120 min |
| [05 Contexte explicite](./05-AdvancedTopics/mcp-root-contexts/README.md) | URI de ressources et autorisation | 60-120 min |
| [05 Routage](./05-AdvancedTopics/mcp-routing/README.md) | Gestion des requêtes et schémas d’outils | 60-120 min |
| [05 Appeler directement un modèle](./05-AdvancedTopics/mcp-sampling/README.md) | Configuration explicite du fournisseur de modèle, limites de coût et consentement | 60-120 min |
| [05 Mise à l’échelle](./05-AdvancedTopics/mcp-scaling/README.md) | Appliquer les leçons sur la fiabilité et le déploiement | 60-120 min |
| [05 Renforcement de la sécurité](./05-AdvancedTopics/mcp-security/README.md) | Revenir d’abord à la section Sécuriser | 60-120 min |
| [05 Exemple d’outil de recherche sur le Web](./05-AdvancedTopics/web-search-mcp/README.md) | Identifiants SerpAPI pour la recherche en direct | 60-120 min |
| [05 Diffusion en temps réel](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | HTTP diffusable et annulation | 60-120 min |
| [05 Recherche en temps réel](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Flux de recherche et gestion des résultats | 60-120 min |
| [05 Intégration d’un agent Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Configuration Foundry pour une intégration en direct | 60-120 min |
| [05 Ingénierie du contexte](./05-AdvancedTopics/mcp-contextengineering/README.md) | Contexte explicite et résultats des outils | 60-120 min |
| [05 Transports personnalisés](./05-AdvancedTopics/mcp-transport/README.md) | Transports standard et JSON-RPC | 60-120 min |
| [05 Fonctionnalités du protocole](./05-AdvancedTopics/mcp-protocol-features/README.md) | Découverte, métadonnées et erreurs | 60-120 min |
| [05 Raisonnement multi-agent contradictoire](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orchestration des agents et accès limité aux outils | 60-120 min |
| [05.18 Agent hébergé avec Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (facultatif – cloud requis) | Leçon 03.16 ; abonnement Azure, projet Foundry avec une boîte à outils et modèle déployé (ressources payantes) ; Python ou .NET uniquement | 60-90 min |
| [05.19 Extensions bêta : Skills, Server Cards et Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (au choix) | Fonctionnalités du protocole ; Python uniquement ; fixture locale Events en mode interrogation | 45-60 min |
| [05.20 Extension Tasks : renvoyer une tâche, pas une promesse](./05-AdvancedTopics/mcp-tasks/README.md) | Fonctionnalités du protocole ; Python ou C# ; magasin de tâches local | 60-75 min |
| [05.21 Politique de passerelle : autoriser la requête effectivement transmise par une passerelle](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Requêtes sans état et bases d’OAuth ; Python ou TypeScript ; émetteur local ; la politique APIM facultative n’est pas appliquée | 75-90 min |
| [05.22 Authentification d’entreprise : qui a émis ce jeton et pour qui ?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Bases d’OAuth et [leçon sur la sécurité](./02-Security/README.md) ; Python ou TypeScript ; émetteurs locaux uniquement, aucun tenant Entra ou Okta | 60-90 min |

### Apprendre de la communauté

**Niveau :** Intermédiaire. Apportez une question concrète ou une petite modification à discuter.
Lisez 06, puis 07 ; utilisez le guide des serveurs comme référence plutôt que comme approbation
de chaque intégration répertoriée.

| Leçon | Durée estimée |
| --- | --- |
| [06 Contributions à la communauté](./06-CommunityContributions/README.md) | 20-40 min |
| [06 Découvrir ne signifie pas faire confiance](./06-CommunityContributions/discover-vs-trust/README.md) | 45-60 min |
| [07 Leçons des premières adoptions](./07-LessonsfromEarlyAdoption/README.md) | 20-40 min |
| [07 Guide des serveurs MCP Microsoft](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20-40 min |

### Créer un flux de travail complet

**Niveau :** Intermédiaire. Suivez les
[prérequis du module 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
concernant Python, Git, l’éditeur et les exercices sélectionnés sur le navigateur/modèle.
Effectuez ces ateliers dans l’ordre :

| Atelier | Durée estimée |
| --- | --- |
| [10.1 Explorer les modèles et les agents](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45-90 min |
| [10.2 Connecter un agent de navigateur](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45-90 min |
| [10.3 Créer un serveur météo](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45-90 min |
| [10.4 Automatiser un flux de travail de développement](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45-90 min |

### Ajouter la récupération de données depuis une base de données

**Niveau :** Avancé. Utilisez la
[présentation de l’atelier sur les bases de données et le RAG](./11-MCPServerHandsOnLabs/README.md)
pour choisir des exercices hors ligne ou un travail configuré avec PostgreSQL/Azure.
Découvrez le [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
et les [incorporations](./00-Introduction/glossary.md#embedding) en tant que concepts applicatifs,
et non comme des primitives MCP supplémentaires. Suivez les ateliers dans l’ordre ; ils construisent une application.

| Atelier | Durée estimée |
| --- | --- |
| [11.00 Introduction](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45-90 min |
| [11.01 Architecture](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45-90 min |
| [11.02 Sécurité](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45-90 min |
| [11.03 Configuration](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45-90 min |
| [11.04 Base de données](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45-90 min |
| [11.05 Serveur MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45-90 min |
| [11.06 Outils](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45-90 min |
| [11.07 Recherche sémantique](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45-90 min |
| [11.08 Tests](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45-90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45-90 min |
| [11.10 Déploiement](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45-90 min |
| [11.10 Au choix : deux réplicas réels](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45-60 min |
| [11.11 Surveillance](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45-90 min |
| [11.12 Bonnes pratiques](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45-90 min |

### Explorer un autre hôte

**Niveau :** Intermédiaire. Utilisez la
[présentation des outils](./12-tooling/README.md) et vérifiez la révision du protocole
prise en charge par l’hôte et son modèle d’autorisations avant de connecter un serveur.

| Leçon | Durée estimée |
| --- | --- |
| [12.01 MCP dans l’application GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45-90 min |

**Point de contrôle :** Expliquez ce qu’apporte la branche sélectionnée, reproduisez son exercice
local lorsqu’il est disponible, et distinguez les fixtures locales du comportement réel du fournisseur.
Revenez aux tests et à la sécurité chaque fois que vous modifiez les transports,
les identifiants, l’accès aux données ou les effets secondaires.

## Continuer à apprendre

Utilisez le [glossaire](./00-Introduction/glossary.md) pour les définitions,
la [documentation officielle de MCP](https://modelcontextprotocol.io/) pour les recommandations
sur le protocole, et l’[organisation GitHub MCP](https://github.com/modelcontextprotocol)
pour le développement des SDK et des spécifications.

Pour contribuer à une petite amélioration, suivez les
[Contributions à la communauté](./06-CommunityContributions/README.md).
Le cursus comprend des exemples spécifiques aux langages, des illustrations de code source et
des traductions générées automatiquement ; utilisez la leçon en anglais et son fichier README d’exemple
comme point de départ pour toute modification du code source.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->