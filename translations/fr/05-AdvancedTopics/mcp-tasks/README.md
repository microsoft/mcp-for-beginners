# Extension Tasks : renvoyer une tâche, pas une promesse

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Certains appels d’outils prennent plus de temps qu’un client ne devrait attendre. Avec l’extension Tasks,
un serveur peut répondre à un `tools/call` avec un identifiant de tâche plutôt qu’avec
un résultat. Votre client enregistre cet identifiant, se déconnecte et interroge de nouveau le serveur plus tard.
Il peut même le faire après avoir redémarré.

Imaginez une tâche comme un ticket de vestiaire. Vous déposez votre manteau et recevez un
ticket au lieu d’attendre au comptoir. Vous pouvez partir, revenir avec seulement
le ticket et demander si votre manteau est prêt. Le ticket ne prouve toutefois pas
que le manteau est à vous : le préposé vérifie toujours votre identité.

> [!IMPORTANT]
> Tasks est une **extension**, officielle de MCP, qui ne fait pas partie du protocole de base. La page
> [Aperçu des extensions](https://modelcontextprotocol.io/extensions/overview)
> la répertorie comme étant en **bêta**, et en voie d’intégration au cœur du protocole (vérifiée le 2026-12-04 ; la page
> ne donne pas de date pour cette étape). Les clients et les serveurs ne l’utilisent qu’après
> l’avoir négociée. Le SDK Python 2.3.0 n’intègre aucune implémentation de Tasks.
> Ses seuls types de tâches sont les anciens types expérimentaux de 2025-11-25. Ce laboratoire
> implémente lui-même le contrat de communication de l’extension, à l’aide des points d’extension du SDK :
> sur le serveur, `Extension` et `MethodBinding` sur le serveur, ainsi que `ClientExtension`
> et `ResultClaim` sur le client.

## Objectifs d’apprentissage

- Activer explicitement `io.modelcontextprotocol/tasks` pour chaque requête et montrer qu’un
  serveur n’utilise jamais Tasks pour un client qui ne l’a pas activée.
- Gérer les deux formes de résultat d’un même outil : un `CallToolResult` résultat
  immédiat et une `CreateTaskResult` tâche avec `resultType: "task"`.
- Enregistrer un identifiant de tâche, redémarrer le client et le serveur, puis interroger le même
  identifiant jusqu’à ce que la tâche soit terminée avec `tasks/get`.
- Respecter l’intervalle d’interrogation suggéré par le serveur `pollIntervalMs`, et utiliser un délai exponentiel
  avec fluctuation aléatoire si le serveur n’en suggère aucun.
- Répondre à une demande d’entrée pendant l’exécution d’une tâche avec `tasks/update`.
- Lire les résultats et les erreurs terminaux, et considérer `tasks/cancel` comme une demande
  plutôt que comme une garantie.
- Refuser l’accès à un identifiant de tâche à un autre appelant.
- Appliquer les règles générales de négociation des extensions de SEP-2133 à toute
  extension, pas seulement à Tasks.

## Prérequis

Terminez les leçons sur les [requêtes sans état](../../03-GettingStarted/17-stateless-core/README.md),
[requêtes à plusieurs allers-retours](../../03-GettingStarted/18-multi-round-trip/README.md),
et les [fonctionnalités avancées du protocole](../mcp-protocol-features/README.md). La leçon sur les
requêtes à plusieurs allers-retours explique `inputRequests` et `inputResponses`, que
Tasks réutilise.

| Langage | Environnement d’exécution | SDK épinglé | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [solution Python](solution/python/README.md) |

Aucune ressource cloud ni aucun identifiant de modèle ne sont nécessaires. La démonstration utilise le transport
stdio. Les tests exécutent aussi le serveur sur Streamable HTTP, en
mémoire, avec deux appelants de démonstration. Prévoyez environ 60 à 75 minutes.

## Savoir quand utiliser une tâche

Plusieurs fonctionnalités MCP concernent les opérations qui prennent du temps. Elles répondent à des
questions différentes.

| Mécanisme | Question à laquelle il répond | Durée |
| --- | --- | --- |
| Notifications de progression | « Comment avance cette requête ? » | Uniquement tant que le flux de réponse de la requête est ouvert. Voir les [fonctionnalités avancées du protocole](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Abonnements | « Prévenez-moi lorsque le catalogue change. » | Uniquement tant qu’un `subscriptions/listen` flux est ouvert. Voir les [abonnements](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | « Je redemanderai plus tard. » | Le serveur conserve l’état de la tâche, qui subsiste après une déconnexion jusqu’à l’expiration de son TTL. |
| Clé d’idempotence ou clé d’opération | « L’avez-vous déjà fait ? » | Aussi longtemps que votre application la conserve. C’est un choix de conception de l’application, pas une fonctionnalité MCP. |

Une clé d’idempotence empêche un appel répété de reproduire un effet secondaire. Un identifiant de tâche
renvoyé sous forme de texte par un outil n’est que du contenu dans un résultat ordinaire. Dans les deux
cas, un client MCP générique ne peut pas interroger le résultat, et le serveur ne
renvoie pas `resultType: "task"`. Avec Tasks, le protocole définit lui-même l’identifiant, la méthode
d’interrogation, l’échange d’entrées et les états terminaux ; ainsi,
tout client prenant en charge l’extension peut suivre la tâche.

## Négocier une extension

Les extensions suivent les mêmes règles, quelle que soit celle que vous utilisez. La page
[Gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
indique :

- Les identifiants d’extension **DOIVENT** respecter les règles de nommage des `_meta` clés, avec un préfixe
  obligatoire. Un identifiant tel que `tasks` utilisé seul n’est pas valide.
- Si une partie prend en charge une extension et que l’autre ne la prend pas en charge, la partie qui la prend en charge
  DOIT **soit revenir au comportement du protocole de base, soit rejeter la** requête avec une erreur appropriée.
  Les extensions
- DEVRAIENT **documenter le comportement de repli attendu.** SEP-2133

[précise que](https://modelcontextprotocol.io/seps/2133-extensions) le préfixe du fournisseur
DEVRAIT **être un nom de domaine inversé, par exemple** ou
`io.modelcontextprotocol` . Les extensions officielles utilisent le préfixe `com.example`.
`io.modelcontextprotocol` En 2026-07-28, il n’y a pas de négociation initiale ; la négociation a donc lieu à chaque requête.

Un client déclare l’extension dans le champ
de la requête. Le serveur annonce le même identifiant sous `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

dans `capabilities.extensions` son
résultat. La valeur `server/discover` signifie « pris en charge, sans paramètres ». `{}` Ce laboratoire documente ainsi son comportement de repli :

Le client ne déclare pas Tasks et appelle…

| Le serveur… | Pourquoi | Exécute le rapport de façon synchrone et renvoie un résultat complet ordinaire. |
| --- | --- | --- |
| `generate_report` | Le retour au comportement de base fonctionne ; le serveur se dégrade donc gracieusement. | avec |
| `generate_report` Renvoie l’erreur `require_approval: true` | avec `-32021` L’approbation en cours d’exécution nécessite une tâche ; le serveur doit donc rejeter la requête. `data.requiredCapabilities.extensions`. | , ou |
| `tasks/get`, `tasks/update`Renvoie l’erreur `tasks/cancel` | La spécification Tasks l’exige pour les clients qui n’ont pas déclaré l’extension. `-32021`. | Le SDK applique également la règle du préfixe. Définir une sous-classe |

avec un `Extension` identifiant sans préfixe déclenche une
dès que Python lit la `TypeError` classe.
Fonctionnement d’une tâche

## Une tâche se trouve toujours dans l’un de cinq états.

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

État

| Terminal | Ce que | comprend `tasks/get` Non |
| --- | --- | --- |
| `working` | lorsque le serveur en suggère un | `pollIntervalMs` Non |
| `input_required` | , qui contient toutes les requêtes en attente | `inputRequests`Oui |
| `completed` | , le résultat de la requête d’origine, même s’il comporte | `result`Oui `isError: true` |
| `failed` | , l’erreur JSON-RPC qui a mis fin à la tâche | `error`Oui |
| `cancelled` | Aucune information supplémentaire | Exécuter le laboratoire |

## Configurez la

solution Python [, puis exécutez ceci depuis](solution/python/README.md)Le client démarre trois processus serveur distincts via stdio. Tous les trois utilisent
`solution/python`:

```powershell
python -W error client.py
```

le même fichier SQLite. Vous verrez une sortie semblable à celle-ci :
Sortie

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

| Ce que cela montre | Le client et le serveur ont utilisé 2026-07-28. |
| --- | --- |
| `protocolVersion` | Sans activation explicite, le même outil a renvoyé un résultat ordinaire. Aucune tâche n’a été créée. |
| `withoutExtension` | Un appel impossible à terminer sans tâche a été rejeté avec |
| `approvalWithoutExtension` | Après activation, le serveur a renvoyé un identifiant de tâche. Le client l’a enregistré et s’est déconnecté. `-32021`. |
| `handle` | Un nouveau client, communiquant avec un nouveau processus serveur, a interrogé l’identifiant enregistré et constaté que la tâche nécessitait une approbation. |
| `input requested` | Après l’approbation, la tâche s’est terminée avec le même texte de rapport. |
| `resumed` | Lire la trace des échanges |

### Une exécution sur Streamable HTTP est enregistrée dans

Elle montre huit échanges :
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
, le `server/discover`qui renvoie une `tools/call` tâche, quatre
interrogations, une `tasks/get` , puis le `tasks/update`final. Chaque requête contient `tasks/get`.
dans `io.modelcontextprotocol/protocolVersion: 2026-07-28`
. Les identifiants de tâche sont remplacés par `_meta`. Voici l’interrogation qui constate que `<taskId>`la tâche attend une entrée :
Cet extrait omet quelques champs, tels que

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

, le `createdAt`, `ttlMs`de la sollicitation
, et le `requestedSchema`du serveur. Remarquez que le `_meta`résultat utilise
`tasks/get` . Seul le `resultType: "complete"`de `CreateTaskResult`
utilise `tools/call` . `"task"`.

Pour vérifier la trace validée, exécutez `python -W error wire_trace.py --check`
depuis `solution/python`.

## Connaître les règles

Ces règles proviennent de la
[spécification Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
, sauf indication contraire dans le tableau. Les mots-clés sont exactement ceux de la spécification.

| Règle | Mot-clé | Où cela apparaît dans le laboratoire | Source |
| --- | --- | --- | --- |
| Un serveur renvoie `CreateTaskResult` à un client qui n’a pas inclus l’extension dans cette requête | **NE DOIT PAS** | `intercept_tool_call` vérifie d’abord les extensions déclarées dans la requête. | [Négociation des capacités][spec-negotiation] |
| Un serveur renvoie `CreateTaskResult` à sa discrétion, pour chaque requête | **PEUT** | `word_count` répond toujours immédiatement. `generate_report` renvoie une tâche. | [Négociation des capacités][spec-negotiation] |
| Un client qui déclare l’extension est prêt à gérer soit `CallToolResult` soit `CreateTaskResult` | **DOIT** | `TasksClientExtension` déclare `resultType: "task"`. | [Négociation des capacités][spec-negotiation] |
| Un serveur incapable de répondre sans tâche à un client qui n’a pas déclaré l’extension renvoie `-32021` et nomme l’extension | **DOIT** | `require_approval` sans activation explicite | [Négociation des capacités][spec-negotiation] |
| `resultType` est `"task"` sur `CreateTaskResult` et jamais dans aucun autre résultat | **DOIT**, **NE DOIT PAS** | Les identifiants utilisent `"task"`. `tasks/*` les résultats utilisent `"complete"`. | [Résultats polymorphes][spec-polymorphic] |
| Un serveur renvoie `CreateTaskResult` uniquement après la création durable de la tâche | **NE DOIT PAS** | L’insertion SQLite est validée avant que l’identifiant ne soit renvoyé. | [Création de tâche][spec-creation] |
| Les clients respectent `pollIntervalMs`, qui peut changer pendant une tâche | **DEVRAIENT**, **PEUT** | `TaskClient.wait` utilise l’intervalle le plus récent : 250 ms pendant l’exécution, 1000 ms en attente d’une entrée. | [Interrogation des tâches][spec-polling] |
| Les clients enregistrent les identifiants de tâche afin de reprendre l’interrogation après un redémarrage | **DEVRAIENT** | `save_handle` et `load_handle` | [Interrogation des tâches][spec-polling] |
| Pour `input_required`, `inputRequests` contient toutes les requêtes en attente | **DOIT** | `tasks/get` renvoie `approval-1` jusqu’à ce qu’il reçoive une réponse. | [Interrogation des tâches][spec-polling] |
| Les clients traitent chaque entrée `inputRequests` comme la requête autonome équivalente | **DOIT** | La politique de réponse par défaut, `decline_all`, refuse tout élément qu’une personne n’a pas examiné. | [Requêtes de mise à jour de tâche][spec-update] |
| Chaque clé de `inputRequests` est unique pendant toute la durée de vie de la tâche | **DOIT** | `approval-1` est émis une seule fois. Le client répond une fois à chaque clé. | [Requêtes de mise à jour de tâche][spec-update] |
| Un serveur accuse réception de `tasks/update` avec un résultat vide et ignore les clés qui ne sont pas en attente | **MUST**, **SHOULD** | Les clés inconnues et répétées sont accusées réception, mais n'ont aucun effet. | [Requêtes de mise à jour de tâche][spec-update] |
| L'annulation utilise `tasks/cancel`, jamais `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [Annulation de tâche][spec-cancel] |
| Après l'accusé de réception d'une annulation, le statut peut rester `working` et peut se terminer dans un état autre que `cancelled` | **MAY** | Une tâche en cours s'arrête à l'étape suivante. Une tâche terminée reste `completed`. | [Annulation de tâche][spec-cancel] |
| `failed` n'est jamais utilisé pour un résultat d'outil avec `isError: true`. Une tâche en échec inclut `error`, et devrait inclure `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | Un refus d'approbation est `completed` avec `isError`. Une erreur du moteur de rendu est `failed` avec `-32603`. | [Erreurs d'exécution de tâche][spec-exec-errors] |
| Avec Streamable HTTP, le client définit `Mcp-Name` sur `params.taskId` pour `tasks/get`, `tasks/update`, et `tasks/cancel` | **MUST** | Les modèles de requête définissent `name_param = "taskId"`, donc le SDK renseigne l'en-tête. | [En-têtes de routage][spec-routing] |
| Un `taskId` invalide ou inconnu renvoie `-32602` | **MUST** pour `tasks/get`, **SHOULD** pour la mise à jour et l'annulation | Les trois méthodes renvoient `-32602` « Échec de récupération de la tâche : tâche introuvable ». | [Erreurs de protocole][spec-protocol-errors] |
| Un client qui ne déclare pas l'extension et qui envoie `tasks/get`, `tasks/update`, ou `tasks/cancel` obtient `-32021` | **MUST** | `_load` appelle le SDK `require_client_extension`. | [Erreurs de protocole][spec-protocol-errors] |
| Les identifiants de tâche ont suffisamment d'entropie pour qu'un tiers ne puisse pas les deviner | **MUST** | `secrets.token_urlsafe(32)` | [Considérations de sécurité][spec-security] |
| Un serveur authentifie et autorise chaque requête de tâche | **MUST** | Chaque tâche est stockée avec son propriétaire et chargée uniquement pour celui-ci. | [Considérations de sécurité][spec-security] |
| Après le TTL, un serveur peut marquer une tâche comme `failed` et la supprimer | **MAY** | Le laboratoire supprime une tâche expirée et renvoie `-32602` « La tâche a expiré ». | [Interrogation de l'état d'une tâche][spec-polling] |
| Sur HTTP, un serveur rejette un en-tête `Mcp-Name` qui ne correspond pas au corps, avec HTTP 400 et `-32020` | **MUST** (core) | `check_routing_header` | [Validation du serveur Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Mise en pratique dans ce laboratoire

Ces choix ne sont pas des exigences de la spécification. Ce sont des pratiques d'ingénierie qui
rendent le laboratoire plus sûr ou plus facile à suivre.

- **Même erreur pour la tâche d'un autre appelant.** La spécification exige une vérification d'
  autorisation pour chaque requête de tâche, mais ne définit pas d'erreur pour un
  appelant incorrect. Le laboratoire renvoie la même erreur `-32602` « Tâche introuvable » que
  pour une tâche inexistante, afin qu'un appelant ne puisse pas découvrir si la tâche d'un tiers
  existe.
- **Temporisation avec gigue.** Lorsque le serveur suggère un intervalle, le client
  attend cette durée, à laquelle s'ajoute une gigue aléatoire pouvant atteindre 10 %, ce qui répartit la charge entre de nombreux
  clients. Sans suggestion, il augmente le délai à partir d'une seconde, jusqu'à 30 secondes au maximum
  .
- **`Mcp-Name` la validation pour `tasks/*`.** Le tableau des en-têtes core indique
  `Mcp-Name` uniquement pour `tools/call`, `resources/read`, et `prompts/get`, et
  le SDK ne vérifie que ces méthodes. Comme la spécification Tasks demande aux clients
  d'envoyer `Mcp-Name` pour le routage, le laboratoire applique également la règle de validation du serveur core
  à `tasks/*` également, afin qu'un routeur et le serveur ne soient jamais en désaccord sur
  la tâche visée par une requête.
- **Un exécuteur paresseux.** Le rapport simulé progresse d'une étape chaque fois que la
  tâche est chargée, en fonction de l'horloge. Cela rend les tests déterministes.
  Un vrai serveur exécute le travail en arrière-plan ou dans une file d'attente.
- **Stockage SQLite.** SQLite suffit à démontrer qu'une tâche survit à un
  redémarrage. Un déploiement avec plusieurs instances de serveur nécessite un stockage partagé,
  ou un routage par `Mcp-Name` vers l'instance qui héberge la tâche.
- **Un principal local sur stdio.** Stdio ne comporte aucune authentification, donc chaque tâche
  stdio appartient à l'utilisateur local. Sur HTTP, les tâches appartiennent à l'appelant
  authentifié.
- **Jetons de démonstration fixes.** Les tests HTTP acceptent `alice-token` et
  `bob-token`. Un vrai serveur valide les jetons émis par un serveur
  d'autorisation.

> [!WARNING]
> Un identifiant de tâche ne prouve pas que l'appelant est autorisé à voir la tâche. La spécification
> permet à un serveur de traiter les identifiants de tâche comme des jetons porteurs pour l'état qu'il stocke, mais
> elle exige tout de même une vérification d'authentification et d'autorisation pour chaque
> requête de tâche. Associez chaque tâche à l'appelant qui l'a créée.

## Comprendre le serveur

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) définit une seule classe d'extension.
`intercept_tool_call` s'exécute avant le traitement normal des outils par le SDK, ce qui permet de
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

`methods()` enregistre `tasks/get`, `tasks/update`, et `tasks/cancel` en tant qu'
`MethodBinding` objets que le SDK sert uniquement à la version de protocole
2026-07-28. Chaque méthode de tâche charge la tâche de la même façon, dans cet ordre :

1. Vérifier que `Mcp-Name` correspond à `params.taskId` sur HTTP.
2. Vérifier que cette requête a déclaré l'extension.
3. Charger la tâche uniquement pour l'appelant qui en est le propriétaire.
4. Supprimer la tâche et renvoyer une erreur si son TTL est écoulé.
5. Faire progresser le travail simulé jusqu'à l'heure actuelle.

`tasks/cancel` enregistre uniquement l'intention. Une tâche en cours s'arrête à la prochaine
limite d'étape. Une tâche en attente d'une entrée n'a aucun travail en cours, elle est donc
annulée immédiatement. Une tâche déjà terminée conserve son état terminal.

Le laboratoire n'implémente pas `tasks/result` ni `tasks/list`. Ils appartiennent à l'
ancienne API expérimentale des tâches et ne font pas partie de l'extension.

## Comprendre le client

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) propose deux façons d'utiliser une tâche.

- **Transparente.** `TasksClientExtension` déclare l'extension et demande des
  résultats avec `resultType: "task"`. `Client.call_tool` puis interroge la tâche
  pour vous et renvoie le résultat `CallToolResult`final, de sorte que votre code se comporte comme pour un appel
  qui n'a jamais utilisé de tâche.
- **Explicite.** `session.call_tool(..., allow_claimed=True)` renvoie le
  descripteur brut. Enregistrez-le, puis transmettez-le ultérieurement à `TaskClient.wait`, qui interroge la tâche, répond une fois à
  chaque demande d'entrée et renvoie l'état terminal.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` transforme une tâche terminale en ce que `tools/call` aurait
renvoyé. Il déclenche `MCPError` pour `failed` et `TaskCancelledError` pour
`cancelled`.

> [!NOTE]
> La démonstration approuve automatiquement la demande d'entrée afin de fonctionner sans
> vous. Dans un hôte réel, présentez la demande d'élicitation à une personne, comme vous le feriez pour une demande
> directe `elicitation/create` . Une tâche n'est pas un canal plus fiable.

## Vérifier le comportement

Depuis [`solution/python`](solution/python/README.md), lancez les 21 tests de
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

La plupart des tests vérifient également un cas négatif : ils échouent donc pour la bonne raison si
le comportement ne fonctionne plus.

| Test | Ce qu'il démontre |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Sans activation explicite, l'appel renvoie un résultat complet et le magasin de tâches reste vide. Le même appel avec activation explicite crée une tâche. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, et `tasks/cancel` depuis un client qui ne l'a pas déclarée renvoient `-32021` et nomment l'extension. L'annulation rejetée n'a aucun effet. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Un appel qui ne peut pas être exécuté sans tâche est rejeté et aucune tâche n'est créée. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` annonce l'extension en 2026-07-28. Un identifiant sans préfixe est refusé. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Un client ayant activé l'extension reçoit un résultat immédiat de `word_count` et une tâche de `generate_report`. Des arguments invalides renvoient une erreur d'outil, pas une tâche. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` renvoie le résultat final d'une tâche. |
| `test_task_survives_client_and_server_restart` | Un nouveau serveur et un nouveau client utilisant le même fichier SQLite reprennent le descripteur enregistré jusqu'à la fin. Le descripteur enregistré ne contient aucun propriétaire. Un magasin vide renvoie « Tâche introuvable ». |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Avec la gigue désactivée et une horloge simulée, le client attend exactement les intervalles suggérés (250 ms, puis 1000 ms pendant l'attente d'une entrée). Chaque `tasks/*` requête transmet l'identifiant de tâche dans `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Pratique : la gigue ne fait qu'ajouter du temps et reste inférieure à 10 %. Sans suggestion, le délai double jusqu'à 30 secondes. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Un en-tête `Mcp-Name` incorrect ou manquant renvoie HTTP 400 et `-32020`. Le bon en-tête renvoie la tâche. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` répond à `approval-1`, et la tâche reprend puis se termine. Les clés inconnues et répétées sont ignorées. |
| `test_declined_input_completes_with_tool_error_not_failed` | Un refus d'approbation se termine en `completed` avec `isError: true`, et non en `failed`. |
| `test_completed_task_carries_the_tool_result` | Une tâche terminée contient le résultat de l'outil. Une tâche en cours n'a pas encore de résultat. |
| `test_failed_task_carries_the_json_rpc_error` | Une tâche en échec contient `-32603` et un message de statut. `final_result` le déclenche. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Après l'accusé de réception de l'annulation, la tâche est toujours `working`. Elle ne l'est `cancelled` qu'après l'étape suivante. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | L'annulation d'une tâche terminée la laisse `completed`. Une tâche en attente d'une entrée est annulée immédiatement. |
| `test_different_principal_is_denied_the_handle` | Un autre appelant muni du bon identifiant de tâche obtient « Tâche introuvable » avec les trois méthodes de tâche. La tâche du propriétaire se termine toujours. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Les identifiants de tâche inconnus ou expirés renvoient `-32602`, et une tâche expirée est supprimée. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | La trace validée envoyait 2026-07-28 dans chaque requête. Une version rétrogradée ou l'absence de `Mcp-Name` est détectée. |
| `test_fresh_capture_matches_the_committed_trace` | Une nouvelle capture correspond à la trace validée. |
| `test_documented_client_resumes_in_new_processes` | `client.py` s'exécute dans de véritables sous-processus, affiche le rapport présenté plus haut et supprime son répertoire d'état. |

## Dépannage

| Symptôme | Cause et solution |
| --- | --- |
| `-32021` « Le client n'a pas déclaré l'extension requise » | La requête n'a pas déclaré `io.modelcontextprotocol/tasks`. Transmettez `extensions=[TasksClientExtension()]` à `Client`. La déclaration est propre à chaque requête, donc chaque requête de tâche doit l'inclure. |
| `-32602` « Échec de récupération de la tâche : tâche introuvable » | L'identifiant est incorrect, la tâche appartient à un autre appelant ou le serveur a été démarré avec un fichier `--db` différent. |
| `-32602` « Échec de récupération de la tâche : la tâche a expiré » | Le TTL de 15 minutes de la tâche a expiré. Lancez une nouvelle tâche. |
| HTTP 400 avec `-32020` | `Mcp-Name` ne correspond pas `params.taskId`. Envoyez les modèles de requête de tâche depuis `client.py`, qui définit l'en-tête pour vous. |
| `UnexpectedClaimedResult` | Vous avez appelé `session.call_tool` sur un résultat de tâche sans `allow_claimed=True`. Utilisez `Client.call_tool`, ou transmettez `allow_claimed=True` et gérez vous-même le descripteur. |
| `test_fresh_capture_matches_the_committed_trace` échoue après une mise à niveau du SDK | La trace enregistre le nom et la version du client du SDK. Régénérez-la avec `python -W error wire_trace.py` et examinez le diff. |

## Ce que cela remplace

La spécification du 2025-11-25 comportait un utilitaire
[de tâches](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
expérimental dans le protocole de base. Il utilisait un paramètre `task` dans la requête, une méthode bloquante
`tasks/result` et `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) a déplacé
les tâches dans cette extension et a modifié la conception :

- Le serveur décide, pour chaque requête, s'il renvoie une tâche. Le client indique seulement
  qu'il peut en gérer une.
- `tasks/get` renvoie le résultat final directement, donc il n'y a pas de `tasks/result`.
- Il n'y a pas de `tasks/list`découverte, de sorte qu'un appelant ne peut pas découvrir les
  tâches d'un autre appelant.
- Les données fournies en cours d'exécution utilisent `inputRequests` et `tasks/update`, les mêmes structures
  que les requêtes à plusieurs allers-retours.

L'extension n'est pas compatible sur le fil avec la version expérimentale. Ne
copiez pas les anciens `tasks/result` ni les `tasks/list` exemples dans une implémentation actuelle. Le serveur de ce labo répond aux deux méthodes par
l'erreur `-32601` Method
not found.

Ce labo est la suite pratique du paragraphe sur les tâches dans
[les fonctionnalités avancées du protocole](../mcp-protocol-features/README.md#logging-and-extensions),
qui ne présente volontairement pas les tâches. Pour les autres extensions bêta, consultez
[les extensions bêta](../mcp-beta-extensions/README.md).

## Limites

Ces aspects n'ont pas été testés. Considérez-les comme **NON VÉRIFIÉS**.

- Autres langages. Seule la solution Python est documentée ici.
- OAuth réel, TLS et écouteurs réseau. Les tests HTTP utilisent un transport
  ASGI en mémoire et des jetons de démonstration fixes.
- `notifications/tasks` via `subscriptions/listen`. Un serveur **MAY** transmettre
  le statut d'une tâche de cette manière, mais ce labo se limite à l'interrogation périodique.
- La limitation du débit côté serveur pour les clients qui interrogent plus souvent que
  `pollIntervalMs`.
- Le routage par `Mcp-Name` sur plusieurs instances du serveur.
- Les `-32601` réponses pour `tasks/result` et `tasks/list` ont été vérifiées
  à l'aide d'une requête manuelle, et non d'un test.

## Provenance des sources

- [Présentation de l'extension Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  et [présentation des extensions](https://modelcontextprotocol.io/extensions/overview),
  qui indique le stade bêta. Les stades sont définis par
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Spécification et schéma Tasks, épinglés au `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  et
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663 : extension Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  et [SEP-2133 : extensions](https://modelcontextprotocol.io/seps/2133-extensions).
- Pages Core du 2026-07-28 :
  [négociation des extensions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [codes d'erreur](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  et [validation du serveur Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (wheel installé): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` gestion),
  `mcp/server/request_state.py` (`authenticated_principal`), et
  `mcp_types/_types.py` (les types de tâches propres à la version du 2025-11-25).

Revenir au [parcours d'apprentissage des modules](../README.md#lessons-and-sample-projects).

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