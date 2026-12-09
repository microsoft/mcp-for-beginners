# Migrer un pair de novembre avec le SDK C#

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pilotez les mêmes anciens et nouveaux pairs MCP figés que dans la
[solution Python](../python/README.md) avec le SDK officiel C#,
`ModelContextProtocol` 2.4.1, et prouvez à partir du trafic réseau quelle révision a été exécutée. Lisez
d'abord la [présentation de la leçon](../../README.md) et la [fiche C#](../../cards/csharp.md).


L'autotest répond aux mêmes questions pour C# que les tests Python
ne répondent pour Python :

- Le client atteint-il 2026-07-28 sans une négociation `initialize` ?
- Revient-il à 2025-11-25 uniquement si vous l'autorisez ?
- Un déclassement silencieux échoue-t-il de façon explicite ?
- Les cas « non pris en charge » et « échec » sont-ils distingués ?

## Prérequis

- **.NET SDK 10.0.404.** Le projet cible `net10.0`.
- **Python 3.10 ou version ultérieure** sur votre `PATH` comme `python`. L'intégration continue utilise 3.13.17. Les
  pairs utilisent uniquement la bibliothèque standard de Python : rien à installer
  avec pip. Pour utiliser un autre interpréteur, définissez la variable d'environnement `PYTHON`,
  par exemple `$env:PYTHON = "py"`.

Le seul paquet NuGet est `ModelContextProtocol` 2.4.1. Après `dotnet restore`,
l'autotest n'a pas besoin de réseau : chaque pair s'exécute sur votre machine, et le pair HTTP
écoute sur `127.0.0.1`.

## Contenu de ce dossier

