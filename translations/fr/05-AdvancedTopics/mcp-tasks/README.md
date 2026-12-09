# Extension Tasks : renvoyer une tâche, pas une promesse

Cette leçon porte sur [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Certains appels d’outils prennent plus de temps qu’un client ne devrait attendre. Avec l’extension Tasks,
un serveur peut répondre par une `tools/call` avec un identifiant de tâche au lieu de
renvoyer un résultat. Votre client enregistre cet identifiant, se déconnecte et revient demander le résultat plus tard.
Il peut même revenir après avoir redémarré.

Imaginez une tâche comme un ticket de vestiaire. Vous déposez votre manteau et recevez un
ticket au lieu d’attendre au comptoir. Vous pouvez partir, revenir avec seulement
le ticket et demander si votre manteau est prêt. Mais le ticket ne prouve pas que
le manteau vous appartient : l’employé vérifie donc toujours votre identité.

> [!IMPORTANT]
> Tasks est une extension officielle de **MCP**, et non une partie du protocole de base. La page
> [des extensions](https://modelcontextprotocol.io/extensions/overview)
> la classe comme étant en **bêta**, en route vers le protocole de base (vérifié le 2026-12-04 ; la page
> ne donne pas de date pour cette étape). Les clients et les serveurs ne l’utilisent qu’après
> l’avoir négociée. Le SDK Python 2.3.0 ne fournit aucune implémentation intégrée de Tasks.
> Ses seuls types de tâches sont les anciens types expérimentaux de 2025-11-25. Ce labo
> implémente lui-même le contrat de communication de l’extension, à l’aide des hooks
> d’extension du SDK : `Extension` et `MethodBinding` côté serveur, et `ClientExtension`
> et `ResultClaim` côté client.

## Objectifs d’apprentissage

- Activer explicitement `io.modelcontextprotocol/tasks` pour chaque requête, et montrer qu’un
  serveur n’utilise jamais Tasks pour un client qui ne l’a pas activée.
- Gérer les deux formes de résultat d’un même outil : une réponse immédiate `CallToolResult` et
  une réponse `CreateTaskResult` avec `resultType: "task"`.
- Enregistrer un identifiant de tâche, redémarrer le client et le serveur, puis interroger le même
  identifiant jusqu’à son achèvement avec `tasks/get`.
- Respecter l’intervalle `pollIntervalMs`suggéré par le serveur, et utiliser un délai exponentiel
  avec une part d’aléatoire si le serveur n’en suggère aucun.
- Répondre à une demande d’information en cours de tâche avec `tasks/update`.
- Lire les résultats et les erreurs terminaux, et considérer `tasks/cancel` comme une demande
  plutôt que comme une garantie.
- Refuser l’accès à un identifiant de tâche à un autre appelant.
- Appliquer les règles générales de négociation des extensions de SEP-2133 à toutes les
  extensions, pas seulement à Tasks.

## Prérequis

Terminez [les requêtes sans état](../../03-GettingStarted/17-stateless-core/README.md),
[les requêtes à plusieurs allers-retours](../../03-GettingStarted/18-multi-round-trip/README.md),
et [les fonctionnalités avancées du protocole](../mcp-protocol-features/README.md). La leçon sur
les requêtes à plusieurs allers-retours explique `inputRequests` et `inputResponses`, que
Tasks réutilise.

| Langage | Environnement d’exécution | SDK verrouillé | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solution Python](solution/python/README.md) |

Aucune ressource cloud ni aucun identifiant de modèle ne sont nécessaires. La démo utilise le
transport stdio. Les tests exécutent aussi le serveur sur Streamable HTTP, en
mémoire, avec deux appelants de démonstration. Prévoyez environ 60 à 75 minutes.

## Savoir quand utiliser une tâche

Plusieurs fonctionnalités MCP concernent les opérations qui prennent du temps. Elles répondent à des questions différentes.
questions.

| Mécanisme | Question à laquelle il répond | Durée |
| --- | --- | --- |
| Notifications de progression | « Où en est cette requête ? » | Uniquement tant que le flux de réponse de la requête est ouvert. Voir [les fonctionnalités avancées du protocole](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Abonnements | « Prévenez-moi quand le catalogue change. » | Uniquement tant qu’un `subscriptions/listen` flux est ouvert. Voir [les abonnements](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | « Je reviendrai demander le résultat. » | Le serveur conserve l’état de la tâche, qui survit donc à une déconnexion jusqu’à l’expiration de sa durée de vie. |
| Clé d’idempotence ou clé d’opération | « Est-ce que vous l’avez déjà fait ? » | Aussi longtemps que votre application la conserve. C’est un choix de conception de l’application, pas une fonctionnalité MCP. |

Une clé d’idempotence empêche qu’un appel répété reproduise un effet secondaire. Un identifiant de tâche
renvoyé par un outil sous forme de texte n’est qu’un contenu dans un résultat ordinaire. Dans les deux
cas, un client MCP générique ne peut pas interroger l’état, et le serveur ne
renvoie pas `resultType: "task"`. Avec Tasks, le protocole définit lui-même l’identifiant, la méthode d’interrogation, l’échange d’informations et les états terminaux. Ainsi,
tout client prenant en charge l’extension peut suivre la tâche.
tout client prenant en charge l’extension peut suivre la tâche.

## Négocier une extension

Les règles sont les mêmes quelle que soit l’extension utilisée. La page
[sur la gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
indique :

- Les identifiants d’extension **DOIVENT** respecter les règles de nommage des `_meta` clés, avec un préfixe
  obligatoire. Un identifiant tel que `tasks` n’est pas valide à lui seul.
- Si une partie prend en charge une extension et que l’autre ne la prend pas en charge, la partie qui la prend en charge
  DOIT **soit revenir au comportement du protocole de base, soit rejeter la** requête avec une erreur appropriée.
  requête avec une erreur appropriée.
- Les extensions **DEVRAIENT** documenter le comportement de repli attendu.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) précise en outre que
le préfixe du fournisseur **DEVRAIT** être un nom de domaine inversé, par exemple
`io.modelcontextprotocol` ou `com.example`. Les extensions officielles utilisent le préfixe
`io.modelcontextprotocol` .

Dans la version 2026-07-28, il n’y a pas de négociation préalable : la négociation a donc lieu à chaque requête.
Un client déclare l’extension dans le champ `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Le serveur annonce le même identifiant sous `capabilities.extensions` dans
son `server/discover` résultat. La valeur `{}` signifie « pris en charge, sans paramètres ».

Ce labo décrit ainsi son comportement de repli :

| Le client ne déclare pas Tasks et appelle… | Le serveur… | Pourquoi |
| --- | --- | --- |
| `generate_report` | Exécute le rapport de manière synchrone et renvoie un résultat ordinaire complet. | Le retour au comportement du protocole de base fonctionne : le serveur se dégrade donc gracieusement. |
| `generate_report` avec `require_approval: true` | Renvoie une erreur `-32021` avec `data.requiredCapabilities.extensions`. | L’approbation en cours de tâche nécessite une tâche ; le serveur doit donc rejeter la requête. |
| `tasks/get`, `tasks/update`, ou `tasks/cancel` | Renvoie une erreur `-32021`. | La spécification Tasks l’exige pour les clients qui n’ont pas déclaré l’extension. |

Le SDK applique également la règle du préfixe. Définir une sous-classe `Extension` de
avec un identifiant sans préfixe déclenche une `TypeError` dès que Python lit la
classe.

## Fonctionnement d’une tâche

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Une tâche se trouve toujours dans l’un des cinq états suivants.

| État | Terminal | Ce qu’ `tasks/get` il contient |
| --- | --- | --- |
| `working` | Non | `pollIntervalMs` lorsque le serveur en suggère un |
| `input_required` | Non | `inputRequests`, qui contient toutes les requêtes en attente |
| `completed` | Oui | `result`, le résultat de la requête d’origine, même lorsqu’il comporte `isError: true` |
| `failed` | Oui | `error`, l’erreur JSON-RPC qui a mis fin à la tâche |
| `cancelled` | Oui | Rien de plus |

## Exécuter le labo

Configurez la [solution Python](solution/python/README.md), puis exécutez ceci depuis
`solution/python`:

```powershell
python -W error client.py
```

Le client lance trois processus serveur distincts via stdio. Tous trois utilisent
le même fichier SQLite. Voici le type de sortie obtenu :

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Sortie | Ce que cela montre |
| --- | --- |
| `protocolVersion` | Le client et le serveur ont utilisé la version 2026-07-28. |
| `withoutExtension` | Sans activation explicite, le même outil a renvoyé un résultat ordinaire. Aucune tâche n’a été créée. |
| `approvalWithoutExtension` | Un appel qui ne peut aboutir sans tâche a été rejeté avec `-32021`. |
| `handle` | Après l’activation, le serveur a renvoyé un identifiant de tâche. Le client l’a enregistré, puis s’est déconnecté. |
| `input requested` | Un nouveau client, qui communique avec un nouveau processus serveur, a interrogé l’identifiant enregistré et constaté que la tâche nécessitait une approbation. |
| `resumed` | Après l’approbation, la tâche s’est terminée avec le même texte de rapport. |

### Lire la trace des échanges

Une exécution sur Streamable HTTP est enregistrée dans
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Elle montre huit échanges : `server/discover`, le `tools/call` qui renvoie une
tâche, quatre `tasks/get` interrogations, une `tasks/update`, puis le résultat final `tasks/get`.
Chaque requête contient `io.modelcontextprotocol/protocolVersion: 2026-07-28`
dans `_meta`. Les identifiants de tâche sont remplacés par `<taskId>`. Voici l’interrogation qui constate que
la tâche est en attente d’informations :

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

Cet extrait omet quelques champs, comme `createdAt`, `ttlMs`, le
du mécanisme de sollicitation `requestedSchema`et le `_meta`du serveur. Remarquez que le
`tasks/get` résultat utilise `resultType: "complete"`. Seul le `CreateTaskResult`
de `tools/call` utilise `"task"`.

Pour vérifier la trace enregistrée, exécutez `python -W error wire_trace.py --check`
depuis `solution/python`.

## Connaître les règles

Ces règles proviennent de la
[spécification Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
sauf indication contraire dans le tableau. Les mots-clés correspondent exactement à ceux de la spécification.

| Règle | Mot-clé | Où cela apparaît dans le labo | Source |
| --- | --- | --- | --- |
| Un serveur renvoie `CreateTaskResult` à un client qui n’a pas inclus l’extension dans cette requête | **NE DOIT PAS** | `intercept_tool_call` vérifie d’abord les extensions déclarées dans la requête. | [Négociation des capacités][spec-negotiation] |
| Un serveur renvoie `CreateTaskResult` à sa discrétion, pour chaque requête | **PEUT** | `word_count` répond toujours immédiatement. `generate_report` renvoie une tâche. | [Négociation des capacités][spec-negotiation] |
| Un client qui déclare l’extension est prêt à gérer soit `CallToolResult` soit `CreateTaskResult` | **DOIT** | `TasksClientExtension` prétend `resultType: "task"`. | [Négociation des capacités][spec-negotiation] |
| Un serveur qui ne peut pas traiter une requête sans tâche pour un client qui n’a pas déclaré l’extension renvoie `-32021` et nomme l’extension | **DOIT** | `require_approval` sans activation explicite | [Négociation des capacités][spec-negotiation] |
| `resultType` est `"task"` sur `CreateTaskResult` et jamais sur un autre type de résultat | **DOIT**, **NE DOIT PAS** | Les identifiants utilisent `"task"`. `tasks/*` les résultats utilisent `"complete"`. | [Résultats polymorphes][spec-polymorphic] |
| Un serveur renvoie `CreateTaskResult` uniquement après la création durable de la tâche | **NE DOIT PAS** | La transaction SQLite est validée avant que l’identifiant soit renvoyé. | [Création de tâche][spec-creation] |
| Les clients respectent `pollIntervalMs`, qui peut changer pendant une tâche | **DEVRAIENT**, **PEUT** | `TaskClient.wait` utilise l’intervalle le plus récent : 250 ms pendant le traitement, 1 000 ms pendant l’attente d’informations. | [Interrogation des tâches][spec-polling] |
| Les clients enregistrent les identifiants de tâche afin de reprendre les interrogations après un redémarrage | **DEVRAIENT** | `save_handle` et `load_handle` | [Interrogation des tâches][spec-polling] |
| Pour `input_required`, `inputRequests` contient toutes les requêtes en attente | **DOIT** | `tasks/get` renvoie `approval-1` jusqu’à ce qu’on y réponde. | [Interrogation des tâches][spec-polling] |
| Les clients traitent chaque entrée `inputRequests` comme la requête autonome équivalente | **DOIT** | La stratégie de réponse par défaut, `decline_all`, refuse tout ce qu’une personne n’a pas vérifié. | [Requêtes de mise à jour de tâche][spec-update] |
| Chaque clé `inputRequests` est unique pendant toute la durée de vie de la tâche | **DOIT** | `approval-1` est émise une seule fois. Le client répond une seule fois à chaque clé. | [Requêtes de mise à jour de tâche][spec-update] |
| Un serveur accuse réception de `tasks/update` avec un résultat vide et ignore les clés qui ne sont pas en attente | **MUST**, **SHOULD** | Les clés inconnues et répétées sont acquittées, mais n'ont aucun effet. | [Requêtes de mise à jour de tâche][spec-update] |
| L'annulation utilise `tasks/cancel`, jamais `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [Annulation de tâche][spec-cancel] |
| Après un accusé de réception de l'annulation, le statut peut rester `working` et se terminer dans un état autre que `cancelled` | **MAY** | Une tâche en cours s'arrête à l'étape suivante. Une tâche terminée reste `completed`. | [Annulation de tâche][spec-cancel] |
| `failed` n'est jamais utilisé pour un résultat d'outil avec `isError: true`. Une tâche en échec inclut `error` et devrait inclure `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | Une approbation refusée est `completed` avec `isError`. Une erreur du moteur de rendu est `failed` avec `-32603`. | [Erreurs d'exécution des tâches][spec-exec-errors] |
| Avec Streamable HTTP, le client définit `Mcp-Name` sur `params.taskId` pour `tasks/get`, `tasks/update` et `tasks/cancel` | **MUST** | Les modèles de requête définissent `name_param = "taskId"`, donc le SDK renseigne l'en-tête. | [En-têtes de routage][spec-routing] |
| Un `taskId` invalide ou inconnu renvoie `-32602` | **MUST** pour `tasks/get`, **SHOULD** pour la mise à jour et l'annulation | Les trois méthodes renvoient `-32602` "Échec de récupération de la tâche : tâche introuvable". | [Erreurs de protocole][spec-protocol-errors] |
| Un client qui n'a pas déclaré l'extension et qui envoie `tasks/get`, `tasks/update` ou `tasks/cancel` reçoit `-32021` | **MUST** | `_load` appelle le SDK's `require_client_extension`. | [Erreurs de protocole][spec-protocol-errors] |
| Les identifiants de tâche ont suffisamment d'entropie pour qu'un tiers ne puisse pas les deviner | **MUST** | `secrets.token_urlsafe(32)` | [Considérations de sécurité][spec-security] |
| Un serveur authentifie et autorise chaque requête de tâche | **MUST** | Chaque tâche est stockée avec son propriétaire et chargée uniquement pour ce propriétaire. | [Considérations de sécurité][spec-security] |
| Après le TTL, un serveur peut marquer une tâche `failed` et la supprimer | **MAY** | Le laboratoire supprime une tâche arrivée à expiration et renvoie `-32602` "La tâche a expiré". | [Interrogation de tâche][spec-polling] |
| Sur HTTP, un serveur rejette un en-tête `Mcp-Name` qui ne correspond pas au corps, avec le statut HTTP 400 et `-32020` | **MUST** (core) | `check_routing_header` | [Validation du serveur Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Pratique dans ce laboratoire

Ces choix ne sont pas des exigences de la spécification. Il s'agit de pratiques d'ingénierie qui
rendent le laboratoire plus sûr ou plus facile à suivre.

- **Même erreur pour la tâche d'un autre appelant.** La spécification exige une
  vérification de l'autorisation pour chaque requête de tâche, mais ne définit pas d'erreur pour un
  appelant incorrect. Le laboratoire renvoie la même erreur `-32602` "Tâche introuvable" que
  pour une tâche inexistante, afin qu'un appelant ne puisse pas savoir si la tâche de quelqu'un d'autre
  existe.
- **Temporisation avec fluctuation aléatoire.** Lorsque le serveur suggère un intervalle, le client
  attend cette durée, à laquelle s'ajoute une fluctuation aléatoire pouvant atteindre 10 %, ce qui répartit les requêtes de nombreux
  clients. Sans suggestion, il augmente le délai à partir de 1 seconde jusqu'à un maximum de 30
  secondes.
- **Validation de `Mcp-Name` pour `tasks/*`.** Le tableau des en-têtes principaux ne liste
  `Mcp-Name` que pour `tools/call`, `resources/read` et `prompts/get`, et
  le SDK ne vérifie que ces méthodes. Comme la spécification Tasks demande aux clients
  d'envoyer `Mcp-Name` pour le routage, le laboratoire applique aussi la règle de validation du serveur principal
  à `tasks/*`, afin qu'un routeur et le serveur ne soient jamais en désaccord sur
  la tâche concernée par une requête.
- **Un worker paresseux.** Le rapport simulé progresse d'une étape chaque fois que la
  tâche est chargée, en fonction de l'horloge. Cela rend les tests déterministes.
  Un vrai serveur exécute le travail en arrière-plan ou dans une file d'attente.
- **Stockage SQLite.** SQLite suffit à démontrer qu'une tâche survit à un
  redémarrage. Un déploiement avec plusieurs instances de serveur nécessite un stockage partagé,
  ou un routage par `Mcp-Name` vers l'instance qui détient la tâche.
- **Un principal local sur stdio.** Stdio n'offre aucune authentification, donc chaque
  tâche stdio appartient à l'utilisateur local. Sur HTTP, les tâches appartiennent à
  l'appelant authentifié.
- **Jetons de démonstration fixes.** Les tests HTTP acceptent `alice-token` et
  `bob-token`. Un vrai serveur valide les jetons émis par un serveur d'autorisation.


> [!WARNING]
> Un identifiant de tâche ne prouve pas que l'appelant est autorisé à voir la tâche. La spécification
> permet à un serveur de traiter les identifiants de tâche comme des jetons porteurs pour son propre état stocké, mais
> elle exige toujours une vérification de l'authentification et de l'autorisation pour chaque
> requête de tâche. Associez chaque tâche à l'appelant qui l'a créée.

## Comprendre le serveur

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) définit une seule classe d'extension.
`intercept_tool_call` s'exécute avant le traitement normal des outils du SDK, ce qui lui permet de
choisir la forme du résultat :

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` enregistre `tasks/get`, `tasks/update` et `tasks/cancel` comme
objets `MethodBinding` que le SDK ne sert qu'avec la version de protocole
2026-07-28. Chaque méthode de tâche charge la tâche de la même façon, dans cet ordre :

1. Vérifier que `Mcp-Name` correspond à `params.taskId` sur HTTP.
2. Vérifier que cette requête a déclaré l'extension.
3. Charger la tâche uniquement pour l'appelant qui en est propriétaire.
4. Supprimer la tâche et renvoyer une erreur si son TTL est écoulé.
5. Faire progresser le travail simulé jusqu'à l'heure actuelle.

`tasks/cancel` ne fait qu'enregistrer l'intention. Une tâche en cours s'arrête à la limite de
l'étape suivante. Une tâche en attente d'entrée n'a aucun travail en cours, elle est donc
annulée immédiatement. Une tâche déjà terminée conserve son état terminal.

Le laboratoire n'implémente pas `tasks/result` ni `tasks/list`. Ils appartiennent à
l'ancienne API expérimentale des tâches et n'existent pas dans l'extension.

## Comprendre le client

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) vous propose deux façons d'utiliser une tâche.

- **Transparent.** `TasksClientExtension` déclare l'extension et récupère
  les résultats avec `resultType: "task"`. `Client.call_tool` interroge ensuite la tâche
  à votre place et renvoie le `CallToolResult` final, de sorte que votre code ressemble à
  celui d'un appel qui n'a jamais utilisé de tâche.
- **Explicite.** `session.call_tool(..., allow_claimed=True)` renvoie la référence brute.
  Enregistrez-la, puis transmettez-la plus tard à `TaskClient.wait`, qui interroge la tâche, répond
  une fois à chaque demande d'entrée et renvoie l'état terminal.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` transforme une tâche terminale en ce que `tools/call` aurait
renvoyé. Il lève `MCPError` pour `failed` et `TaskCancelledError` pour
`cancelled`.

> [!NOTE]
> La démonstration approuve automatiquement la demande d'entrée afin de pouvoir s'exécuter sans
> vous. Dans un vrai hôte, présentez la demande d'élicitation à une personne, comme vous le feriez pour une
> demande `elicitation/create` directe. Une tâche n'est pas un canal de confiance supérieure.

## Vérifier le comportement

Depuis [`solution/python`](solution/python/README.md), exécutez les 21 tests dans
`test_tasks.py` :

```powershell
python -W error -m unittest -v test_tasks
```

La plupart des tests vérifient aussi un cas négatif, afin d'échouer pour la bonne raison si
le comportement ne fonctionne plus.

| Test | Ce qu'il démontre |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Sans activation, l'appel renvoie un résultat complet et le magasin de tâches reste vide. Le même appel avec activation crée une tâche. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update` et `tasks/cancel` renvoient `-32021` depuis un client qui n'a pas déclaré l'extension et indiquent le nom de l'extension. L'annulation rejetée n'a aucun effet. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Un appel qui ne peut pas s'exécuter sans tâche est rejeté et aucune tâche n'est créée. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` annonce l'extension à la version 2026-07-28. Un identifiant sans préfixe est refusé. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Un client ayant activé l'extension reçoit un résultat immédiat de `word_count` et une tâche de `generate_report`. Des arguments invalides renvoient une erreur d'outil, et non une tâche. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` renvoie le résultat final d'une tâche. |
| `test_task_survives_client_and_server_restart` | Un nouveau serveur et un nouveau client utilisant le même fichier SQLite reprennent la référence enregistrée jusqu'à la fin. La référence enregistrée ne contient aucun propriétaire. Un magasin vide renvoie "Tâche introuvable". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Avec la fluctuation aléatoire désactivée et une fausse horloge, le client attend exactement les intervalles suggérés (250 ms, puis 1000 ms pendant l'attente d'une entrée). Chaque requête `tasks/*` contient l'identifiant de la tâche dans `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Pratique : la fluctuation aléatoire ne fait qu'ajouter du temps et reste sous 10 %. Sans suggestion, le délai double jusqu'à 30 secondes. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Un `Mcp-Name` incorrect ou absent renvoie le statut HTTP 400 et `-32020`. Le bon renvoie la tâche. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` répond à `approval-1`, puis la tâche reprend et se termine. Les clés inconnues et répétées sont ignorées. |
| `test_declined_input_completes_with_tool_error_not_failed` | Une approbation refusée se termine avec l'état `completed` et `isError: true`, et non `failed`. |
| `test_completed_task_carries_the_tool_result` | Une tâche terminée contient le résultat de l'outil. Une tâche en cours n'a pas encore de résultat. |
| `test_failed_task_carries_the_json_rpc_error` | Une tâche en échec contient `-32603` et un message de statut. `final_result` le lève. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Après l'accusé de réception de l'annulation, la tâche est toujours `working`. Elle n'est `cancelled` qu'après l'étape suivante. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | L'annulation d'une tâche terminée la laisse `completed`. Une tâche en attente d'entrée est annulée immédiatement. |
| `test_different_principal_is_denied_the_handle` | Un autre appelant muni du bon identifiant de tâche reçoit "Tâche introuvable" des trois méthodes de tâche. La tâche du propriétaire se termine quand même. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Les identifiants de tâche inconnus et expirés renvoient `-32602`, et une tâche expirée est supprimée. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | La trace enregistrée a envoyé 2026-07-28 à chaque requête. Une version rétrogradée ou un `Mcp-Name` absent est détecté. |
| `test_fresh_capture_matches_the_committed_trace` | Une nouvelle capture correspond à la trace enregistrée. |
| `test_documented_client_resumes_in_new_processes` | `client.py` s'exécute dans de vrais sous-processus, affiche le rapport présenté plus tôt et supprime son répertoire d'état. |

## Dépannage

| Symptôme | Cause et solution |
| --- | --- |
| `-32021` "Le client n'a pas déclaré l'extension requise" | La requête n'a pas déclaré `io.modelcontextprotocol/tasks`. Transmettez `extensions=[TasksClientExtension()]` à `Client`. La déclaration s'effectue par requête, donc chaque requête de tâche doit l'inclure. |
| `-32602` "Échec de récupération de la tâche : tâche introuvable" | L'identifiant est incorrect, la tâche appartient à un autre appelant ou le serveur a été démarré avec un autre fichier `--db`. |
| `-32602` "Échec de récupération de la tâche : la tâche a expiré" | Le TTL de 15 minutes de la tâche est écoulé. Démarrez une nouvelle tâche. |
| HTTP 400 avec `-32020` | `Mcp-Name` ne correspond pas à `params.taskId`. Envoyez les modèles de requête de tâche de `client.py`, qui définit l'en-tête à votre place. |
| `UnexpectedClaimedResult` | Vous avez appelé `session.call_tool` sur un résultat de tâche sans `allow_claimed=True`. Utilisez `Client.call_tool`, ou transmettez `allow_claimed=True` et gérez vous-même la référence. |
| `test_fresh_capture_matches_the_committed_trace` échoue après une mise à niveau du SDK | La trace indique le nom et la version du client du SDK. Régénérez-la avec `python -W error wire_trace.py` et examinez les différences. |

## Ce que cela remplace

La spécification du 25-11-2025 comportait un
[utilitaire de tâches](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
expérimental dans le protocole de base. Il utilisait un paramètre `task` dans la requête, une méthode bloquante
`tasks/result` et `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) a déplacé
les tâches dans cette extension et en a modifié la conception :

- Le serveur décide, pour chaque requête, s’il doit renvoyer une tâche. Le client
  déclare seulement qu’il peut en gérer une.
- `tasks/get` renvoie le résultat final directement, donc il n’y a pas de `tasks/result`.
- Il n’y a pas de `tasks/list`, donc un appelant ne peut pas découvrir les
  tâches d’un autre appelant.
- Les entrées fournies en cours d’exécution utilisent `inputRequests` et `tasks/update`, avec les mêmes structures
  que les requêtes à plusieurs allers-retours.

L’extension n’est pas compatible au niveau du protocole avec la version expérimentale. Ne
copiez pas d’anciens exemples `tasks/result` ou `tasks/list` dans une implémentation
actuelle. Le serveur de cet atelier répond aux deux méthodes avec `-32601` Méthode
introuvable.

Cet atelier est la suite pratique du paragraphe sur les tâches dans
[les fonctionnalités avancées du protocole](../mcp-protocol-features/README.md#logging-and-extensions),
qui n’annonce volontairement pas la prise en charge des tâches. Pour les autres extensions bêta, voir
[Extensions bêta](../mcp-beta-extensions/README.md).

## Limitations

Ces éléments n’ont pas été testés. Considérez-les comme **NON VÉRIFIÉS**.

- Autres langages. Seule la solution Python est documentée ici.
- OAuth réel, TLS et écouteurs réseau. Les tests HTTP utilisent un transport
  ASGI en mémoire et des jetons de démonstration fixes.
- `notifications/tasks` via `subscriptions/listen`. Un serveur **PEUT** envoyer
  l’état des tâches de cette manière, mais cet atelier utilise uniquement l’interrogation périodique.
- Limitation côté serveur du débit des clients qui interrogent plus rapidement que
  `pollIntervalMs`.
- Routage par `Mcp-Name` entre plusieurs instances de serveur.
- Les réponses `-32601` pour `tasks/result` et `tasks/list` ont été vérifiées
  à l’aide d’une requête manuelle, et non d’un test.

## Provenance des sources

- [Présentation de l’extension Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  et [présentation des extensions](https://modelcontextprotocol.io/extensions/overview),
  qui indique le stade bêta. Les stades sont définis par
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Spécification et schéma de Tasks, figés au `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  et
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663 : extension Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  et [SEP-2133 : extensions](https://modelcontextprotocol.io/seps/2133-extensions).
- Pages du protocole de base du 28-07-2026 :
  [négociation des extensions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [codes d’erreur](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  et [validation du serveur HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (wheel installé): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` pris en charge),
  `mcp/server/request_state.py` (`authenticated_principal`), et
  `mcp_types/_types.py` (types de tâches propres à la version du 25-11-2025).

Retour au [parcours d’apprentissage du module](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->