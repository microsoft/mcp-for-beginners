# Glossaire MCP

Utilisez ce glossaire lorsqu’un terme vous est inconnu, puis revenez au
[guide d’étude](../study_guide.md) ou à [l’introduction](./README.md).
Les définitions décrivent MCP, et non l’interface d’une application hôte en particulier.
Les trois dernières entrées désignent des produits Microsoft Foundry et un modèle de cours.

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Les références au protocole ci-dessous ont été vérifiées le 3 décembre 2026.

## Trouver un terme

[MCP](#model-context-protocol-mcp), [Hôte](#host), [Client](#client),
[Serveur](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Outil](#tool), [Ressource](#resource), [Invite](#prompt),
[Contexte](#context), [Transport](#transport), [stdio](#stdio),
[HTTP diffusible](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schéma](#schema), [SDK](#software-development-kit-sdk),
[Découverte](#discovery), [Capacité](#capability),
[Métadonnées de requête](#request-metadata), [Type de résultat](#result-type),
[Sans état](#stateless), [Demande d’informations](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Extension](#extension),
[Tâche](#task), [Authentification](#authentication),
[Autorisation](#authorization), [OAuth](#oauth), [Jeton](#access-token),
[Portée](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Injection de prompt](#prompt-injection), [Annotation d’outil](#tool-annotation),
[Pagination](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Plongement](#embedding), [Racines](#roots), [Échantillonnage](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Pont MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Un protocole ouvert permettant d’échanger du contexte et d’invoquer des capacités entre
des applications et des serveurs. MCP normalise la frontière client/serveur, et non l’
API utilisée pour appeler un modèle. Commencez par [l’introduction](./README.md).

## Hôte

L’application qui coordonne l’interface utilisateur, l’accès au modèle, les autorisations
et les clients MCP. Par exemple, un éditeur peut être un hôte. L’hôte décide s’il faut
envoyer un appel d’outil proposé par un modèle ; le modèle n’est pas lui-même le client MCP.

## Client

Un composant de protocole créé par un hôte pour communiquer avec un serveur MCP.
Un hôte peut gérer plusieurs clients, chacun associé à un serveur différent.
Découvrez cette distinction dans [les concepts fondamentaux](../01-CoreConcepts/README.md).

## Serveur

Un processus local ou un service distant qui expose des capacités MCP, telles que des outils,
des ressources et des prompts. Un serveur de calculatrice peut proposer un outil `add` sans
exécuter de LLM. Essayez le [premier serveur](../03-GettingStarted/01-first-server/README.md).

## Grand modèle de langage (LLM)

Un modèle qui traite et génère du langage. Une application peut fournir à un LLM
des descriptions d’outils et lui demander de proposer des appels. L’application contrôle toujours
l’exécution et les résultats qui sont partagés avec le modèle.

## Agent

Un flux de travail applicatif qui utilise un modèle pour aider à choisir des actions en vue d’un objectif.
Un agent peut utiliser des outils MCP, mais MCP ne définit pas sa boucle de planification et ne
lui accorde pas automatiquement l’autorisation d’agir.

## Outil

Une opération nommée qu’un client peut invoquer avec des arguments structurés, comme
`add(a, b)` ou une recherche de documents. Les outils peuvent avoir des effets secondaires. Un schéma d’entrée
décrit les arguments valides ; il n’établit pas l’autorisation de les exécuter.

## Ressource

Données exposées par un serveur via un URI, comme un document ou un schéma de base de données.
Un modèle de ressource décrit une famille d’URI comportant des paramètres. Connaître l’URI d’une
ressource n’accorde pas l’accès à son contenu.

## Prompt

Dans l’usage courant de l’IA, entrée ou instructions fournies à un modèle. Un **prompt MCP**
est un modèle de message réutilisable fourni par un serveur et qu’un client peut récupérer,
éventuellement avec des arguments. Récupérer un prompt ne fait pas, en soi, appel à un modèle.
Comparez [les outils, les ressources et les prompts](../04-PracticalImplementation/README.md).

## Contexte

Informations fournies pour aider un modèle ou une application à effectuer une tâche, comme un
extrait de document ou un résultat d’outil. Le contexte n’est pas automatiquement fiable et
ne remplace pas les autorisations. Découvrez le
[contexte explicite](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transport

Le mécanisme qui transporte les messages du protocole. MCP définit les liaisons stdio et HTTP diffusible ;
toutes deux transportent la même sémantique fondamentale des messages. Consultez la
[présentation des transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) officielle.

## stdio

Entrée standard et sortie standard, utilisées pour échanger des messages avec un
sous-processus lancé par le client. Envoyez les journaux de diagnostic vers l’erreur standard (`stderr`),
et non vers la sortie standard du protocole (`stdout`). Essayez la
[leçon sur stdio](../03-GettingStarted/05-stdio-server/README.md).

## HTTP diffusible

Le transport HTTP standard pour MCP. Chaque message est une requête HTTP POST envoyée à un point de
terminaison MCP ; une réponse peut être au format JSON ou un flux SSE associé à la requête. Il ne
nécessite pas de session de protocole MCP. Essayez
[la diffusion HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Événements envoyés par le serveur (SSE)

Un format de réponse HTTP permettant de diffuser des événements depuis un serveur. HTTP diffusible
peut utiliser le formatage SSE ; ce n’est pas la même chose que le transport HTTP+SSE obsolète.
Une réponse SSE ne prouve pas qu’un modèle diffuse du texte généré.

## JSON-RPC

Un format de message structuré pour les requêtes, les réponses, les erreurs et les notifications.
MCP utilise JSON-RPC 2.0. Une requête possède un ID afin que sa réponse puisse être associée ; une
notification n’attend pas de réponse.

## Schéma

Une description lisible par machine d’une structure de données. Les schémas d’entrée des outils utilisent
JSON Schema pour décrire les arguments, comme les propriétés requises et les types numériques.
La validation vérifie la forme, et non si une opération est autorisée.

## Kit de développement logiciel (SDK)

Une bibliothèque et des outils complémentaires permettant d’implémenter un client ou un serveur dans un
langage de programmation. Les versions des packages SDK et les révisions de la spécification MCP
sont des identifiants différents. Vérifiez séparément les dépendances de l’exemple et la révision du
protocole prise en charge dans [Bien démarrer](../03-GettingStarted/README.md).

## Découverte

Détermination des versions et des capacités annoncées par un serveur via
`server/discover`. La découverte n’est pas une authentification, et la prise en charge annoncée ne constitue pas
une autorisation d’invoquer un outil. Consultez la
[découverte de serveur](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Capacité

Déclaration indiquant qu’un client ou un serveur prend en charge une fonctionnalité. Les clients incluent leurs
capacités dans chaque requête ; les serveurs annoncent les leurs via la découverte.
Une fonctionnalité facultative nécessite la prise en charge correspondante des deux côtés.
Consultez l’[architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture) officielle.

## Métadonnées de requête

Informations de protocole transportées dans les champs `_meta` d’une requête, notamment sa
version et les capacités du client. HTTP diffusible reproduit également certains champs
dans les en-têtes. Les métadonnées ne prouvent pas l’identité de l’appelant.

## Type de résultat

Le champ `resultType` qui identifie le type de résultat de protocole réussi,
par exemple `complete` ou `input_required`. Une erreur JSON-RPC constitue une réponse d’erreur distincte,
et non un résultat réussi. Pour en savoir plus, consultez la
[leçon sur les fonctionnalités du protocole](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Sans état

Chaque requête de protocole est autonome au lieu de dépendre d’une poignée de main
d’initialisation antérieure ou d’une session de protocole. Les applications peuvent tout de même gérer
explicitement l’état, par exemple au moyen de références autorisées. Sans état ne signifie pas que
chaque opération peut être répétée ou qu’il est sûr de la réessayer.

## Demande d’informations

Moyen pour un serveur de demander des informations supplémentaires à l’utilisateur dans le cadre d’une réponse.
L’hôte présente la demande et recueille les informations approuvées. Dans le
protocole actuel, cela utilise le modèle MRTR, et non un rappel serveur non sollicité.

## Requêtes à plusieurs allers-retours (MRTR)

Modèle dans lequel un serveur renvoie `input_required`, le client obtient les
informations demandées, puis réessaie l’opération en fournissant les réponses aux demandes
d’informations et l’état opaque de la requête. La nouvelle requête doit toujours être autorisée.
Consultez la [définition de MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr) officielle.

## Extension

Ajout facultatif à MCP nécessitant une prise en charge explicite des capacités.
Les extensions ne sont pas automatiquement disponibles dans tous les hôtes ou serveurs.
Les tâches et les applications MCP en sont des exemples ; consultez la
[présentation de la spécification](https://modelcontextprotocol.io/specification/2026-07-28).

## Tâche

Dans l’extension facultative Tasks, opération de longue durée représentée par une
référence qu’un client peut utiliser pour vérifier la progression et récupérer un résultat.
Ce n’est pas la même chose qu’un appel d’outil ordinaire ou qu’un exercice du programme de formation.
Lisez les [concepts fondamentaux](../01-CoreConcepts/README.md) avant d’utiliser l’extension.

## Authentification

Établir qui ou quoi effectue une requête. Par exemple, la validation d’un justificatif
peut établir l’identité d’un appelant. Cela diffère de la détermination des opérations
particulières que cette identité est autorisée à effectuer.

## Autorisation

Déterminer ce qu’un appelant authentifié peut consulter ou faire. Appliquez-la à chaque
opération et ressource demandée, et pas uniquement au moment de la connexion.
Commencez par [la sécurité MCP](../02-Security/README.md).

## OAuth

Cadre d’accès délégué utilisant des jetons d’accès. Dans le flux d’autorisation HTTP de MCP,
le serveur MCP est un serveur de ressources protégées et le client MCP obtient des jetons auprès d’un serveur
d’autorisation. OAuth seul n’est pas un protocole de connexion utilisateur ; OpenID Connect ajoute une couche d’identité.

Consultez [l’autorisation MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
et [l’exercice OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Jeton d’accès

Justificatif présenté à un service protégé. Un serveur doit valider le
jeton, notamment son émetteur, son audience prévue, son expiration et les
autorisations applicables. Ne consignez jamais les jetons dans des journaux et ne transmettez jamais à
un autre service un jeton destiné à un service donné pour contourner les règles.

## Portée

Autorisation nommée demandée ou accordée dans le cadre d’un flux d’autorisation.
Une portée limite l’accès ; elle ne remplace pas les vérifications portant sur les données ou
l’opération concernées. Ne demandez que les autorisations nécessaires.

## Clé de preuve pour l’échange de code (PKCE)

Mesure de protection OAuth qui lie l’échange d’un code d’autorisation à un secret
généré par le client, appelé vérificateur de code. La requête d’autorisation envoie un défi
dérivé ; la requête de jeton prouve que le vérificateur est connu.
L’autorisation MCP utilise la méthode de défi S256.

## Jeton Web JSON (JWT)

Format permettant de représenter des déclarations, souvent utilisé pour les jetons d’accès. Un JWT signé
n’est pas fiable simplement parce qu’il peut être décodé : vérifiez sa signature, son émetteur,
son audience, son expiration et les autorisations applicables avant de l’accepter.
Consultez [l’authentification simple](../03-GettingStarted/11-simple-auth/README.md).

## Document de métadonnées d’identifiant client (CIMD)

Document de métadonnées OAuth d’un client récupéré à l’aide d’une URL HTTPS utilisée comme identifiant client.
Le serveur d’autorisation valide le document et les URI de redirection qui y sont
enregistrés. Le document décrit un client ; il n’accorde pas l’accès aux données.
Consultez [l’autorisation MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Enregistrement dynamique du client (DCR)

Mécanisme OAuth permettant d’enregistrer un client par programmation. DCR est obsolète
dans MCP 2026-07-28 ; les nouvelles intégrations devraient utiliser des documents de métadonnées
d’identifiant client ou un préenregistrement, selon le cas. L’
[exemple comparatif](../02-Security/samples/cimd-dcr-auth/README.md)
conserve une ancienne méthode à des fins d’apprentissage, et non comme option par défaut pour les nouveaux travaux.

## Injection de prompt

Contenu non fiable qui tente de détourner un modèle ou une application de ses instructions
prévues. Une page récupérée ou le résultat d’un outil peut contenir ce type de
contenu. Traitez le texte externe comme des données et appliquez les autorisations en dehors du modèle.
Découvrez les [mesures de sécurité](../02-Security/mcp-security-controls.md).

## Annotation d’outil

Indications de métadonnées concernant un outil, comme `readOnlyHint`, `destructiveHint` ou
`idempotentHint`. Ces indications aident un client à expliquer ou à gérer les appels ; elles ne constituent ni
une application des règles de sécurité ni une preuve qu’un outil est sûr.

## Pagination

Renvoi d’une partie limitée d’une liste avec un curseur permettant d’accéder à la page suivante.
Elle limite la taille des réponses et permet aux clients de récupérer le reste délibérément.
Essayez la [pagination](../04-PracticalImplementation/pagination/README.md).

## Génération augmentée par récupération (RAG)

Un modèle d’application qui récupère des informations pertinentes et les fournit à
un modèle avant de générer une réponse. MCP peut exposer des outils de récupération ou des données,
mais ne définit ni ne garantit la qualité d’un pipeline RAG.
Découvrez les [ateliers sur les bases de données et le RAG](../11-MCPServerHandsOnLabs/README.md).

## Embedding

Une représentation numérique du contenu utilisée pour des opérations telles que la recherche
de similarité. La similarité ne prouve ni l’exactitude ni l’autorisation d’accéder à un résultat.
Essayez la [recherche sémantique](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Racines

Une fonctionnalité MCP obsolète permettant de décrire les emplacements pertinents du système de fichiers.
Les racines étaient informatives et ne constituaient pas une limite de contrôle d’accès. Pour les nouveaux développements, transmettez
les chemins approuvés via les arguments des outils, les URI des ressources ou la configuration du serveur,
et appliquez le contrôle d’accès indépendamment.

## Échantillonnage

Une fonctionnalité MCP obsolète grâce à laquelle un serveur pouvait demander à un client de générer
du contenu avec un modèle. Cela ne signifie pas que la génération ordinaire par un modèle est obsolète.
Pour les nouvelles intégrations côté serveur, utilisez une API de fournisseur de modèles explicitement autorisée ;
consultez la [génération directe par un fournisseur](../05-AdvancedTopics/mcp-sampling/README.md).
Le [registre officiel des dépréciations](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
distingue les fonctionnalités obsolètes de celles qui ont été supprimées.

## Foundry Toolkit

Microsoft Foundry Toolkit pour Visual Studio Code : une extension permettant de créer
et de tester des agents, des modèles et des serveurs MCP dans votre éditeur. C’est un
outil de développement, pas un point de terminaison MCP, même s’il peut générer le code de base
d’une [Foundry Toolbox](#foundry-toolbox). Ce n’est pas un [pont MCP](#mcp-bridge).
Essayez la [leçon Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ou consultez la [présentation de Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Un point de terminaison MCP géré dans un projet Microsoft Foundry. Il fournit aux agents un seul
point de terminaison pour de nombreux outils, tels que des serveurs MCP, OpenAPI, A2A et la recherche sur le Web,
et nécessite Azure (ressources payantes). Un outil marqué `require_approval=always`
ne bloque pas `tools/call` ; le code de l’agent doit d’abord demander l’autorisation de l’utilisateur.
La compatibilité avec MCP 2026-07-28 n’a pas été testée
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Comparez [Foundry Toolkit](#foundry-toolkit) et le [pont MCP](#mcp-bridge), ou
consultez la [présentation de Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Pont MCP

Dans ce cours, du code hôte qui propose les outils d’un serveur MCP à un agent Foundry
sous forme d’outils de fonction. L’hôte vérifie une liste d’autorisation, vous demande d’approuver chaque
appel, l’exécute avec un client MCP et renvoie le résultat. Il s’agit d’un modèle utilisé dans le cours,
et non d’un produit Microsoft ; il diffère de
[Foundry Toolbox](#foundry-toolbox) et de [Foundry Toolkit](#foundry-toolkit).
Consultez la [leçon 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
et [l’appel de fonctions Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Poursuivre l’apprentissage

Revenez au [parcours d’apprentissage en cinq étapes](../study_guide.md#five-stage-learning-path)
ou aux [concepts fondamentaux](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->