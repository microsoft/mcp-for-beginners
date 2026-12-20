# Migrer un pair de novembre et prouver quel protocole a été utilisé

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mettre à niveau un SDK ne vous indique pas quel protocole votre connexion utilise. Un
client conçu pour 2026-07-28 peut tout de même finir par communiquer avec un ancien
serveur en 2025-11-25, sans qu'aucune erreur ne se produise. Dans ce labo, vous sondez des pairs anciens et nouveaux, basculez
vers la révision de novembre uniquement si vous l'avez autorisé, et enregistrez une trace réseau
qui prouve quelle révision a été utilisée.

Imaginez un appel téléphonique où vous commencez par demander : « Parlez-vous le nouveau
dialecte ? » S'ils répondent dans ce dialecte, vous continuez. S'ils disent : « Oui, mais uniquement
dans ces versions », vous en choisissez une et gardez le nouveau dialecte. S'ils sont
perplexes ou ne répondent pas, vous passez à l'ancien dialecte, mais uniquement si vous y êtes
autorisé. Et s'ils disent : « Vous n'êtes pas autorisé à appeler ce numéro », vous
ne changez pas de dialecte. Vous demandez une autorisation.

## Objectifs d'apprentissage

- Comparer sur le réseau une connexion 2025-11-25 avec une connexion 2026-07-28.
- Sonder avec `server/discover` et gérer tous les résultats définis par la spécification.
- Créer un client qui exige 2026-07-28 et échoue clairement au lieu de rétrograder.
- Exclure les erreurs d'autorisation de votre logique de repli.
- Signaler différemment une fonctionnalité non prise en charge et une fonctionnalité qui a échoué.
- Trouver les différences de migration pour Python, TypeScript, C#, Java et Rust, et
  vérifier chacune à l'aide d'une transcription réseau commune.

## Prérequis

Commencez par terminer [requêtes sans état et handles explicites](../17-stateless-core/README.md).
Cette leçon présente `server/discover`, `_meta` par requête et la
transcription réseau commune réutilisée dans ce labo.

| Langage | Environnement d'exécution | SDK épinglé | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solution Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Solution TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Solution C#](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Solution Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Solution Java](solution/java/README.md) |

