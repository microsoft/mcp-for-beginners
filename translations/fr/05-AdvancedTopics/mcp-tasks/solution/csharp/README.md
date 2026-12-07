# Tâches en C# (.NET)

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cette variante utilise le package officiel
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
au lieu d’écrire l’extension à la main. Lisez d’abord
[la présentation de la leçon](../../README.md). La [solution Python](../python/README.md)
constitue le laboratoire complet. Celle-ci est un exemple plus court. Elle montre l’activation facultative, le
handle de tâche, l’interrogation, l’annulation et la façon de lier chaque tâche à l’appelant qui
l’a créée.

## Prérequis

| Outil ou package | Version |
| --- | --- |
| SDK .NET | 10.0.404 (cible `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks est une extension, elle est donc distribuée dans son propre package. Le package
`ModelContextProtocol` de base ne l’inclut pas.

## Fichiers

| Fichier | Rôle |
| --- | --- |
| `TasksReport.csproj` | Le projet et ses versions de packages figées. |
| `ReportTools.cs` | L’outil `generate_report` lent. Il ne connaît pas les tâches. |
| `OwnedTaskStore.cs` | Un wrapper `IMcpTaskStore` qui lie chaque tâche à l’appelant qui l’a créée. |
| `Program.cs` | Le serveur stdio. `AddReportServer` enregistre l’outil et appelle `WithTasks(store)`. |
| `SelfTest.cs` | Cinq vérifications d’acceptation sur le SDK réel, exécutées avec `--self-test`. |

## Exécuter l’auto-test

Dans ce répertoire :

```powershell
dotnet run -- --self-test
```

Le code de sortie est `0` uniquement si toutes les vérifications réussissent. Voici le résultat attendu. Les ID de tâche
changent à chaque exécution.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Les quatre premières vérifications connectent deux appelants, Alice et Bob, au moyen de flux
en mémoire. Chaque appelant a sa propre instance de serveur, mais tous deux partagent un même
magasin de tâches, comme deux utilisateurs connectés d’un même déploiement. La dernière vérification lance ce
programme en tant que serveur stdio dans un processus enfant.

Chaque client fixe `McpClientOptions.ProtocolVersion` à `2026-07-28`, donc un
serveur qui ne parle qu’une révision antérieure fait échouer l’exécution. Il ne revient pas
à une version antérieure.

## Exécuter le serveur

Sans `--self-test`, le programme est un serveur MCP stdio. Configurez un hôte MCP
pour l’utiliser :

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Les journaux sont envoyés sur stderr, car stdout transporte les messages JSON-RPC.

## Fonctionnement

Le serveur active l’extension une seule fois :

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` annonce l’extension `io.modelcontextprotocol/tasks` et
gère `tasks/get`, `tasks/update` et `tasks/cancel`. Par défaut, chaque outil
peut s’exécuter en tant que tâche. Un appel ne devient une tâche que si la requête l’active :

- `CallToolAsync` n’active pas l’extension, le résultat est donc renvoyé directement avec
  `resultType: "complete"`.
- `CallToolAsTaskAsync` ajoute l’extension à la requête. Le serveur renvoie
  un `CreateTaskResult` avec `resultType: "task"`, un ID de tâche et un intervalle
  d’interrogation, puis exécute l’outil en arrière-plan.
- `GetTaskAsync(taskId)` renvoie `working` jusqu’à ce que la tâche atteigne
  `completed`, `failed` ou `cancelled`. Attendez `PollIntervalMs` entre les appels.
- `CancelTaskAsync(taskId)` indique seulement que vous souhaitez arrêter la tâche. Continuez
  l’interrogation pour voir l’état final. Une tâche déjà terminée conserve son
  état.

## Lier les tâches à l’appelant

`InMemoryMcpTaskStore` ne mémorise pas qui a créé une tâche. À lui seul, n’importe quel
client qui connaît un ID de tâche peut lire ou annuler cette tâche. `OwnedTaskStore`
enveloppe le magasin partagé une fois par appelant :

- `CreateTaskAsync` enregistre l’appelant comme propriétaire.
- `GetTaskAsync` renvoie `null` pour la tâche d’un autre appelant. Le SDK
  répond alors `-32602 Unknown task`, la même erreur que pour un ID introuvable, afin que
  personne ne puisse sonder les ID de tâche des autres appelants.
- `SetCancelledAsync` et `ResolveInputRequestsAsync` lèvent cette même erreur
  pour la tâche d’un autre appelant.

Le refus d’annulation doit **lever une exception**. Dans le SDK 2.4.1, le gestionnaire `tasks/cancel`
ignore le `bool` que renvoie `SetCancelledAsync`. Il annule ensuite le
travail en cours si celui-ci s’exécute sur la même instance de serveur, et confirme toujours
la demande. La vérification `different caller denied` échoue si le magasin ignore
l’appelant ou renvoie `false` au lieu de lever une exception.

## Limites

- **Magasin en mémoire.** Les tâches ne survivent pas à un redémarrage. La
  [solution Python](../python/README.md) présente un magasin SQLite durable qui
  reprend une tâche depuis un nouveau processus.
- **L’identité de l’appelant est une chaîne fixe.** stdio n’a qu’un utilisateur local, le
  serveur utilise donc `local:stdio`. Sur HTTP, déduisez l’appelant du
  principal authentifié. Cette liaison HTTP est **NON VÉRIFIÉE** : cet exemple
  ne la met ni en œuvre ni à l’épreuve.
- **Mettez à niveau les deux packages ensemble.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 dépend exactement de `ModelContextProtocol` 2.4.1 (`[2.4.1]`), donc épinglez
  les deux sur la même version. Lisez les
  [notes de version](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  avant la mise à niveau.
- **Mettez d’abord les clients à niveau.** À partir de la version 2.4.1, les résultats Tasks incluent toujours
  `ttlMs`, et une durée de vie illimitée est envoyée sous la forme `"ttlMs": null`. Les clients Tasks
  en version 2.4.0 ne peuvent pas lire ce `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Ce serveur définit `DefaultTimeToLive` sur 15 minutes, il envoie donc un nombre.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->