| Fichier | Rôle |
| --- | --- |
| `MigrationLab.csproj` | Application console. Traite les avertissements comme des erreurs. |
| `Program.cs` | Point d'entrée. Exécute l'autotest. `--trace-dir <folder>` écrit également une trace JSON Lines pour chaque scénario. |
| `SelfTest.cs` | Les sept vérifications. Affiche `PASS` ou `FAIL` pour chacune et se termine avec le code 1 si une vérification échoue. |
| `LabPolicy.cs` | Les règles du labo par-dessus le SDK : `ProveRevision`, la protection de trace `RequireModern`, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync` et un petit vérificateur `outputSchema`. |
| `Wire.cs` | Les enregistreurs et les lanceurs de pairs. |

Les pairs ne sont pas copiés. L'autotest démarre les pairs figés dans
[`../python`](../python/README.md) avec `python`, afin que chaque langage échange
les mêmes octets :

| Pair | Utilisé comme |
| --- | --- |
| `auth_error_peer.py` | Le pair moderne : un serveur strict 2026-07-28. Avec `WEATHER_TOKEN=let-me-in`, `get_forecast` fonctionne. Sans lui, l'appel échoue avec `-32010`. `--guard-discover` refuse également la sonde. |
| `legacy_peer.py` | Un serveur figé 2025-11-25. `--discover-error` détermine sa réponse à `server/discover`. |
| `broken_peer.py` | Un pair hors service qui ne répond jamais (`--mode silent`) ou écrit du contenu non JSON (`--mode garbage`). |
| `http_peer.py` | Un serveur Streamable HTTP figé 2025-11-25 qui répond à `server/discover` avec le code 400, 401 ou 403. |

## Exécution

Depuis la racine du dépôt :

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Sortie attendue. La première ligne affiche le chemin complet sur votre machine, et les
durées varient :

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

L'exécution prend environ 10 secondes, principalement à cause du démarrage des processus Python. Chaque attente
est limitée : les pairs silencieux ont un délai d'expiration de sonde de 0,5 seconde, les pairs hors service échouent
en moins de 6 secondes, et chaque scénario a une échéance de 30 secondes.

Pour conserver les traces réseau, indiquez un dossier :

```powershell
dotnet run --no-build -- --trace-dir traces
```

Chaque fichier contient un objet JSON par message, avec `seq`, `dir`
(`client->server` ou `server->client`), le statut HTTP pour les scénarios HTTP,
et le `message` JSON-RPC. Les traces C# ne sont pas incluses dans le dépôt, car chaque exécution
vérifie les mêmes éléments. Supprimez le dossier lorsque vous avez terminé.

## Enregistrement du trafic réseau

Le SDK n'enregistre pas le trafic réseau à votre place ; le labo le consigne donc sous le client :

- **stdio.** `RecordingClientTransport` enveloppe `StdioClientTransport`. Il
  consigne chaque `JsonRpcMessage` envoyé par le client et chaque message que le SDK
  reçoit en retour.
- **HTTP.** `RecordingHandler`, un `DelegatingHandler` sur le `HttpClient` qu'utilise
  `HttpClientTransport`, consigne chaque corps de requête, ainsi que le statut
  et le corps de la réponse.

`ProveRevision` détermine ensuite l'époque à partir de ces seuls messages. Un
`initialize` réussi prouve qu'il s'agit de l'ancien protocole. Un `server/discover` réussi, suivi uniquement
de requêtes contenant `io.modelcontextprotocol/protocolVersion` dans `_meta`,
prouve qu'il s'agit du protocole moderne. Tout autre résultat n'est pas prouvé.

Trace moderne, abrégée. Aucun `initialize` n'est envoyé, et chaque requête
contient la version :

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

La trace de repli vers l'ancien protocole avec `legacy_peer.py --discover-error method-not-found` :

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Ce que prouve chaque vérification

Les règles en **gras** citent la spécification. Les lignes marquées *pratique* correspondent aux choix d'ingénierie de ce
labo, et non à des exigences de la spécification.

| Vérification | Ce qu'elle prouve | Règle |
| --- | --- | --- |
| 1. Pair moderne, sans `initialize` | Avec `ProtocolVersion` laissé à `null`, le client négocie 2026-07-28 avec `auth_error_peer.py`. Le trafic réseau est exactement `server/discover`, `tools/list`, `tools/call`. Chaque requête contient la version dans `_meta`. `structuredContent` correspond au `outputSchema`, et `RequireModern` réussit. | Un client prenant en charge les deux époques **DEVRAIT** sonder avec `server/discover` avant toute autre requête ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Le pair ancien entraîne un repli | `-32601`, `-32602` et `-32000` sur la sonde entraînent tous `initialize`. `NegotiatedProtocolVersion` est `2025-11-25`, `get_forecast` fonctionne toujours, `ProveRevision` indique qu'il s'agit de l'ancien protocole, et `RequireModern` lève `SilentDowngradeException`. Un résultat de découverte `{}` vide lève `JsonException` et n'envoie aucun `initialize`. | Le repli **NE DOIT PAS** dépendre d'un code d'erreur spécifique ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Le client épinglé refuse le déclassement | Avec `ProtocolVersion = "2026-07-28"`, le client lève `McpException` (« ne prend pas en charge la version de protocole demandée '2026-07-28' ») après la sonde et avant `initialize`. Le trafic ne contient que `server/discover`, et la preuve n'est pas établie. | Un client limité au protocole moderne **DEVRAIT** commencer par une sonde pour échouer de façon déterministe et « afficher à l'utilisateur un message d'erreur exploitable » ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Les pairs silencieux et hors service sont soumis à des délais | Un pair qui ignore la sonde reçoit `notifications/cancelled` après le délai d'expiration de `DiscoverProbeTimeout` de 0,5 seconde, puis `initialize`, et termine sur 2025-11-25. Avec le protocole épinglé, le même pair échoue avec `McpException`. Un pair hors service, qu'il soit silencieux ou qu'il écrive des données incorrectes, échoue avec `TimeoutException` en moins de 6 secondes, et sa trace reste sans preuve concluante. | Les serveurs anciens répondent avec des « erreurs définies par l'implémentation (souvent `-32601` ou `-32602`), ou ne répondent pas du tout » ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). La limite de 6 secondes relève de la *pratique*. |
| 5. L'authentification ne sélectionne jamais une époque | En HTTP, les réponses 401 et 403 à la sonde lèvent `HttpRequestException`, et seul `server/discover` est envoyé. Une réponse 400 vide entraîne un repli vers 2025-11-25, et un client épinglé le refuse. En stdio, le SDK répond à une sonde `-32010` en envoyant `initialize`. `LabPolicy.ConnectAsync` bloque ce `initialize` avant qu'il n'atteigne le trafic réseau, tout en permettant à un pair `-32601` de revenir à l'ancien protocole. | Un client prenant en charge les deux époques **PEUT** essayer d'abord une requête moderne et, en cas de `400 Bad Request`, il **DEVRAIT** examiner le corps ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Les réponses 401 et 403 relèvent de [l'autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), pas de la gestion des versions. Le refus de revenir à l'ancien protocole après `-32010` relève de la *pratique* : le choix délibéré du labo de s'écarter de la lettre de la spécification. |
| 6. Non pris en charge ne signifie pas échec | Avec l'ancien pair, `resources` n'est pas pris en charge, car `ServerCapabilities.Resources` vaut `null`, et aucun `resources/list` n'est envoyé. `get_alerts` n'est pas pris en charge, car `tools/list` ne l'inclut pas, et aucun `tools/call` n'est envoyé. Un appel `get_forecast` sans le jeton échoue avec `-32010`, et le client reste sur 2026-07-28 sans `initialize`. | *Pratique.* Non pris en charge signifie choisir une autre voie. Échec signifie enquêter. |
| 7. Cas négatif du schéma de sortie | Avec `--bad-output`, les deux pairs renvoient `"temperature_c": "warm"` et aucun `conditions`. `CallToolAsync` renvoie ce résultat sans erreur dans les deux époques. `TryToolAsync` le vérifie par rapport au `outputSchema` et signale `failed`. | Les serveurs **DOIVENT** renvoyer des résultats structurés conformes au schéma de sortie, et les clients **DEVRAIENT** les valider ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Chaque vérification échoue pour la bonne raison. Lorsque le contrôle des autorisations dans
`RefusePermissionDowngrade` et le contrôle du schéma étaient désactivés, les vérifications 5 et 7
ont échoué et l'exécution s'est terminée avec le code 1 :

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Comportement du SDK 2.4.1

Ces comportements proviennent des exécutions ci-dessus et de
[`McpClientImpl.cs` en v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
L'autotest vérifie chacun d'eux ; toute modification du SDK qui les altère fait échouer
l'exécution.

- **Toute erreur JSON-RPC sur la sonde entraîne un repli,** sauf `-32020`, `-32021`,
  et `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Cela inclut `-32010`. Le SDK ne traite pas une erreur d'autorisation comme un cas spécial,
  d'où l'enveloppe `ConnectAsync` utilisée par le labo.
