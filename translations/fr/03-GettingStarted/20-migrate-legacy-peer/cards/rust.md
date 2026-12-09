# Fiche de migration Rust

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez cette fiche pour faire passer un pair MCP Rust de la révision 2025-11-25 à
2026-07-28 avec le SDK officiel, `rmcp` 3.12.1. Elle explique comment un client
choisit une révision, quels types de réponse prennent en charge MRTR et où se trouve l’état du serveur
. Elle ne comporte aucun exercice sur les extensions.

Les liens sources pointent vers le
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Les chemins sont relatifs à `crates/rmcp/src`.

## Choisir le point d’entrée

- **Client.** `ServiceExt::serve` utilise toujours l’ancien `initialize`
  handshake (`service/client.rs`, ligne 746). Pour communiquer avec 2026-07-28, appelez
  `ClientServiceExt::serve_with_lifecycle` (ligne 768) avec un
  `ClientLifecycleMode` (lignes 749–762). Les
  [notes de version rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  indiquent que les clients « adoptent ce cycle de vie avec `serve_with_lifecycle` et
  `ClientLifecycleMode::Discover` ou `Auto`".
- **Serveur.** Renvoyez les versions prises en charge depuis
  `ServerHandler::supported_protocol_versions`. Si la liste ne contient aucune version
  lors du handshake, rmcp rejette `initialize` avec `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, lignes 478–505). Sur
  HTTP, utilisez `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (renommé depuis `with_stateful_mode` dans
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Comment Discover et Auto sélectionnent une révision

Les deux modes envoient d’abord `server/discover` , via `discover_startup`
(`service/client.rs`, lignes 1070–1190):

- Le `_meta` de la requête désigne chaque entrée de `preferred_versions` à tour de rôle.
  La version dans `ClientConfig::with_protocol_version` n’est pas utilisée ici.
- Sur un `DiscoverResult`, rmcp choisit la première version préférée que le
  serveur répertorie (`select_protocol_version`, ligne 326). Si aucune ne correspond, il
  renvoie `NoCompatibleProtocolVersion` (ligne 1126). Un
  `preferred_versions` vide renvoie `NoPreferredProtocolVersion` (ligne 1083).
- Sur `-32022`, rmcp réessaie avec la version préférée suivante indiquée dans le
  `data.supported` de l’erreur, ou renvoie `NoCompatibleProtocolVersion`
  (ligne 1169).
- Une réussite qui n’est pas un `DiscoverResult`, par exemple `{}`, renvoie
  `ExpectedInitResult` (ligne 1143). Aucun des deux modes ne fait de repli.
- Toute autre erreur JSON-RPC corrélée indique que le pair est ancien (ligne 1187),
  à l’exception de `-32021` et de `-32020`, qui sont des rejets modernes
  (`is_modern_rejection_code`, ligne 973). Les erreurs de transport sont renvoyées, et ne sont pas
  considérées comme des erreurs d’un pair ancien.
- Sur Streamable HTTP, une réponse 4xx à `server/discover` devient une erreur JSON-RPC corrélée. rmcp conserve l’erreur propre au serveur ou génère
  si le corps est vide ou en texte brut. Les réponses 401 et 403 restent des erreurs de transport `-32600`
  pour un corps vide ou en texte brut.
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  lignes 412–454).

Les modes diffèrent uniquement par l’étape suivante (`service/client.rs`,
lignes 886–964):

- **`Initialize`** n’envoie jamais `server/discover`. Il effectue le `initialize`
  handshake avec la version `ClientConfig` .
- **`Discover { preferred_versions }`** renvoie l’erreur d’un pair ancien :
  « Le mode Discover n’effectue pas de repli » (ligne 902). Il n’a pas de délai d’expiration intégré,
  et continue donc d’attendre si le pair reste silencieux.
- **`Auto { preferred_versions, legacy_version }`** exécute `initialize` après une réponse d’un pair ancien. En cas d’échec, il renvoie
  après une réponse d’un pair ancien. En cas d’échec, il renvoie `LegacyFallbackFailed` avec les deux
  erreurs (lignes 924–937). Il effectue aussi un repli si le pair ne répond pas dans les
  10 secondes (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, ligne 764), puis ignore une
  réponse Discover tardive (lignes 939–951). Le repli `initialize` utilise
  `legacy_version` si elle est `Some`, sinon le `ClientConfig` la version
  (lignes 926–928 et 941–943).

La version `ClientConfig` est définie par défaut sur `ProtocolVersion::LATEST`, qui est
2026-07-28 (`model.rs`, lignes 156–159 et 176). Cette révision n’a pas de
handshake ; un `Auto` repli sans version épinglée envoie `initialize` avec
`"protocolVersion": "2026-07-28"`. Épinglez-la avec
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, ligne 201). Le délai d’expiration de 10 secondes ne peut pas être configuré via
`serve_with_lifecycle` (ligne 862).