Le labo fonctionne hors ligne. Chaque pair est un processus local ; aucune ressource cloud ni
aucun identifiant n'est nécessaire. Python est le parcours principal, et les pairs Python figés
dans [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) servent à tous les langages. Les solutions TypeScript,
C#, Rust et Java pilotent ces mêmes pairs avec leur propre SDK et
enregistrent leur propre trace. Le SDK Java 2.2.0 n'a pas de repli automatique ; la solution Java
fait donc de la rétrogradation un choix explicite. Chaque langage dispose également d'une
[fiche de migration](#language-deltas). Go n'est mentionné qu'à titre de référence.

## Ce qui a changé entre les révisions

Le [journal des modifications 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
supprime la négociation `initialize` et les sessions (SEP-2575, SEP-2567). Voici
les différences visibles sur le réseau :

| | 2025-11-25 (avant) | 2026-07-28 (après) |
| --- | --- | --- |
| Ouverture | `initialize`, puis `notifications/initialized` | Sonde `server/discover` facultative |
| Emplacement de la version | Dans la négociation, une fois par connexion | Dans `_meta` pour chaque requête |
| Identité du serveur | `serverInfo` dans le résultat `initialize` | `io.modelcontextprotocol/serverInfo` dans le résultat `_meta` |
| État | Une session par connexion (`Mcp-Session-Id` sur HTTP) | Aucun ; chaque requête est autonome ([cycle de vie](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Résultats | Objets résultat simples | Incluent `resultType`, par exemple `"complete"` (SEP-2322) ; les résultats de listes incluent aussi `ttlMs` et `cacheScope` (SEP-2549) |
| Incompatibilité de version | Le serveur choisit une version dans sa réponse | `-32022` `UnsupportedProtocolVersionError` avec `data.supported` ([gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

En Python, la modification côté serveur est minime. `MCPServer` remplace `FastMCP`, et le
même processus accepte toujours la négociation d'un ancien client. C'est pourquoi un seul serveur,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), a produit les traces avant
et après ci-dessous :

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

C'est dans la modification du client que se cachent les rétrogradations. Les couches créées à la main parlent toujours
2025-11-25 avec le SDK 2.3.0. `Client` sonde par défaut :

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

La [fiche Python](cards/python.md) présente l'avant et l'après au complet, avec le
tableau des modes et les traces capturées.

## Lire le réseau : avant, après et repli

Voici la transcription annotée du labo. Elle est constituée des trois traces validées
dans [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Chaque ligne `→` ou `←`
est un message JSON-RPC compacté, avec `…` à la place des champs supprimés.
`→` va du client vers le serveur, et `←` du serveur vers le client.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Les fichiers de trace contiennent également des enregistrements `event` tels que `probe` et `negotiated`.
Ce sont les notes du client, et non des messages réseau. `prove_revision()` les ignore
et détermine l'époque à partir des seuls messages.

> [!TIP]
> Cette transcription est destinée à la lecture. La version vérifiée par machine se trouve dans
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), dans la
> leçon sur le cœur sans état. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> la rejoue contre le serveur de n'importe quel langage, comme le montre
> [Vérifier chaque langage à l'aide d'une transcription commune](#check-every-language-against-one-transcript).

## Décider quand effectuer le repli

Les [règles de compatibilité ascendante de stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
indiquent qu'un client prenant en charge les deux époques **DEVRAIT** sonder avec `server/discover`
avant toute autre requête. Le résultat détermine l'époque :

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Le repli **NE DOIT PAS** dépendre d'un code d'erreur spécifique, car les anciens
serveurs répondent à une requête inconnue antérieure à `initialize` par des « erreurs définies par
l'implémentation (souvent `-32601` ou `-32602`), ou ne répondent pas du tout »
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Résultats de stdio

| Résultat de la sonde | Décision de la spécification | `negotiate()` de ce labo | `mode="auto"` du SDK 2.3.0 | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moderne. Sélectionner une version de `supportedVersions`. | Moderne | Moderne | `test_discover_success_runs_modern` |
| (b) `-32022` avec une version commune | Moderne. Utiliser une version listée ; ne pas effectuer de repli. | Réessaie une fois avec cette version | Réessaie une fois | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, aucune version commune | Moderne. Ne pas effectuer de repli. | `NoMutualVersionError` | Déclenche une erreur si `supported` ne liste que des versions modernes ; sinon, effectue un repli | `test_no_mutual_version_never_falls_back` |
| `-32020` ou `-32021` | Les erreurs modernes reconnues identifient un serveur moderne | `ModernPeerError` | Effectue un repli | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, une autre erreur ou un résultat qui n'est pas un `DiscoverResult` | Ancien. Effectuer un repli. | Effectue un repli uniquement si cela est autorisé | Effectue un repli | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Aucune réponse avant l'expiration du délai | Ancien. Effectuer un repli. | Effectue un repli uniquement si cela est autorisé ; le délai peut être injecté | Effectue un repli après 10 secondes | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Erreur d'autorisation (`-32010`, code défini par l'implémentation utilisé par ce labo) | À la lettre, « toute autre erreur », donc ancien | `PermissionDeniedError` ; n'effectue jamais de repli | Effectue un repli | `test_permission_error_on_the_probe_never_falls_back` |

La colonne du SDK provient de `negotiate_auto` dans
`mcp/client/_probe.py` (L52-114). Le SDK réessaie en cas de `-32022` commun (L72-77)
et envoie `initialize` pour toute autre erreur JSON-RPC (L80-81). Le délai d'expiration de sa sonde
est `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

La ligne concernant l'autorisation constitue l'unique écart délibéré du labo par rapport à la lettre
de la spécification. La
[page sur la gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
indique que tout ce qui n'est pas une erreur moderne reconnue « identifie un serveur ancien ».
Le labo considère qu'une erreur d'autorisation ne constitue une preuve ni dans un sens ni dans l'autre, et
s'arrête. Un client peut toujours adopter cette approche : un client moderne uniquement échoue de toute façon ici,
et envoyer `initialize` sans autorisation ne résout pas le problème
d'autorisation.

### Résultats de Streamable HTTP

Sur HTTP, un client compatible avec les deux époques **PEUT** essayer d'abord une requête moderne. En cas de
`400 Bad Request`, il **DEVRAIT** examiner le corps : une erreur moderne reconnue
signifie qu'il faut réessayer ou corriger la requête, et un corps vide ou non reconnu signifie qu'il faut
effectuer un repli
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Réponse | Ce labo | Test |
| --- | --- | --- |
| 400 avec un corps vide | Candidat ancien. Effectue un repli uniquement si cela est autorisé. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 ou 403 | `PermissionDeniedError`, même si l'ancien protocole est autorisé | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx ou expiration du délai | `PeerUnavailableError`. Une panne ne prouve pas l'époque. | Couvert par le code de politique ; aucun pair figé |

La règle HTTP concerne les corps `400`. Un `401` ou un `403` provient de
[l'autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
et non de la gestion des versions ; le labo ne l'interprète donc jamais comme une indication d'époque. La
politique de sonde du SDK TypeScript fait le même choix. Le `mode="auto"` du SDK 2.3.0 ne le fait pas : sur HTTP,
un 401 nu devient une erreur JSON-RPC et le client rétrograde.
`test_sdk_auto_mode_downgrades_on_a_bare_401` consigne ce comportement pour que vous
puissiez comprendre pourquoi le labo l'encapsule.

> [!IMPORTANT]
> Une rétrogradation provoquée par l'absence de jeton masque le véritable problème. Le client
> se connecte en 2025-11-25, puis échoue plus tard ou fonctionne avec moins de fonctionnalités, et
> personne ne vérifie les identifiants. Signalez les erreurs d'autorisation avant d'examiner
> l'époque.

## Faire échouer une rétrogradation silencieuse

La matrice de compatibilité de la spécification indique qu'un client moderne uniquement échoue face à un serveur ancien,
et que le client **DEVRAIT** sonder d'abord afin d'échouer
de manière déterministe et de « présenter à l'utilisateur un message d'erreur exploitable »
([gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Le labo applique cette règle de deux façons :

1. **À la connexion.** `negotiate(allow_legacy=False)` déclenche
   `DowngradeRefusedError` lorsque la sonde indique un serveur ancien.
2. **À partir de la trace.** `require_modern(records)` déclenche `SilentDowngradeError`
   à moins que le réseau ne montre un `server/discover` réussi et que chaque requête ultérieure
   ne contienne `2026-07-28` dans `_meta`. Utilisez-le comme garde-fou CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` couvre les deux cas.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` montre
pourquoi le second garde-fou est important : `Client(mode="2026-07-28")` n'envoie aucune sonde, donc
l'ancien pair exécute le `tools/call` avant que le SDK ne rejette la réponse. La trace
montre que l'appel a été exécuté, et `require_modern` le signale.

## Non pris en charge ne signifie pas échec

Lorsqu'un pair n'annonce pas une capacité ou ne répertorie pas un outil, le labo
signale `unsupported` et n'envoie rien. Un résultat `failed` signifie que la requête
est partie et qu'un problème est survenu : une erreur JSON-RPC, `isError`, ou un résultat qui
enfreint le `outputSchema` de l'outil. Ces deux cas nécessitent des correctifs différents. « Non pris en charge »
signifie que vous choisissez une autre voie. « Échec » signifie que vous enquêtez.

La [spécification des outils](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
stipule que les serveurs **DOIVENT** renvoyer des résultats structurés conformes au schéma
de sortie, et que les clients **DEVRAIENT** les valider. Le SDK 2.3.0 valide lors de
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) et lève l'erreur « Contenu structuré non valide renvoyé par l'outil » (L1154). Le
labo signale cela comme `failed`, dans les deux ères.

| Cas | Résultat | Test |
| --- | --- | --- |
| `structuredContent` correspond à `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` enfreint `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Pair historique sans la capacité des ressources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Différences entre les versions linguistiques

Chaque SDK conserve quelque part le 2025-11-25 comme valeur par défaut ; une mise à niveau seule peut donc
vous laisser sur l'ancienne révision. Ce tableau indique les changements à effectuer. Chaque fiche contient
les détails et les lignes sources.

| Langage | Avant (style 2025-11-25) | Après (2026-07-28) | Piège de rétrogradation | Source | Fiche |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` avec `mode="auto"` ou `mode="2026-07-28"` | Sur HTTP, `mode="auto"` rétrograde sur un 401 nu ; un épinglage n'envoie aucune sonde | [Migration vers v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x ; `server.connect(new StdioServerTransport())` ; `client.connect(transport)` | Client, serveur et cœur 2.4.0, plus `@modelcontextprotocol/node` 2.1.2 ; `serveStdio()` ou `createMcpHandler()` avec `toNodeHandler()` ; `versionNegotiation: { mode: 'auto' }` | La valeur par défaut `connect()` correspond toujours à la négociation de 2025 | [Prise en charge de 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP avec état ; `ProtocolVersion` laissé sur une révision antérieure | `ProtocolVersion = "2026-07-28"` dans les options du serveur et du client ; `WithHttpTransport(o => o.Stateless = true)` | Un client sans version épinglée bascule après un `DiscoverProbeTimeout` de 5 secondes, que peut manquer un démarrage à froid | [Publication v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` et `.client`, y compris le serveur historique sans état | `io.modelcontextprotocol.modern.server.McpServer` et `.modern.client.McpClient` ; Spring AI `protocol=MODERN` | Le serveur historique sans état n'est pas en 2026-07-28 ; Spring AI reste sur l'ancienne version sans le paramètre | [Publication v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve` ; `with_stateful_mode` | `serve_with_lifecycle` avec `ClientLifecycleMode::Discover` ou `Auto` ; `with_legacy_session_mode(false)` | `serve()` exécute toujours `initialize` | [Publication rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go et Ruby ne font pas partie des parcours de ce cours. Les
[notes de référence sur Go et Ruby](cards/reference-go-ruby.md) couvrent le
`StreamableHTTPOptions.Stateless` de Go 1.9.0 et le bus d'abonnement de Ruby 1.13.0.

> [!NOTE]
> Les lignes de différences proviennent des notes de publication et du code source de chaque SDK. Le
> transcript partagé ci-dessous a été exécuté dans chaque langage le 2026-12-04. Chaque fiche
> indique lesquels de ses autres extraits son auteur a exécutés.

### Vérifier chaque langage avec un même transcript

Le serveur central sans état de chaque langage rejoue le même
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) en neuf étapes avec
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Exécutez chacun depuis
`03-GettingStarted/17-stateless-core/solution/<language>` :

| Langage | Dossier | Compilation | Test du transcript | Exécution ici |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Oui : `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` puis `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Oui, avec une solution de contournement pour stdio (voir ci-dessous) |
| C# | `dotnet` | `dotnet restore` puis `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Oui : `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Oui : `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Oui : `Ran 1 test`, `OK` |

Les commandes utilisent des chemins Windows. Sur macOS ou Linux, utilisez des barres obliques.
L'intégration continue d'exemple exécute le même transcript pour les cinq langages.

Le transcript a révélé un écart dans un SDK. Le `serveStdio` du SDK TypeScript 2.4.0
cesse de vérifier la version du protocole après la première requête moderne ; une
version non prise en charge a donc atteint le serveur au lieu de renvoyer `-32022`. La
solution TypeScript ajoute une vérification étiquetée pour chaque requête. La
[fiche TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
l'explique.

La [matrice des capacités](capability-matrix.md) répertorie, pour chaque fonctionnalité et
langage, le test qui la démontre, les cas qui sont censés ne pas être pris en charge,
et la raison pour laquelle une cellule est NON VÉRIFIÉE.

L'[observation distante facultative datée](remote-observations/README.md) montre
pourquoi cette distinction est importante : le 5 décembre, Microsoft Learn a refusé la découverte
moderne, tandis qu'une connexion historique sélectionnée séparément a négocié 2025-06-18.
Les captures ne modifient pas la cible de juillet du cours. Le labo normal reste hors ligne.

## Les niveaux et les outils répondent à des questions différentes

- **Niveaux des SDK.** Sur la [liste des SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust et Ruby sont de niveau 1 et Java de niveau 2. Un niveau ne garantit pas
  la prise en charge des extensions : la [page sur les niveaux des SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  indique que les extensions comme Tasks « ne sont requises pour aucun niveau ».
- **Trois vérifications, trois questions.** La restauration d’un paquet répond à la question « Les versions épinglées
  se résolvent-elles ? Une vérification [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  réussie répond à la question « Ce serveur a-t-il répondu à ce client précis ? » Un scénario de
  [conformité en amont](https://github.com/modelcontextprotocol/conformance)
  répond à la question « Le serveur se comporte-t-il comme ce scénario le prévoit ? »
  Conformance v0.1.16 a été publié le 2026-03-27, avant la révision du 2026-07-28
  ; vérifiez donc qu’un scénario couvre bien la révision visée. Aucun des
  trois contrôles ne vous indique quelle révision a été utilisée lors d’une connexion donnée. La trace, elle,
  le fait.

## Exécuter le labo

Depuis [`solution/python`](solution/python/README.md), installez le SDK épinglé
et essayez un pair moderne, puis un pair historique :

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Résultat attendu :

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

La deuxième commande se termine avec le code 1, volontairement. La
[solution Python](solution/python/README.md) répertorie les autres pairs : un silencieux,
un qui renvoie des données erronées et un qui refuse l'accès avec une erreur d'autorisation.

## Vérifier

Depuis `solution/python`, exécutez :

```powershell
python -W error -m unittest -v test_migration
```

Attendez-vous à `Ran 25 tests` et `OK`. La suite n'a pas besoin du réseau, et les tests
qui attendent un pair silencieux passent après un délai de 0,5 seconde au lieu de rester en pause. Elle
vérifie également que :

- Les traces validées d'avant, d'après et de repli démontrent 2025-11-25,
  2026-07-28 et un repli intentionnel, et une nouvelle capture leur correspond
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- Le SDK 2.3.0 rejette une annotation `x-mcp-header` sur un paramètre `float` lorsque
  vous enregistrez l'outil (`test_x_mcp_header_is_validated_at_registration`).
  La [spécification des outils](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  autorise l'annotation uniquement sur les paramètres de type entier, chaîne et booléen.

Le [fichier README de la solution Python](solution/python/README.md#verify) indique ce que démontrent
les 25 tests.

## Provenance des sources

- Spécification 2026-07-28 :
  [compatibilité ascendante de stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [compatibilité ascendante de Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [cycle de vie](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [outils](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  et le [journal des modifications](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0` : `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py` et
  `src/mcp/server/mcpserver/tools/base.py`. Les
  [notes de publication v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  décrivent la validation de `x-mcp-header` au moment de l'enregistrement (#3620).
- Les sources TypeScript, C#, Java, Rust, Go et Ruby sont répertoriées dans chaque
  [fiche](#language-deltas).
- Les pairs figés dans `solution/python` n'utilisent que la bibliothèque standard pour
  leurs octets de protocole ; une mise à niveau du SDK ne peut donc pas modifier ce qu'ils envoient.

Revenir au [parcours d'apprentissage du module](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->