- **Les réponses HTTP 400 et 404 entraînent un repli. Les autres statuts, non**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Une réponse 401 ou 403 est signalée comme `HttpRequestException` ; sur HTTP, le SDK
  refuse donc déjà de prendre une erreur d'autorisation pour une indication d'époque.
- **Une expiration de la sonde entraîne un repli**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Le client envoie également `notifications/cancelled` pour la sonde.
- **Un client épinglé sonde toujours,** puis lève `McpException` avant
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Le message indique que le serveur « semble exiger la négociation d'initialisation »,
  même lorsque la sonde a été refusée avec `-32010`. Consultez la trace pour trouver la
  véritable cause.
- **Un résultat de découverte vide n'indique pas un repli.** `{}` lève
  `JsonException`, car des membres `DiscoverResult` obligatoires sont absents. Le
  tableau stdio de la leçon considère qu'« un résultat qui n'est pas un `DiscoverResult` » correspond à l'ancien protocole,
  et le labo Python effectue un repli. Le client C# échoue plutôt de façon explicite.
- **Le client ne valide pas `structuredContent`.** `CallToolAsync`
  renvoie un contenu qui enfreint le `outputSchema` sans erreur. Validez-le
  vous-même, comme le fait `TryToolAsync`.
- **Le lecteur stdio ignore les lignes qui ne sont pas du JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Un pair qui écrit des données incohérentes ressemble à un pair silencieux, et l'enregistreur
  ne peut pas voir ces lignes, car il se trouve en amont de l'analyseur syntaxique.

`SchemaCheck` dans `LabPolicy.cs` ne couvre que les mots-clés utilisés par les schémas du labo :
`type`, `enum`, `required`, `properties`, `items`, et le schéma `false`. En
production, utilisez un validateur complet JSON Schema 2020-12.

## NON VÉRIFIÉ

Ces cas ne sont pas testés ; ce fichier README ne fait donc aucune affirmation à leur sujet au-delà
de ce qu'indique le code source du SDK :

- **`-32022` avec une version mutuelle, ou sans version mutuelle.** Les pairs figés
  ne prennent en charge qu'une seule version moderne ; ils ne peuvent donc pas déclencher le chemin de
  nouvelle tentative du SDK
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` et `-32021` sur la sonde.** Aucun pair figé ne les envoie. Le
  code source relance les deux sans solution de repli
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, redirections et délais d'attente HTTP.** `http_peer.py` ne
  répond qu'aux codes 400, 401 et 403.
- **Linux et macOS.** L'autotest n'a réussi que sous Windows. La CI l'exécute sur
  `ubuntu-24.04`, qui n'a pas encore été observé pour ce projet.
- **Démarrages à froid.** Les pairs répondants reçoivent un
  `DiscoverProbeTimeout` de 10 secondes, comme le suggère la [fiche C#](../../cards/csharp.md).
  L'autotest n'a pas été mesuré sur un agent de compilation fortement sollicité.
- **OAuth et `subscriptions/listen`.** Le labo ne couvre ni l'un ni l'autre.

Retour à la [vue d'ensemble de la leçon](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->