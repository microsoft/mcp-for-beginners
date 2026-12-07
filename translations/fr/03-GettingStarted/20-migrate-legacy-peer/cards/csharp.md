# C# fiche de migration

> Cette leçon cible [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez cette fiche pour faire passer un pair MCP en C# de la révision 2025-11-25 à
2026-07-28 avec le SDK C# officiel 2.4.1. Elle couvre le correctif de
la version 2.4.0 à 2.4.1, HTTP sans état, les clients privilégiant la découverte, les API obsolètes et l’emplacement de
l’extension Tasks.

## Choisir la bibliothèque

- **SDK officiel.** Utilisez le SDK C 2.4.1 sur .NET SDK 10.0.404# runtime 10.0.15 (runtime 10.0.15),
  ciblant `net10.0`. Le C# est de niveau 1 dans la
  [liste des SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1 : hébergement, injection de dépendances et stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1 : serveurs HTTP Streamable
    (`WithHttpTransport` et `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 est fourni par les deux packages.
- **Un seul package, les deux révisions.** Contrairement à Java, il n’existe pas de package « moderne » distinct. Vous choisissez la révision avec
  Il n’y a pas de package « moderne » distinct. Vous choisissez la révision avec `ProtocolVersion` côté serveur et les
  options du client.

## De 2.4.0 à 2.4.1

[La version 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
est sortie le 2026-12-04. C’est un correctif de sérialisation, pas une modification du protocole. La
[vue comparative](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ne touche pas au code de découverte ou de négociation du client. Les trois changements :

- **Contenu annoté
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Dans 2.4.0, le contenu avec `annotations` et les liens de ressources avec `icons`
  ne parvenaient pas à être sérialisés. Le client recevait `-32603` « Une erreur s’est produite. » La version 2.4.1
  corrige le problème.
- **Propriétés null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Les options du sérialiseur par défaut écrivent désormais `null` les propriétés définies par l’utilisateur,
  dans `structuredContent` et dans les arguments d’outil envoyés par les clients. Les
  types du protocole omettent toujours les membres null. Un serveur Tasks écrit désormais toujours `ttlMs`
  (`null` signifie illimité), et un client Tasks 2.4.0 ne peut pas lire
  `"ttlMs": null`. Mettez d’abord à niveau les clients Tasks, ou donnez au magasin une valeur finie
  `DefaultTimeToLive`.
- **Médias d’échantillonnage
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Les données d’image et audio d’échantillonnage ne sont plus encodées deux fois en base64.

Aucun de ces changements n’affecte les appels effectués par les exemples de code de la leçon. Chaque exemple C# exemple
compilé avec `0 Warning(s)` et `0 Error(s)` a réussi sa suite de tests sur les deux
versions. Les vérifications de contrat dans
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) prouvent les deux
correctifs. Sur 2.4.0, elles échouent pour la bonne raison :

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Serveur : HTTP sans état par défaut

`HttpServerTransportOptions.SessionMode` est défini par défaut sur
`HttpServerSessionMode.Stateless` depuis le 2026-07-28 (SEP-2567). `Stateless` est
une propriété pratique qui encapsule `SessionMode`: `Stateless = true` sélectionne
`HttpServerSessionMode.Stateless`. Les exemples de la leçon la définissent explicitement afin que
l’intention soit claire :

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | requêtes 2026-07-28 | `initialize` clients |
| --- | --- | --- |
| `Stateless` (par défaut) | Traitées à chaque requête. Pas de `Mcp-Session-Id`; GET, DELETE et `/sse` sont désactivés. | Pas de session ; chaque requête est indépendante. |
| `Stateful` | Refusée avec `-32022`, ce qui permet à un client à double chemin de rétrograder. | Obtenir une session. |
| `StatefulForInitializeClients` | Traitées à chaque requête sur le même point de terminaison. | Obtenir une session. Utilisez cette option pour migrer les clients progressivement. |

Le mode sans état ne peut pas envoyer de requêtes du serveur vers le client. Utilisez plutôt des requêtes
à plusieurs allers-retours (`input_required`) à la place ; voir
[la leçon 18](../../18-multi-round-trip/README.md). Les options qui n’ont de sens qu’avec des sessions, comme
et `IdleTimeout`, `MaxIdleSessionCount`, sont obsolètes avec
`EventStreamStore`, détermine ce que le serveur accepte : `MCP9006`.

`McpServerOptions.ProtocolVersion` détermine ce que le serveur accepte :

- `null`: les cinq révisions. `initialize` les clients obtiennent la version qu’ils demandent
  , ou `2025-11-25`. Les clients utilisant la découverte obtiennent `2026-07-28`.
- `"2026-07-28"`: le serveur rejette `initialize`.
- Une valeur antérieure : le serveur rejette les métadonnées par requête de 2026-07-28.

## Client : découverte d’abord, puis solution de repli

`McpClientOptions.ProtocolVersion` contrôle la négociation :

- **`null` (par défaut).** Le client privilégie 2026-07-28 et effectue une sonde avec
  `server/discover`. Si la sonde renvoie une erreur ou expire, il utilise la
  `initialize` négociation initiale et rétrograde vers une version proposée par le serveur.
- **`"2026-07-28"`.** Il s’agit à la fois de la version demandée et de la version minimale.
  Le client ne revient jamais à une version antérieure ; il lance plutôt `McpException` . Chaque
  requête inclut `io.modelcontextprotocol/protocolVersion` dans `_meta`.
- **Une version antérieure, telle que `"2025-11-25"`.** Le client ignore la sonde
  et utilise `initialize`.

La sonde attend `DiscoverProbeTimeout`, 5 secondes par défaut. Un processus enfant stdio au démarrage à froid, comme
tel que `dotnet` le chargement d’une DLL sur un agent de compilation occupé, peut dépasser ce délai
Un client épinglé lance alors l’erreur « Le serveur ne prend pas en charge la version de protocole demandée
'2026-07-28' », tandis qu’un client non épinglé revient discrètement à
`initialize`. Augmentez le délai d’attente pour les pairs qui démarrent à froid :

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Cela s’est produit lors de la validation de la version 2.4.1. Lorsque plusieurs suites s’exécutaient en même temps,
les tests du client SDK stdio des leçons 17 et 18 échouaient avec cette erreur. Exécutées
séparément, les deux suites ont réussi deux fois.

## Les API obsolètes génèrent des avertissements à la compilation

Roots, Sampling et Logging partagent un diagnostic `MCP9005`. Chaque message indique
« La *fonctionnalité* fonctionnalité est obsolète depuis la version 2026-07-28 de la spécification
et pourrait être supprimée dans une version ultérieure. Consultez SEP-2577 pour plus d’informations. »
Les membres concernés :

- Roots : `McpClientHandlers.RootsHandler` et `McpServer.RequestRootsAsync`.
- Sampling : `McpClientHandlers.SamplingHandler`, tous deux `McpServer.SampleAsync`
  les surcharges, `McpServer.AsSamplingChatClient`et
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging : `McpServer.AsClientLoggerProvider`.

Traitez chaque avertissement comme une tâche de migration. Remplacez les requêtes du serveur vers le client par des requêtes
à plusieurs allers-retours au lieu de supprimer l’avertissement. Si vous devez
conserver un appel pour les anciens pairs, supprimez l’avertissement `MCP9005` uniquement autour de cet appel. Autres
API obsolètes à repérer : `MCP9004` (SSE héritée), `MCP9006` (réservées aux sessions
options HTTP), et `MCP9007` (`AuthorizationRedirectDelegate`; utilisez
`AuthorizationCallbackHandler`). Consultez la
[liste des diagnostics](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Les exemples C# de ce dépôt sont compilés sans avertissement, donc aucun d’eux
n’appelle ces API.

## Tasks est un package distinct

L’extension Tasks est distribuée sous la forme de
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Son package dépend précisément de `ModelContextProtocol [2.4.1]`, mettez donc les deux à niveau
ensemble. Elle n’est pas marquée comme expérimentale.

- Serveur : `WithTasks(store)` annonce `io.modelcontextprotocol/tasks` et
  sert `tasks/get`, `tasks/update`, et `tasks/cancel`.
- Client : `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, et
  `CallToolWithPollingAsync`.

Deux lacunes à combler vous-même :

- `InMemoryMcpTaskStore` ne lie pas une tâche à son appelant.
- Le `tasks/cancel` gestionnaire accuse réception de la requête même lorsque le magasin
  la refuse. Pour refuser une annulation, le magasin doit lancer une exception.

L’ [exemple C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
montre l’activation explicite, l’interrogation périodique, l’annulation et un magasin qui lie chaque tâche à son appelant.

## Exécution

Utilisez .NET SDK 10.0.404 et Python 3.13.17. Les tests Python n’utilisent que la
bibliothèque standard. Chaque bloc part de la racine du dépôt.

Cœur sans état
([leçon 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Allers-retours multiples
([leçon 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Tests de fumée du module 03 et vérifications de contrat du SDK : compilez les sept projets répertoriés
dans le [guide des tests .NET](../../tests/dotnet/README.md), puis exécutez :

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks :

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Voici les résultats attendus avec la version 2.4.1 :

- **Compile:** `0 Warning(s)` et `0 Error(s)` pour chaque projet.
- **Test de protocole de la leçon 17:** `Ran 5 tests` et `OK`.
- **test de transcription de la leçon 17:** `Ran 1 test` et `OK`. Le test rejoue les
  neuf étapes de la transcription de protocole partagée, de
  `first-request-without-discovery` à `missing-envelope`.
- **Test de protocole de la leçon 18:** `Ran 5 tests` et `OK`.
- **Tests de fumée:** trois `PASS contract` lignes (épinglage du protocole, sortie structurée nullable
  et contenu annoté), puis
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** cinq `PASS` vérifications, puis
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Ces vérifications couvrent la découverte, l’enveloppe par requête et les erreurs de version,
les indications de cache, les handles liés à l’appelant, les requêtes à plusieurs allers-retours et
l’extension Tasks. Elles ne couvrent ni `subscriptions/listen` ni l’autorisation.

## Exécuter le test avec un pair ancien

L’ [auto-test de migration C# d’auto-test de migration](../solution/csharp/README.md) utilise les pairs Python figés dans
les pairs Python dans [`solution/python`](../solution/python/README.md) avec le SDK
2.4.1. Il enregistre les échanges sur le réseau et prouve quelle révision a été utilisée. Python
3.10 ou version ultérieure est nécessaire sur votre `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Attendez-vous à sept `PASS` vérifications, puis
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

L’exécution confirme le comportement du client décrit ci-dessus et révèle des détails que cette
fiche ne couvre pas autrement :

- **Chaque erreur JSON-RPC lors de la sonde entraîne un repli,** y compris `-32601`,
  `-32602`, `-32000`, ainsi que l’erreur d’autorisation `-32010`. Sur stdio, le
  client non épinglé envoie `initialize` après un `-32010`. L’
  `ConnectAsync` wrapper du labo arrête cette requête `initialize` avant qu’elle n’atteigne le réseau.
- **Les réponses HTTP 401 et 403 n’entraînent pas de repli.** Elles sont renvoyées comme
  `HttpRequestException`, et seule `server/discover` est envoyée. Une réponse HTTP 400 vide entraîne un repli.
  Une réponse HTTP 400 vide entraîne un repli.
- **L’expiration du délai de la sonde envoie `notifications/cancelled`,** puis `initialize`.
- **Un client épinglé effectue toujours une sonde,** puis lance une exception `McpException` avant
  `initialize`. Après un `-32010`, le message indique toujours que le serveur « semble
  exiger la négociation initiale », alors consultez la trace pour connaître la véritable cause.
- **Un résultat de découverte `{}` vide provoque une exception `JsonException`** au lieu de revenir
  à une version antérieure.
- **Le client ne valide pas `structuredContent` par rapport à `outputSchema`.**
  Validez-le vous-même.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->