# Concepts fondamentaux de MCP : hôtes, clients et serveurs

**Précédent :** [Introduction à MCP](../00-Introduction/README.md) ·
**Suivant :** [La révision du 2026-07-28](./mcp-2026-07-28.md)

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Concepts fondamentaux de MCP](../../../translated_images/fr/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Sélectionnez l’image ci-dessus pour regarder la vidéo facultative de la leçon. Elle peut présenter une
version antérieure du protocole ; utilisez cette leçon pour connaître le modèle de requête actuel.

Le [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
fournit une méthode standard permettant aux applications de se connecter à des outils et
des données externes. Un grand modèle de langage (LLM) peut suggérer l’utilisation d’un outil, mais
c’est l’application qui décide d’envoyer ou non la requête et de ce qu’elle partage.

**Prérequis :** Lisez l’[introduction](../00-Introduction/README.md). Aucun environnement de
programmation, compte ou expérience préalable de MCP n’est nécessaire pour l’exercice
conceptuel.

**Durée estimée :** 20 à 40 minutes, hors installation et téléchargements. Lisez l’
architecture, les primitives du serveur, le flux d’informations et les points à retenir, puis
faites l’exercice. Les détails du protocole et le code propre à chaque langage constituent
des références facultatives ; consultez-les après la première leçon sur les serveurs.

## Termes à connaître

- **Protocole :** règles convenues pour échanger des messages.
- **Hôte :** l’application que vous utilisez. Son **client** envoie des messages MCP à un
  **serveur**, un programme qui fournit des fonctionnalités.
- **Transport :** la manière dont les messages circulent. Les entrées/sorties standard (stdio) relient
  les processus locaux ; Streamable HTTP envoie les messages via HTTP.
- **JSON-RPC :** format de requêtes et de réponses rédigées en JSON. Un
  **schéma** décrit la forme et les contraintes des données, comme les entrées d’un outil.
- **Capacité :** fonctionnalité prise en charge. La **découverte** permet à un client de savoir ce qu’un
  serveur prend en charge ; un **URI** est un identifiant de ressource.
- **Requête à plusieurs allers-retours (MRTR) :** requête pour laquelle le serveur renvoie un
  résultat indiquant qu’une entrée est nécessaire, et le client peut réessayer avec l’entrée demandée.

## Principaux objectifs d’apprentissage

À la fin de cette leçon, vous pourrez :

- Comprendre l’architecture client-serveur de MCP.
- Identifier les rôles et les responsabilités des hôtes, des clients et des serveurs.
- Analyser les fonctionnalités fondamentales qui font de MCP une couche d’intégration flexible.
- Comprendre comment les informations circulent dans l’écosystème MCP.
- Décrire une requête d’outil sûre et vérifier votre compréhension à l’aide d’un exemple.

## Architecture MCP : examen approfondi

L’écosystème MCP repose sur un modèle client-serveur. Cette structure modulaire permet aux applications d’IA d’interagir efficacement avec des outils, des bases de données, des API et des ressources contextuelles. Décomposons cette architecture en ses composants fondamentaux.

À la base, MCP suit une architecture client-serveur dans laquelle une application hôte peut se connecter à plusieurs serveurs :

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **Hôtes MCP** : programmes comme VSCode, Claude Desktop, les IDE ou les outils d’IA qui souhaitent accéder à des données via MCP
- **Clients MCP** : composants du protocole qui maintiennent une relation logique unique
  avec un serveur ; les requêtes MCP `2026-07-28` ne dépendent pas d’une connexion ou d’une
  session persistante unique
- **Serveurs MCP** : programmes légers qui exposent chacun des capacités spécifiques via le Model Context Protocol normalisé
- **Sources de données locales** : les fichiers, bases de données et services de votre ordinateur auxquels les serveurs MCP peuvent accéder de manière sécurisée
- **Services distants** : systèmes externes accessibles sur Internet auxquels les serveurs MCP peuvent se connecter par le biais d’API.

La spécification MCP est une norme en évolution qui utilise un versionnage basé sur les dates
(format AAAA-MM-JJ). La version stable actuelle du protocole est **2026-07-28**
(vérifié le 3 décembre 2026). Consultez la
[spécification du protocole 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Version actuelle :** MCP `2026-07-28` rend le protocole sans état au niveau de la
> couche transport en supprimant la négociation `initialize` et les identifiants de session
> au niveau du protocole. Il formalise également un cadre d’extensions et rend obsolètes
> Roots, Sampling et Logging au profit de nouvelles approches. Consultez
> [Modifications apportées à MCP : la spécification 2026-07-28](./mcp-2026-07-28.md)
> pour en savoir plus et obtenir des conseils de migration. Les exemples de code facultatifs ci-dessous
> ciblent `2026-07-28` ; la leçon sur cette version indique la comparaison historique.

### 1. Hôtes

Dans le Model Context Protocol (MCP), les **hôtes** sont des applications d’IA qui servent d’interface principale permettant aux utilisateurs d’interagir avec le protocole. Les hôtes coordonnent plusieurs serveurs MCP par l’intermédiaire de clients dédiés, à raison d’une relation logique de client par serveur. Voici quelques exemples d’hôtes :

- **Applications d’IA** : Claude Desktop, Visual Studio Code, Claude Code
- **Environnements de développement** : IDE et éditeurs de code intégrant MCP  
- **Applications personnalisées** : agents et outils d’IA conçus sur mesure

Les **hôtes** sont des applications qui coordonnent les interactions avec les modèles d’IA. Ils :

- **Orchestrent les modèles d’IA** : exécutent des LLM ou interagissent avec eux pour générer des réponses et coordonner des flux de travail d’IA
- **Gèrent les relations avec les clients** : créent et gèrent un client MCP pour chaque
  serveur MCP utilisé par l’hôte
- **Contrôlent l’interface utilisateur** : gèrent le déroulement des conversations, les interactions avec les utilisateurs et la présentation des réponses  
- **Appliquent les mesures de sécurité** : contrôlent les autorisations, les contraintes de sécurité et l’authentification
- **Gèrent le consentement des utilisateurs** : gèrent l’approbation des utilisateurs pour le partage de données et l’exécution d’outils

### 2. Clients

Les **clients** sont des composants du protocole créés par un hôte pour des serveurs MCP
particuliers. Il s’agit d’une relation logique un-à-un, et non d’une exigence de
connexion réseau persistante. Dans MCP `2026-07-28`, chaque requête est
autonome et peut être traitée par n’importe quelle instance du serveur.

Les **clients** sont des composants connecteurs de l’application hôte. Ils :

- **Communication du protocole** : envoient des requêtes JSON-RPC 2.0 telles que `tools/call`, `resources/read` et `prompts/get` ; le message de discussion d’un utilisateur n’est pas en soi une requête MCP
- **Découverte des capacités** : utilisent `server/discover` pour connaître les versions du
  protocole, les capacités et les extensions prises en charge par un serveur
- **Exécution d’outils** : envoient les appels d’outils autorisés par l’hôte et renvoient leurs résultats à l’hôte
- **Mises à jour en temps réel** : s’abonnent aux notifications de modification prises en charge avec `subscriptions/listen`
- **Traitement des réponses** : décodent les résultats du protocole ; l’hôte décide de ce qui est transmis au modèle et à l’interface utilisateur

### 3. Serveurs

Les **serveurs** sont des programmes qui fournissent du contexte, des outils et des capacités aux clients MCP. Ils peuvent s’exécuter localement (sur la même machine que l’hôte) ou à distance (sur des plateformes externes), et sont chargés de traiter les requêtes des clients et de fournir des réponses structurées. Les serveurs exposent des fonctionnalités spécifiques via le Model Context Protocol normalisé.

Les **serveurs** sont des services qui fournissent du contexte et des capacités. Ils :

- **Enregistrement des fonctionnalités** : enregistrent et exposent aux clients les primitives disponibles (ressources, prompts, outils)
- **Traitement des requêtes** : reçoivent et exécutent les appels d’outils, les requêtes de ressources et les requêtes de prompts envoyés par les clients
- **Fourniture de contexte** : fournissent des informations contextuelles et des données pour améliorer les réponses du modèle
- **Gestion de l’état** : maintiennent l’état de l’application à l’aide de descripteurs explicites transmis
  dans les requêtes lorsque nécessaire ; MCP `2026-07-28` n’a pas de sessions au niveau du protocole
- **Notifications en temps réel** : envoient des notifications de modification uniquement aux clients abonnés via `subscriptions/listen` ; la progression liée aux requêtes reste sur le flux de réponse de la requête d’origine

N’importe qui peut développer des serveurs pour étendre les capacités des modèles avec des fonctionnalités spécialisées ; ils prennent en charge les déploiements locaux et distants.

### 4. Primitives du serveur

Les serveurs du Model Context Protocol (MCP) fournissent trois **primitives** fondamentales qui constituent les éléments de base d’interactions riches entre les clients, les hôtes et les modèles de langage. Ces primitives définissent les types d’informations contextuelles et d’actions disponibles via le protocole.

Les serveurs MCP peuvent exposer n’importe quelle combinaison des trois primitives fondamentales suivantes :

#### Ressources

Les **ressources** sont des sources de données qui fournissent des informations contextuelles aux applications d’IA. Elles représentent du contenu statique ou dynamique susceptible d’améliorer la compréhension et la prise de décision du modèle :

- **Données contextuelles** : informations structurées et contexte destinés aux modèles d’IA
- **Bases de connaissances** : dépôts de documents, articles, manuels et articles de recherche
- **Sources de données locales** : fichiers, bases de données et informations du système local  
- **Données externes** : réponses d’API, services Web et données de systèmes distants
- **Contenu dynamique** : données en temps réel qui se mettent à jour selon les conditions externes

Les ressources sont identifiées par des URI et peuvent être découvertes avec `resources/list` puis récupérées à l’aide des méthodes `resources/read` :

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Ces URI sont des identifiants donnés à titre d’exemple et ne constituent pas des requêtes d’accès à ces systèmes.
Les ressources paramétrées sont annoncées via `resources/templates/list`.
L’hôte choisit le contenu des ressources à inclure dans le contexte du modèle.

#### Prompts

Les **prompts** sont des modèles réutilisables qui aident à structurer les interactions avec les modèles de langage. Ils fournissent des modèles d’interaction normalisés et des flux de travail préformatés :

- **Interactions basées sur des modèles** : messages préstructurés et amorces de conversation
- **Modèles de flux de travail** : séquences normalisées pour les tâches et interactions courantes
- **Exemples en few-shot** : modèles basés sur des exemples pour guider le modèle
- **Instructions sélectionnées par l’hôte** : modèles que l’hôte peut inclure dans le contexte du modèle, et qui ne permettent pas à un serveur de remplacer les instructions système de l’hôte
- **Modèles dynamiques** : prompts paramétrés qui s’adaptent à des contextes particuliers

Les prompts prennent en charge la substitution de variables ; ils peuvent être découverts via `prompts/list` et récupérés avec `prompts/get` :

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Il s’agit d’un texte de modèle donné à titre d’exemple, et non d’un message MCP sur le réseau ni d’une syntaxe
d’interpolation obligatoire. Le serveur implémente la substitution des arguments ; l’utilisateur
choisit généralement un prompt par l’intermédiaire de l’hôte.

#### Outils

Les **outils** sont des fonctions exécutables dont un modèle peut proposer l’utilisation. L’hôte applique les règles et vérifie le consentement, puis son client MCP envoie l’appel au serveur. Les outils représentent les « verbes » de l’écosystème MCP :

- **Fonctions exécutables** : opérations distinctes que les modèles peuvent appeler avec des paramètres spécifiques
- **Intégration de systèmes externes** : appels d’API, requêtes de base de données, opérations sur des fichiers, calculs
- **Identité unique** : chaque outil a un nom, une description et un schéma de paramètres distincts
- **Entrées/sorties structurées** : les outils acceptent des paramètres validés et renvoient des réponses structurées et typées
- **Capacités d’action** : permettent aux modèles d’effectuer des actions concrètes et de récupérer des données en direct

Les outils sont définis avec JSON Schema pour valider les paramètres, découverts via `tools/list` et exécutés avec `tools/call`. Ils peuvent également inclure des **icônes** comme métadonnées supplémentaires pour améliorer leur présentation dans l’interface utilisateur.

**Annotations des outils** : les outils prennent en charge des annotations de comportement (par exemple, `readOnlyHint`, `destructiveHint`) qui décrivent le comportement prévu. Ce sont des indications non fiables, et non des autorisations ou une preuve d’innocuité.

Cette définition conceptuelle d’un outil constitue une donnée de protocole, et non un appel d’enregistrement du SDK :

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Le serveur valide les arguments et applique, dans son implémentation, les valeurs par défaut des arguments omis ;
une annotation `default` de JSON Schema ne renseigne pas les valeurs.
Lors de l’adaptation d’outils MCP pour un fournisseur de modèles, préservez le
`inputSchema` complet, y compris `$defs`, les références et les mots-clés de composition. Ne le
reconstruisez pas à partir de `properties` et `required` uniquement. Si le fournisseur ne
prend pas en charge une fonctionnalité du schéma, signalez cette limite plutôt que de supprimer
silencieusement des contraintes. Conservez la validation côté serveur même si l’hôte valide également.
Consultez les dernières [règles de schéma des outils](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitives du client

Dans le Model Context Protocol (MCP), les **clients** peuvent exposer des primitives permettant aux serveurs de demander des capacités supplémentaires à l’application hôte. Ces primitives côté client permettent de créer des implémentations de serveur plus riches et interactives, qui peuvent accéder aux capacités des modèles d’IA et aux interactions des utilisateurs.

### Échantillonnage

> **Obsolète dans MCP `2026-07-28` :** l’échantillonnage reste disponible pour
> des raisons de compatibilité, mais les nouvelles implémentations devraient s’intégrer directement à une API
> de fournisseur de LLM. Il peut être supprimé dans la première révision de spécification
> publiée le 28 juillet 2027 ou après cette date. Consultez
> [Modifications apportées à MCP : la spécification 2026-07-28](./mcp-2026-07-28.md).

L’**échantillonnage** permet aux serveurs de demander des complétions de modèle de langage à l’application d’IA du client. Cette primitive permet aux serveurs d’accéder aux capacités d’un LLM sans intégrer leurs propres dépendances de modèle :

- **Accès indépendant du modèle** : les serveurs peuvent demander des complétions sans intégrer de SDK LLM ni gérer l’accès aux modèles
- **IA limitée à la requête** : un serveur peut demander une complétion lors du traitement d’une requête client prise en charge, sous réserve des règles de l’hôte
- **Interactions LLM récursives** : prend en charge les scénarios complexes où les serveurs ont besoin de l’aide de l’IA pour le traitement
- **Génération de contenu dynamique** : permet aux serveurs de créer des réponses contextuelles à l’aide du modèle de l’hôte
- **Prise en charge de l’appel d’outils** : les serveurs peuvent inclure les paramètres `tools` et `toolChoice` afin que le modèle du client puisse appeler des outils pendant l’échantillonnage

Dans cette révision, l’échantillonnage de compatibilité intègre `sampling/createMessage` dans
un `InputRequiredResult` ; il ne s’agit pas d’un RPC indépendant du serveur vers le client.

### Roots

> **Obsolète dans MCP `2026-07-28` :** Roots reste disponible pour des raisons de
> compatibilité, mais les nouvelles implémentations devraient transmettre les répertoires ou les fichiers via
> paramètres d'outil, URI de ressources ou configuration du serveur. Les racines peuvent être
> supprimées dans la première révision de la spécification publiée le ou après le 28
> juillet 2027. Voir
> [What's Changed in MCP: The 2026-07-28 Specification](./mcp-2026-07-28.md).

**Les racines** fournissent aux clients un moyen standardisé d'identifier les
emplacements du système de fichiers pertinents pour les serveurs :

- **Indications sur le système de fichiers** : identifient les répertoires et les fichiers pertinents pour la requête
- **Autorisation distincte** : n'accordent pas d'accès et ne définissent pas de frontière de sécurité
- **Capacité par requête** : les clients annoncent la prise en charge des racines dans les métadonnées de la requête
- **Identification par URI** : les racines utilisent des URI `file://` pour identifier les répertoires et les fichiers accessibles

Dans MCP `2026-07-28`, un serveur demande `roots/list` via un
`InputRequiredResult` pendant le traitement d'une requête prise en charge du client. Le client
renvoie les racines lorsqu'il réessaie cette requête initiale.

### Sollicitation

**La sollicitation** permet aux serveurs de demander des informations supplémentaires ou une confirmation aux utilisateurs par le biais de l'interface du client :

- **Demandes de saisie utilisateur** : les serveurs peuvent demander des informations supplémentaires lorsqu'elles sont nécessaires à l'exécution d'un outil
- **Boîtes de dialogue de confirmation** : demander l'approbation de l'utilisateur pour des opérations sensibles ou ayant des conséquences importantes
- **Flux de travail interactifs** : permettre aux serveurs de créer des interactions utilisateur étape par étape
- **Collecte dynamique de paramètres** : recueillir les paramètres manquants ou facultatifs pendant l'exécution d'un outil

La sollicitation utilise la méthode `elicitation/create` dans un
`InputRequiredResult` pour recueillir les saisies de l'utilisateur par l'intermédiaire de l'interface du client.
L'hôte doit annoncer la capacité de sollicitation pertinente. Il peut refuser
ou annuler, et le serveur ne doit pas supposer qu'une nouvelle tentative aura lieu. La sollicitation par formulaire
ne doit pas recueillir de mots de passe, de jetons ni d'autres identifiants sensibles.

**Sollicitation en mode URL** : les serveurs peuvent demander une interaction Web hors bande.
L'hôte présente la destination à l'utilisateur pour examen ; le fait de terminer cette interaction
ne constitue pas en soi une autorisation d'effectuer une action d'outil sans rapport. Dans cette
révision, le client prend connaissance du résultat en réessayant la requête initiale, et non
par le biais de `notifications/elicitation/complete`.

### Journalisation

> **Obsolète dans MCP `2026-07-28` :** la journalisation reste disponible pour
> assurer la compatibilité, mais les nouvelles implémentations devraient utiliser `stderr` avec stdio et
> OpenTelemetry pour une observabilité structurée. La journalisation peut être supprimée
> dans la première révision de la spécification publiée le ou après le 28 juillet 2027. Voir
> [What's Changed in MCP: The 2026-07-28 Specification](./mcp-2026-07-28.md).

**La journalisation** permet aux serveurs d'envoyer aux clients des messages de journal structurés à des fins de débogage, de surveillance et de visibilité opérationnelle :

- **Aide au débogage** : permettre aux serveurs de fournir des journaux d'exécution détaillés pour le dépannage
- **Surveillance opérationnelle** : envoyer aux clients des mises à jour d'état et des métriques de performance
- **Rapport d'erreurs** : fournir un contexte détaillé sur les erreurs et des informations de diagnostic
- **Pistes d'audit** : créer des journaux complets des opérations et décisions du serveur

La journalisation de compatibilité nécessite `io.modelcontextprotocol/logLevel` dans le
`_meta` de la requête d'origine ; sans cela, le serveur ne doit pas émettre de
`notifications/message`. `logging/setLevel` a été supprimé. N'écrivez jamais de journaux de diagnostic
sur stdout d'un serveur stdio, réservé aux messages du protocole.

## Flux d'informations dans MCP

Le protocole de contexte des modèles (MCP) définit un flux d'informations structuré entre les hôtes, les clients, les serveurs et les modèles. Comprendre ce flux permet de clarifier la manière dont les requêtes des utilisateurs sont traitées et dont les outils et données externes sont intégrés aux réponses du modèle.

- **L'hôte crée un client**
  L'hôte crée un client de protocole pour un serveur à l'aide de stdio ou de HTTP diffusible, les deux transports standard. Les transports personnalisés nécessitent un accord explicite ; WebSocket n'est pas un transport MCP standard.

- **Découverte de la version et des capacités**
  Le client peut appeler `server/discover` pour connaître les versions et les capacités prises en charge par le serveur. Chaque requête contient sa version et les capacités du client dans `_meta` ; aucune négociation d'initialisation n'établit de session.

- **Requête de l'utilisateur**  
  L'utilisateur interagit avec l'hôte (par exemple, en saisissant une invite ou une commande). L'hôte coordonne la conversation avec le modèle ; le client MCP ne remplace pas l'hôte et n'appelle pas le modèle en son nom.

- **Utilisation de ressources ou d'outils**  
  - Le client peut demander au serveur davantage de contexte ou de ressources (tels que des fichiers, des entrées de base de données ou des articles de base de connaissances) afin d'enrichir la compréhension du modèle.
  - Si le modèle propose un outil (par exemple, pour récupérer des données ou effectuer un calcul), l'hôte vérifie les autorisations et toute approbation requise avant que son client n'envoie le nom et les arguments au serveur.

- **Exécution par le serveur**  
  Le serveur reçoit la requête de ressource ou d'outil, exécute les opérations nécessaires (par exemple, exécuter une fonction, interroger une base de données ou récupérer un fichier) et renvoie les résultats au client dans un format structuré.

- **Génération de la réponse**  
  Le client renvoie le résultat du protocole à l'hôte. L'hôte considère le contenu du serveur comme des données non fiables et décide de ce qu'il inclut dans l'interaction avec le modèle.

- **Présentation des résultats**  
  L'hôte présente à l'utilisateur la réponse du modèle et les résultats pertinents des outils ou des ressources. MCP ne normalise ni l'API du fournisseur du modèle ni l'interface utilisateur de l'hôte.

Ce flux permet à MCP de prendre en charge des applications d'IA avancées, interactives et sensibles au contexte, en connectant harmonieusement les modèles à des outils et des sources de données externes.

## Architecture et couches du protocole

MCP se compose de deux couches architecturales distinctes qui fonctionnent ensemble pour fournir un cadre de communication complet :

### Couche de données

La **couche de données** implémente le protocole MCP de base en s'appuyant sur **JSON-RPC 2.0**. Cette couche définit la structure des messages, leur sémantique et les modèles d'interaction :

#### Composants principaux

- **Protocole JSON-RPC 2.0** : toutes les communications utilisent un format de message JSON-RPC 2.0 standardisé pour les appels de méthode, les réponses et les notifications
- **Gestion des versions et découverte** : déclare la version du protocole et les capacités du client par requête ; `server/discover` expose les capacités prises en charge par le serveur
- **Primitives du serveur** : permettent aux serveurs de fournir les fonctionnalités de base par le biais d'outils, de ressources et d'invites
- **Saisie client** : utilise MRTR pour la sollicitation utilisateur (demande d'informations supplémentaires) ; l'échantillonnage et les racines restent des fonctionnalités de compatibilité obsolètes
- **Notifications** : distingue les abonnements facultatifs aux changements de la progression liée aux requêtes

#### Fonctionnalités clés

- **Négociation de la version du protocole** : utilise une gestion des versions basée sur la date (AAAA-MM-JJ) pour assurer la compatibilité
- **Découverte des capacités** : les clients peuvent découvrir les capacités du serveur et déclarer les leurs dans chaque requête
- **État explicite de l'application** : l'état est adressé au moyen d'arguments ordinaires, tels qu'une référence de panier créée par le serveur, et non par des sessions de protocole cachées ; une référence ne remplace jamais l'autorisation

### Couche de transport

La **couche de transport** gère les canaux de communication, le cadrage des messages et l'authentification entre les participants MCP :

#### Mécanismes de transport pris en charge

1. **Transport STDIO** :
   - Utilise JSON délimité par des sauts de ligne sur l'entrée/sortie standard pour la communication directe entre processus
   - Convient aux processus locaux sur la même machine, sans écouteur HTTP
   - Couramment utilisé pour les implémentations locales de serveurs MCP

2. **Transport HTTP diffusible** :
   - Utilise HTTP POST pour les messages du client au serveur  
   - Renvoie soit du JSON, soit une réponse Server-Sent Events (SSE) limitée à une requête, c'est-à-dire un flux d'événements sur HTTP ; les clients HTTP doivent prendre en charge les deux
   - Permet la communication avec des serveurs distants sur des réseaux
   - Utilise la spécification d'autorisation OAuth de MCP pour les serveurs distants protégés
   - Ne comporte aucun flux d'événements GET autonome ; les changements auxquels on s'est abonné utilisent un flux de réponse POST `subscriptions/listen`

#### Abstraction du transport

La couche de transport fait abstraction des détails de communication pour la couche de données, ce qui permet d'utiliser le même format de message JSON-RPC 2.0 avec tous les mécanismes de transport. Cette abstraction permet aux applications de passer sans difficulté des serveurs locaux aux serveurs distants.

### Considérations de sécurité

Les implémentations MCP doivent respecter plusieurs principes de sécurité essentiels afin de garantir des interactions sûres et fiables dans toutes les opérations du protocole :

- **Consentement et contrôle de l'utilisateur** : les utilisateurs doivent donner leur consentement explicite avant tout accès aux données ou toute exécution d'opération. Ils doivent pouvoir contrôler clairement les données partagées et les actions autorisées, grâce à des interfaces utilisateur intuitives permettant d'examiner et d'approuver les activités.

- **Confidentialité des données** : les données utilisateur ne devraient être exposées qu'avec un consentement explicite et doivent être protégées par des contrôles d'accès appropriés. Les implémentations MCP doivent empêcher les transmissions de données non autorisées et garantir le respect de la confidentialité dans toutes les interactions.

- **Sécurité des outils** : rendre visibles les outils disponibles et leurs appels, permettre aux utilisateurs de les refuser et demander confirmation pour les opérations sensibles ou lourdes de conséquences. MCP n'impose pas de boîte de dialogue de confirmation distincte pour chaque appel. L'autorisation côté serveur reste obligatoire même si un hôte a approuvé l'appel.

Il s'agit de responsabilités liées à l'implémentation, et non de garanties fournies par le simple
fait d'utiliser MCP. Pour HTTP, validez `Origin`, liez les écouteurs de développement locaux à
l'interface de bouclage et authentifiez les requêtes protégées. Consultez les
[exigences de sécurité du transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Exemples de code : composants clés

Ces serveurs stdio complets exposent un outil `add`. L'arithmétique rend l'exemple
déterministe : aucune API météo, aucun identifiant et aucun compte de fournisseur de modèles ne sont nécessaires.
Chaque SDK gère le cadrage, la découverte, les métadonnées par requête et les enveloppes de résultats.
Utilisez un client configuré pour MCP `2026-07-28`, et non un client uniquement compatible avec `initialize`.
Il s'agit d'implémentations de référence, et non de prérequis pour l'exercice conceptuel.
Pour une configuration guidée, suivez plutôt la
[première leçon sur les serveurs](../03-GettingStarted/01-first-server/README.md) ;
elle fournit l'environnement et le processus de test.

### .NET : attributs et injection de dépendances

Avec le SDK .NET 10, créez un projet console et ajoutez les packages épinglés :

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Remplacez `Program.cs` par :

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Compilez avec `dotnet build`. Configurez votre client MCP pour lancer `dotnet` avec
le chemin compilé de `ConceptsServer.dll` comme argument. Utilisez le fichier DLL compilé
plutôt que `dotnet run` afin que la sortie de compilation ne puisse pas corrompre stdout.
Les attributs décrivent l'outil ; l'hôte générique .NET l'enregistre et gère
l'arrêt du processus serveur. Cette abstraction d'hébergement .NET n'est pas l'hôte IA
décrit plus haut dans la leçon.
La version explicite du protocole rejette l'initialisation héritée.

Sources : [démarrage rapide du SDK C# v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
et [option de version du protocole](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java : fonctionnalités modernes du serveur

Le SDK Java sépare le protocole moderne en
`io.modelcontextprotocol.modern`. Une fonctionnalité d'outil fournit à la fois une opération de liste
et une recherche par nom ; le transport sert le protocole sans négociation
d'initialisation.

Avec JDK 25 et Maven, créez un répertoire de projet vide et placez-y ce
`pom.xml` :

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Créez les répertoires `src/main/java` dans le projet, puis enregistrez ceci sous
`src/main/java/AddServer.java` :

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Compilez la classe et copiez ses dépendances d'exécution :

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Configurez votre client pour lancer `java` avec les arguments `-cp`,
`target/classes;target/dependency/*` et `AddServer`, en utilisant le répertoire du projet
comme répertoire de travail. Sous Linux et macOS, utilisez `:` au lieu de
`;` comme séparateur du chemin de classes. La fonctionnalité valide les arguments avant l'exécution du
gestionnaire. Maintenez le processus en vie avec `start().block()` jusqu'à la fermeture de stdin.

Pour un projet Java basé sur un framework et des instructions de compilation, utilisez la
[solution Java de la première leçon sur les serveurs](../03-GettingStarted/01-first-server/solution/java/README.md).
Sources : [exemple de serveur stdio moderne](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
et [fonctionnalité d'outil validée](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python : annotations de type et décorateurs

Utilisez Python 3.13.17 et le package officiel `mcp`, et non le package tiers
distinct `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Exécutez la commande d'installation avec une version récente de pip prenant en charge `--python`, ou
activez `.venv` et exécutez `python -m pip install "mcp==2.3.0"`.
Enregistrez ceci sous `server.py` :

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Configurez votre client pour lancer l'interpréteur Python de l'environnement virtuel
avec le chemin absolu de `server.py`. Les annotations de type génèrent le schéma des arguments ;
le décorateur enregistre la fonction. Ce serveur prend en charge les requêtes modernes ;
le SDK prend également en charge les clients hérités. Configurez donc explicitement votre client pour
`2026-07-28` lors de la vérification de cette leçon.

Source : [serveur minimal du SDK Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
et [implémentation du serveur](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript : schémas et fabrique de serveur

Utilisez Node.js 26.14.0. Dans un répertoire vide, installez le package de serveur
modulaire et Zod :

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Enregistrez ceci sous `server.mjs` (l'extension `.mjs` active les modules ES) :

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Configurez votre client pour lancer `node` avec le chemin absolu de `server.mjs`.
`registerTool` associe un schéma validé à son implémentation.
`serveStdio` sélectionne le comportement de service moderne ; connecter directement un serveur à
`StdioServerTransport` constitue la méthode héritée dans ce SDK, même si une version est
configurée. `legacy: "reject"` empêche tout repli accidentel.

Sources : [exemples d'enregistrement du SDK TypeScript v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
et [point d'entrée stdio moderne](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Essayez la même opération dans plusieurs langages

Si vous avez déjà configuré un client moderne, envoyez `server/discover`, puis `tools/list`, et appelez `add`
avec `{"a": 2, "b": 3}`. Le résultat devrait représenter `5`. Les SDK peuvent encapsuler un
résultat primitif différemment ; examinez donc `content` et, le cas échéant,
`structuredContent` plutôt que de supposer que tous les SDK renvoient un texte identique.
Envoyez également un argument non numérique et vérifiez qu'il provoque un échec plutôt que de produire
une somme valide. Examinez les versions prises en charge indiquées par la découverte et les
métadonnées de la requête réelle : un processus en cours d'exécution ne prouve pas à lui seul quel protocole il utilise.

Les quatre serveurs intégrés utilisent stdio et attendent une entrée du client ; en exécuter un
dans un terminal ordinaire n'affiche pas de réponse de conversation. Réservez stdout exclusivement
aux messages MCP et utilisez stderr pour les diagnostics. Si le client ne parvient pas à démarrer le
serveur, vérifiez l'exécutable et le chemin absolu du script ou de la DLL, son répertoire de
travail et la version installée du SDK. Si la découverte échoue, vérifiez que le
client utilise `2026-07-28` plutôt que l'ancienne négociation d'initialisation.
Examinez stderr du serveur plutôt que de supposer qu'un processus en cours d'exécution
répond. Pour créer un client pas à pas, consultez la
[leçon sur les clients](../03-GettingStarted/02-client/README.md).

## Sécurité et autorisation

MCP comprend plusieurs concepts et mécanismes intégrés pour gérer la sécurité et l'autorisation dans l'ensemble du protocole :

1. **Contrôle des autorisations des outils** :  
  Les clients peuvent préciser les outils qu'un modèle peut utiliser pour chaque requête ou flux de travail.
  Cela réduit l'exposition accidentelle au modèle, mais ne constitue pas un contrôle d'accès
  côté serveur. Le serveur doit autoriser indépendamment l'appelant à chaque requête.

2. **Authentification** :  
  Les serveurs distants protégés suivent la spécification d'autorisation OAuth de MCP.
  Validez les jetons au porteur pour la ressource visée et distinguez
  l'authentification (qui effectue l'appel) de l'autorisation (ce que cette personne peut faire).

3. **Validation** :  
  Chaque outil définit les types et les contraintes attendus, et le serveur doit valider
  les arguments avant l'exécution. La validation du schéma ne suffit pas à empêcher les injections :
  utilisez des requêtes de base de données paramétrées, des API de sous-processus sûres et des limites
  de chemin explicites dans l'implémentation.

4. **Limitation du débit** :  
  Pour éviter les abus et garantir une utilisation équitable des ressources du serveur, les serveurs MCP peuvent
  limiter le débit des appels d'outils et de l'accès aux ressources. Les limites peuvent
  s'appliquer par utilisateur, identifiant, opération ou globalement.

En combinant ces mécanismes, MCP fournit une base sécurisée pour intégrer les modèles de langage aux outils et aux sources de données externes, tout en donnant aux utilisateurs et aux développeurs un contrôle précis sur l'accès et l'utilisation.

## Messages du protocole et flux de communication

Les communications MCP utilisent des messages **JSON-RPC 2.0** structurés pour faciliter des interactions claires et fiables entre les hôtes, les clients et les serveurs. Le protocole définit des modèles de messages spécifiques pour différents types d'opérations :

### Types de messages principaux

#### Métadonnées des requêtes et découverte

- **Métadonnées par requête** : Chaque requête `2026-07-28` est autonome.
  La version du protocole et les capacités du client dans `_meta` sont obligatoires. L'identité
  du client (`clientInfo`) est recommandée : les exemples de ce cours l'envoient par
  convention et acceptent les requêtes qui ne la contiennent pas. Ces trois éléments sont des déclarations
  du client, et non une authentification ; n'autorisez jamais une requête sur
  leur seule base. L'étape `identity-is-optional` dans la
  [transcription des échanges 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  teste ce comportement.
- **Requête `server/discover`** : Récupère les versions de protocole prises en charge, l'identité
  du serveur, ses capacités et ses extensions lorsque le client en a besoin.
- **En-têtes HTTP en streaming** : Les requêtes HTTP incluent `MCP-Protocol-Version` et
  `Mcp-Method` ; `tools/call`, `resources/read` et `prompts/get` incluent également
  `Mcp-Name`, correspondant à `name` du corps ou à `uri` de la ressource. L'en-tête du protocole
  doit correspondre aux métadonnées de version du corps.

La négociation `initialize`/`notifications/initialized` et les identifiants de session au niveau du protocole appartiennent
aux révisions antérieures du protocole et ne font pas partie de MCP `2026-07-28`.

#### Messages de découverte

- **Requête `tools/list`** : Découvre les outils disponibles sur le serveur
- **Requête `resources/list`** : Répertorie les ressources disponibles (sources de données)
- **Requête `prompts/list`** : Récupère les modèles de prompts disponibles

#### Messages d'exécution

- **Requête `tools/call`** : Exécute un outil spécifique avec les paramètres fournis
- **Requête `resources/read`** : Récupère le contenu d'une ressource spécifique
- **Requête `prompts/get`** : Récupère un modèle de prompt avec des paramètres facultatifs

#### Requêtes de saisie côté client

- **`elicitation/create`** : Le serveur demande une saisie utilisateur via l'interface
  du client pendant le traitement d'une requête client.
- **`sampling/createMessage`** : Requête obsolète du serveur pour une complétion LLM.
- **`roots/list`** : Requête obsolète du serveur pour les racines du système de fichiers du client.

Avec `2026-07-28`, les requêtes de saisie du serveur vers le client utilisent le modèle
`InputRequiredResult` à plusieurs allers-retours plutôt qu'une session persistante.

#### Messages de notification

Les notifications de modification nécessitent une requête `subscriptions/listen` prise en charge avec
le filtre d'abonnement correspondant et un accusé de réception. Elles ne sont pas diffusées
à tous les clients connectés :

- **`notifications/tools/list_changed`** : Le serveur informe le client des modifications des outils
- **`notifications/resources/list_changed`** : Le serveur informe le client des modifications des ressources  
- **`notifications/prompts/list_changed`** : Le serveur informe le client des modifications des prompts

`notifications/progress` associé à une requête nécessite un jeton de progression fourni par le
client et reste associé à sa requête d'origine, et non au
flux d'abonnement aux modifications. Les résultats achevés et pouvant être mis en cache des opérations de découverte, de liste et
de lecture de ressources nécessitent `ttlMs` et `cacheScope` ; utilisez la durée de fraîcheur annoncée
et isolez les caches privés selon le contexte d'autorisation, et non simplement selon
l'utilisateur. Ne mettez pas en cache les résultats intermédiaires MRTR ni les résultats de nouvelles tentatives contenant
`inputResponses` ou `requestState`. Consultez
[les abonnements](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
et [la mise en cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Structure des messages

Tous les messages MCP suivent le format JSON-RPC 2.0 avec :

- **Messages de requête** : Incluent `id` et `method` ; les requêtes MCP modernes exigent également `params._meta`, même si JSON-RPC de base rend `params` facultatif
- **Messages de réponse** : Incluent `id` et soit `result`, soit `error`  
- **Messages de notification** : Incluent `method` et éventuellement `params` (aucun `id` ni aucune réponse attendue)

Les objets de résultat réussi nécessitent également `resultType` : `"complete"` pour un résultat
final ou `"input_required"` pour un résultat intermédiaire MRTR. Ne considérez un
`resultType` absent comme `"complete"` que si le serveur utilise une révision antérieure
du protocole ; un serveur 2026-07-28 DOIT l'envoyer. Un client DOIT considérer une
valeur `resultType` qu'il ne reconnaît pas comme invalide. Les erreurs de protocole
utilisent un `error` JSON-RPC ; un échec d'exécution d'outil peut à la place être un résultat
d'outil achevé avec `isError: true`. Ne considérez aucun des deux comme un résultat réussi.

Cette communication structurée garantit des interactions fiables, traçables et extensibles, prenant en charge des scénarios avancés comme les mises à jour en temps réel, le chaînage d'outils et une gestion robuste des erreurs.

### Extension Tasks

Dans MCP `2026-07-28`, Tasks est une extension officielle plutôt qu'une fonctionnalité
expérimentale du protocole de base. Elle utilise un cycle de vie repensé pour `tasks/get`, `tasks/update` et
`tasks/cancel` ; `tasks/list` a été supprimé. L'API expérimentale
Tasks `2025-11-25` n'est pas rétrocompatible avec cette extension. Consultez
[Les changements dans MCP : la spécification du 2026-07-28](./mcp-2026-07-28.md).

**Tasks** fournit des mécanismes d'exécution durables pour la récupération différée des résultats et
le suivi de l'état :

- **Opérations de longue durée** : Suivre les calculs coûteux, l'automatisation des flux de travail et le traitement par lots
- **Résultats différés** : Interroger l'état des tâches et récupérer les résultats lorsque les opérations sont terminées
- **Suivi de l'état** : Surveiller la progression des tâches à travers les états définis du cycle de vie
- **Opérations à plusieurs étapes** : Prendre en charge des flux de travail complexes couvrant plusieurs interactions

Tasks encapsule les requêtes MCP standard pour permettre des modes d'exécution asynchrone pour les opérations qui ne peuvent pas se terminer immédiatement.

## Points clés à retenir

- **Architecture** : MCP utilise une architecture client-serveur dans laquelle les hôtes gèrent plusieurs connexions de clients aux serveurs
- **Participants** : L'écosystème comprend des hôtes (applications d'IA), des clients (connecteurs de protocole) et des serveurs (fournisseurs de capacités)
- **Mécanismes de transport** : La communication prend en charge stdio (local) et
  HTTP en streaming (distant) ; `2026-07-28` supprime le flux d'événements GET autonome
- **Primitives principales** : Les serveurs exposent des outils (fonctions exécutables), des ressources (sources de données) et des prompts (modèles)
- **Primitives du client** : Elicitation permet la saisie utilisateur, tandis que Sampling et
  Roots ne sont conservés que comme fonctionnalités de compatibilité obsolètes
- **Extensions** : L'extension officielle Tasks fournit des mécanismes d'exécution
  durables pour les opérations de longue durée
- **Fondement du protocole** : Basé sur JSON-RPC 2.0 avec des versions fondées sur des dates
  (actuelle : `2026-07-28`)
- **Fonctionnalités en temps réel** : Prend en charge les abonnements volontaires aux modifications et les notifications de progression associées aux requêtes
- **La sécurité avant tout** : Le consentement explicite de l'utilisateur, la protection des données et un transport sécurisé sont des exigences fondamentales

## Exercice

Entraînez-vous sans rien installer :

1. Un utilisateur demande à un assistant d'additionner 2 et 3. Identifiez l'hôte, le client, le serveur,
   l'outil, l'entrée et le résultat dans ce scénario.
2. Nommez une action que l'hôte devrait entreprendre avant un appel d'outil ayant des conséquences importantes.
3. Concevez un outil utile dans votre domaine. Indiquez son nom, ses paramètres d'entrée,
   sa sortie attendue et une situation dans laquelle un modèle pourrait le suggérer.

**Vérifiez votre travail :** L'application d'assistant est l'hôte, son composant MCP
est le client et le programme de calculatrice est le serveur. Son outil `add`
reçoit `2` et `3` et renvoie `5`. L'hôte devrait présenter l'action et demander
confirmation lorsqu'elle est sensible ou lourde de conséquences ; le serveur doit
toujours autoriser la requête. La réponse pour votre propre outil variera.

---

## Prochaines étapes

Passez à [la révision du 2026-07-28](./mcp-2026-07-28.md) pour comprendre
le modèle de requête actuel et reconnaître les exemples plus anciens. Créez ensuite un
[premier serveur](../03-GettingStarted/01-first-server/README.md). La
[leçon sur la sécurité](../02-Security/README.md) suit la séquence pratique
d'introduction.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->