### Sélection mesurée

Nous avons exécuté chaque mode contre les pairs figés de la leçon, avec `lifecycle`
l’exemple de la
[solution de base Rust sans état](../../17-stateless-core/solution/rust/README.md).
Les cinq premières lignes utilisent `legacy_peer.py --discover-error <reply>`. Les lignes HTTP
utilisent `http_peer.py --discover-status <status>`. La date indique la révision
signalée par le pair ; toute autre réponse est l’erreur de démarrage `peer_info().protocol_version` signalée par le pair ; toute autre réponse est l’erreur de démarrage
. `Auto` a donné le même résultat, avec ou sans version épinglée
`legacy_version`.

| Réponse du pair | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Aucun résultat après 20 s | 2025-11-25 après 10 s |
| HTTP 400, corps vide | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Serveur Rust 17 | `-32022` | 2026-07-28 | 2026-07-28 |

L’épinglage compte sur le fil, pas dans ce tableau. Lors du repli, une version non épinglée `Auto`
envoie `initialize` avec `"protocolVersion": "2026-07-28"`, tandis qu’une version épinglée `Auto`
envoie 2025-11-25.

Conséquences pour votre client :

- `Auto` effectue un repli sur toute erreur évoquant un pair ancien, y compris `-32602` et
  `-32000`, ainsi qu’en cas de pair lent. Après le démarrage, vérifiez
  `peer_info().protocol_version` et consignez ou refusez toute rétrogradation.
- `Auto` n’effectue pas de repli sur HTTP 401 ou 403 ; un frontal d’authentification ne peut donc pas le forcer à utiliser
  le handshake ancien.
- `Discover` n’effectue jamais de repli, mais ne s’arrête pas en cas de pair silencieux.
  Enveloppez `serve_with_lifecycle` dans `tokio::time::timeout`.
- Un client `Initialize` ne peut pas joindre un serveur qui ne prend en charge que 2026-07-28.

## Le client HTTP Rust existant utilise Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
Dans la leçon 06, `serve_with_lifecycle` appelle
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
sur `StreamableHttpClientTransport` (lignes 20–27). Il affiche la révision sélectionnée
à partir de `peer_info()` (lignes 32 et 40). Son appel
`with_protocol_version(V_2026_07_28)` à (lignes 14–18) n’a aucun effet sur la sélection Discover.
n’a aucun effet sur la sélection Discover.

Comme il n’a pas de repli, il échoue avec tous les pairs anciens. Avec
`http_peer.py`, il se termine avec `-32600` pour une réponse 400 vide, `AuthRequired` pour
401 et `InsufficientScope` pour 403. Son test de fumée vérifie que les requêtes
sont `server/discover`, `tools/list`, puis `tools/call`, avec
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, par requête `_meta`, et sans
`Mcp-Session-Id`.

## Types de réponse prenant en charge MRTR

- **Serveur.** `ServerHandler::call_tool` renvoie `CallToolResponse`, et non
  `CallToolResult` (`handler/server.rs`, ligne 639). `get_prompt` et
  `read_resource` renvoient `GetPromptResponse` et `ReadResourceResponse`
  (lignes 511 et 553). `CallToolResponse` est `Complete`, `InputRequired`, ou
  `Task` (`model/mrtr.rs`, lignes 105–113), et `CallToolResult` convertit avec
  `.into()` (ligne 115). rmcp envoie `input_required` uniquement aux pairs 2026-07-28
  (`handler/server.rs`, lignes 86–113).
- **Client.** `RunningService::call_tool` répond à `input_required` tours
  via votre `ClientHandler`, jusqu’à `DEFAULT_MRTR_MAX_ROUNDS` (10), et
  renvoie une réponse finale `CallToolResult` (`service/client.rs`, ligne 2417 ;
  `model/mrtr.rs`, ligne 53). `Peer::call_tool` envoie un seul tour et considère une réponse MRTR ou de tâche comme inattendue
  envoie un seul tour et considère une réponse MRTR ou de tâche comme inattendue (ligne 1832). Pour examiner la réponse brute, utilisez
  `call_tool_once` (ligne 1583).

Le serveur de la leçon 17 ne renvoie que des résultats `Complete` . Il ne met pas à l’essai
`InputRequired` ni `Task`.

## Conserver l’état en dehors du gestionnaire par requête

Les notes de version rmcp-v3.0.0 indiquent : « RMCP crée un nouveau gestionnaire pour chaque
requête ; l’état persistant doit donc être conservé en dehors du gestionnaire. » La
`StreamableHttpServerConfig` documentation ajoute que les requêtes 2026-07-28 sont « toujours traitées sans état »
quel que soit le paramètre de session hérité
(`transport/streamable_http_server/tower.rs`, lignes 227–230).

Le serveur de la leçon 17 conserve ses paniers dans un `Store` (et un
`Arc<Mutex<HashMap>>`) qu’il clone dans chaque gestionnaire, dans la fabrique de services
(`replica_app` dans la fabrique de services
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Chaque gestionnaire est lié à l’appelant qui l’a créé ; un client qui change de réplique conserve donc son panier, et les autres appelants ne peuvent pas l’utiliser.
Chaque gestionnaire est lié à l’appelant qui l’a créé ; un client qui change de réplique conserve donc son panier, et les autres appelants ne peuvent pas l’utiliser.

## Niveaux et extensions

Rust est de niveau 1 sur la [liste des SDK](https://modelcontextprotocol.io/docs/sdk).
La [page sur les niveaux des SDK](https://modelcontextprotocol.io/community/sdk-tiers)
indique que les SDK de niveau 1 « implémentent toutes les fonctionnalités non expérimentales » et que
« les extensions du protocole (telles que Tasks et MCP Apps) ne sont requises pour aucun niveau ». rmcp 3.12.1 possède des types pour l’extension
, mais cette leçon ne les teste pas. N’affirmez pas que Rust prend en charge les extensions `io.modelcontextprotocol/tasks`
à partir de cette fiche.
à partir de cette fiche.

## Exécuter l’exercice avec un pair ancien

L’ [exercice Rust avec un pair ancien](../solution/rust/README.md) exécute les tests de la leçon avec pair ancien
et pair moderne/contre les pairs Python figés. Depuis
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, exécutez
`cargo test --locked` et attendez-vous à 13 tests réussis dans quatre binaires.

Les tests confirment le tableau de sélection mesurée et ajoutent que :

- **`Discover`** renvoie l’erreur du pair ancien après avoir envoyé uniquement
  `server/discover`, et n’effectue donc jamais de repli silencieux.
- **`Auto`** envoie `initialize` et sélectionne 2025-11-25 pour `-32601`,
  `-32602`, `-32000`, un HTTP 400 vide et 10 secondes de silence. Il
  utilise également `-32010` de la sonde en secours. Face à un pair moderne strict, cela
  se termine par `LegacyFallbackFailed` avec les deux erreurs.
- Après le repli de `Auto`, `initialize` n'a pas de délai d'attente ; il faut donc envelopper le démarrage dans
  `tokio::time::timeout` dans les deux modes.
- rmcp ne valide pas `structuredContent` par rapport à `outputSchema` sur le
  client, c'est pourquoi l'exercice le fait avec `try_tool`.

## Exécuter la vérification de parité

Utilisez Rust 1.100.1 et Python 3.13.17 avec `mcp==2.3.0`. Depuis
`03-GettingStarted\17-stateless-core\solution\rust` :

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Résultat attendu :

- **Cargo :** `4 passed` (tests unitaires) et `2 passed` (`tests/wire.rs`).
- **Test du protocole :** `Ran 5 tests` et `OK`.
- **Test de transcription :** `Ran 1 test` et `OK`. Le test rejoue les neuf étapes
  de la transcription partagée sur le réseau.

Pour reproduire une ligne du tableau de sélection, exécutez l'exemple `lifecycle` avec un
  mode (`initialize`, `discover`, `auto` ou `auto-pinned`) et un pair :

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Résultat attendu : `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Avec
`discover`, attendez-vous à `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` et au code de sortie 1. Les durées varient.

Pour un pair HTTP, démarrez `http_peer.py` dans un terminal. Il affiche
`Serving http://127.0.0.1:<port>/mcp`. Dans un deuxième terminal, transmettez cette URL :

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Pour exécuter le test de fumée du client de la leçon 06, depuis
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient` :

```powershell
cargo test --locked
```

Résultat attendu : `1 passed` de `tests/smoke.rs`.

Ces vérifications couvrent la découverte, l'enveloppe par requête et les erreurs de version,
les indications de cache avec un ordre d'outils fixe, un handle lié à l'appelant sur deux
répliques et la sélection du cycle de vie face à des pairs figés. Elles ne couvrent pas
les rondes MRTR `input_required`, `subscriptions/listen`, les ressources ni aucune
extension.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->