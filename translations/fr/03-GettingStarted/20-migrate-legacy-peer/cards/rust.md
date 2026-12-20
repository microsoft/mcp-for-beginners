# Fiche de migration Rust

> Cette leçon vise la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez cette fiche pour faire passer un pair MCP Rust de la révision 2025-11-25 à la
révision 2026-07-28 avec le SDK officiel, `rmcp` 3.12.1. Elle explique comment un client
sélectionne une révision, les types de réponse compatibles avec MRTR et où se trouve l’état du serveur.
Elle ne comporte aucun exercice sur les extensions.

Les liens vers les sources pointent vers la
[`rmcp-v3.12.1` balise](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Les chemins sont relatifs à `crates/rmcp/src`.

## Choisir le point d’entrée

- **Client.** `ServiceExt::serve` utilise toujours l’ancien `initialize`
  handshake (`service/client.rs`, ligne 746). Pour utiliser 2026-07-28, appelez
  `ClientServiceExt::serve_with_lifecycle` (ligne 768) avec un
  `ClientLifecycleMode` (lignes 749–762). Les
  [notes de publication de rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  indiquent que les clients « optent pour ce cycle de vie avec `serve_with_lifecycle` et
  `ClientLifecycleMode::Discover` ou `Auto`".
- **Serveur.** Renvoyez les versions que vous prenez en charge depuis
  `ServerHandler::supported_protocol_versions`. Si la liste ne contient aucune version
  dans le handshake, rmcp rejette `initialize` avec `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, lignes 478–505). Avec
  HTTP, utilisez `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (renommé depuis `with_stateful_mode` dans
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Comment Discover et Auto sélectionnent une révision

Les deux modes envoient d’abord `server/discover` via `discover_startup`
(`service/client.rs`, lignes 1070–1190):

- Le `_meta` de la requête désigne chaque entrée de `preferred_versions` à tour de rôle.
  La version dans `ClientConfig::with_protocol_version` n’est pas utilisée ici.
- Lors d’un `DiscoverResult`, rmcp choisit la première version préférée que le
  serveur répertorie (`select_protocol_version`, ligne 326). Si aucune ne correspond, il
  renvoie `NoCompatibleProtocolVersion` (ligne 1126). Un
  `preferred_versions` renvoie `NoPreferredProtocolVersion` (ligne 1083).
- Avec `-32022`, rmcp réessaie avec la version préférée suivante répertoriée dans l’
  `data.supported` erreur, ou renvoie `NoCompatibleProtocolVersion`
  (ligne 1169).
- Une réussite qui n’est pas un `DiscoverResult`, comme `{}`, renvoie
  `ExpectedInitResult` (ligne 1143). Aucun des deux modes ne fait de repli.
- Toute autre erreur JSON-RPC corrélée indique que le pair est ancien (ligne 1187),
  à l’exception de `-32021` et de `-32020`, qui sont des rejets modernes
  (`is_modern_rejection_code`, ligne 973). Les erreurs de transport sont renvoyées, et ne sont pas
  considérées comme le signe d’un pair ancien.
- Avec Streamable HTTP, une réponse 4xx à `server/discover` devient une erreur JSON-RPC corrélée. rmcp conserve l’erreur propre au serveur ou génère
  une erreur pour un corps vide ou en texte brut. Les réponses 401 et 403 restent des erreurs de transport `-32600`
  lignes 412–454
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  Les modes ne diffèrent que par la suite).

lignes 886–964 (`service/client.rs`,
n’envoie jamais):

- **`Initialize`** . Il effectue le `server/discover`handshake avec la `initialize`
  version. `ClientConfig` renvoie l’erreur d’un pair ancien :
- **`Discover { preferred_versions }`** « Le mode Discover n’effectue pas de repli »
  ligne 902 (. Il n’a pas de délai d’expiration intégré,)et continue donc d’attendre si le pair reste silencieux.
  exécute
- **`Auto { preferred_versions, legacy_version }`** après une réponse d’un pair ancien. En cas d’échec, il renvoie `initialize` avec les deux
  erreurs `LegacyFallbackFailed` lignes 924–937
  . Il effectue aussi un repli si le pair ne répond pas dans les (10 secondes), ligne 764
  , puis ignore une (`DEFAULT_AUTO_DISCOVER_TIMEOUT`réponse Discover tardive)lignes 939–951
  . Le repli (utilise)si c’est `initialize` , sinon la
  `legacy_version` version `Some`lignes 926–928 et 941–943 `ClientConfig` La version
  (est définie par défaut sur).

, qui correspond à `ClientConfig` , lignes 156–159 et 176 `ProtocolVersion::LATEST`. Cette révision n’a pas de
2026-07-28 (`model.rs`handshake ; ainsi, un repli sans version épinglée)envoie
avec `Auto` . Épinglez-la avec `initialize` , ligne 201
`"protocolVersion": "2026-07-28"`. Le délai de 10 secondes n’est pas configurable via
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`ligne 862)Sélection mesurée
`serve_with_lifecycle` (Nous avons exécuté chaque mode avec les pairs figés de la leçon, en utilisant l’exemple de la).

### solution Rust sans état

Les cinq premières lignes utilisent `lifecycle`
. Les lignes HTTP
[utilisent](../../17-stateless-core/solution/rust/README.md).
. Une date indique la révision que le pair `legacy_peer.py --discover-error <reply>`a signalée ; toute autre valeur correspond à l’
erreur de démarrage. `http_peer.py --discover-status <status>`a donné le même résultat, avec ou sans version épinglée
Réponse du pair `peer_info().protocol_version` Aucun résultat après 20 s
2025-11-25 après 10 s `Auto` HTTP 400, corps vide
`legacy_version`.

| HTTP 401 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | HTTP 403 | Serveur Rust 17 |
| Épingler la version influe sur le protocole, pas sur ce tableau. En cas de repli, sans version épinglée, | 2025-11-25 | `-32600` | 2025-11-25 |
| envoie | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| avec | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| , tandis qu’une version épinglée | `-32022` | 2026-07-28 | 2026-07-28 |

envoie 2025-11-25. `Auto`
Conséquences pour votre client : `initialize` rétrograde en présence de toute erreur évoquant un pair ancien, y compris `"protocolVersion": "2026-07-28"`et `Auto`
, ainsi qu’en cas de pair lent. Après le démarrage, vérifiez

et consignez ou refusez toute rétrogradation.

- `Auto` ne rétrograde pas en cas de réponse HTTP 401 ou 403 ; un frontal d’authentification ne peut donc pas le forcer `-32602` à utiliser l’ancien handshake.
  `-32000`ne rétrograde jamais, mais n’expire pas si le pair reste silencieux.
  `peer_info().protocol_version` Entourez
- `Auto` dans
  Un
- `Discover` client ne peut pas joindre un serveur qui ne prend en charge que 2026-07-28.
  Le client HTTP Rust existant utilise Discover `serve_with_lifecycle` Dans la leçon 06, `tokio::time::timeout`.
- appelle `Initialize` avec

## sur

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
lignes 20–27 `serve_with_lifecycle` . Il affiche la révision
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
sélectionnée depuis `StreamableHttpClientTransport` (lignes 32 et 40). Son appel à
l’outil `peer_info()` (lignes 14–18)n’a pas d’incidence sur la sélection par Discover.
`with_protocol_version(V_2026_07_28)` Comme il n’effectue aucun repli, il échoue avec tous les pairs anciens. Avec (, il se termine en renvoyant) pour une réponse 400 vide,
pour

401 et
`http_peer.py`pour 403. Son test de fumée vérifie que les requêtes `-32600` sont `AuthRequired` , puis
, avec `InsufficientScope` , pour chaque requête,
, et sans `server/discover`, `tools/list`Types de réponse compatibles avec MRTR `tools/call`Serveur
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`renvoie `_meta`, et non
`Mcp-Session-Id`.

## , ligne 639

- **et.** `ServerHandler::call_tool` renvoient `CallToolResponse`et
  `CallToolResult` (`handler/server.rs`lignes 511 et 553). `get_prompt` est
  `read_resource` , ou `GetPromptResponse` , lignes 105–113 `ReadResourceResponse`
  (, et effectue la conversion avec). `CallToolResponse` ligne 115 `Complete`, `InputRequired`. rmcp envoie
  `Task` (`model/mrtr.rs`uniquement aux pairs 2026-07-28), lignes 86–113 `CallToolResult` Client
  `.into()` (répond à)tours `input_required` via votre
  (`handler/server.rs`, jusqu’à).
- **, puis.** `RunningService::call_tool` renvoie une réponse `input_required` finale
  , ligne 2417 ; `ClientHandler`, ligne 53 `DEFAULT_MRTR_MAX_ROUNDS` (10)envoie un seul tour et considère une réponse
  MRTR ou une réponse de tâche comme inattendue `CallToolResult` (`service/client.rs`ligne 1832
  `model/mrtr.rs`. Pour inspecter la réponse brute, utilisez). `Peer::call_tool` ligne 1583
  Le serveur de la leçon 17 renvoie (uniquement des résultats. Il ne met pas à l’épreuve)ni
  `call_tool_once` (Conserver l’état en dehors du gestionnaire par requête).

Les notes de publication de rmcp-v3.0.0 indiquent : « RMCP crée un nouveau gestionnaire pour chaque `Complete` requête ; l’état persistant doit donc se trouver en dehors du gestionnaire. » La
`InputRequired` documentation précise également que les requêtes 2026-07-28 « sont toujours `Task`.

## traitées sans état », quel que soit le paramètre de session hérité

, lignes 227–230
Le serveur de la leçon 17 stocke ses paniers dans un
`StreamableHttpServerConfig` un
et le clone dans chaque gestionnaire de la fabrique de services
(`transport/streamable_http_server/tower.rs`dans).

Chaque handle est associé à l’appelant qui l’a créé ; ainsi, un client qui passe d’une réplique à une autre conserve son panier, et les autres appelants ne peuvent pas l’utiliser. `Store` (Niveaux et extensions
`Arc<Mutex<HashMap>>`) Rust est de niveau 1 dans la
(`replica_app` liste des SDK
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

La
page sur les niveaux des SDK

## indique que les SDK de niveau 1 « implémentent toutes les fonctionnalités non expérimentales » et que les

« extensions de protocole [telles que Tasks et MCP Apps](https://modelcontextprotocol.io/docs/sdk).
ne sont requises pour aucun [niveau ». rmcp 3.12.1 possède des types pour l’](https://modelcontextprotocol.io/community/sdk-tiers)
extension, mais cette leçon ne la teste pas. Ne déduisez pas de cette fiche que Rust prend en charge les extensions.
Exécuter l’exercice avec un ancien pair (L’) exercice Rust avec un ancien pair
exécute les tests de la leçon avec des pairs anciens et modernes parmi les pairs Python figés. Depuis `io.modelcontextprotocol/tasks`
, exécutez
et attendez-vous à 13 tests réussis dans quatre binaires.

## Les tests confirment le tableau de sélection mesuré et ajoutent que :

renvoie l’erreur du pair ancien après n’avoir envoyé que [, sans jamais effectuer de rétrogradation silencieuse.](../solution/rust/README.md) x
x/x
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`x
`cargo test --locked` x

x

- **`Discover`** x
  `server/discover`x
- **`Auto`** envoie `initialize` et sélectionne 2025-11-25 pour `-32601`,
  `-32602`, `-32000`, une réponse HTTP 400 vide et 10 secondes de silence. Il se rabat également
  sur `-32010` issu de la sonde. Face à un pair moderne strict, cela
  se solde par `LegacyFallbackFailed` les deux erreurs.
- Après que `Auto` passe à une solution de repli, `initialize` n'a pas de délai d'attente, donc encapsulez le démarrage dans
  `tokio::time::timeout` dans les deux modes.
- rmcp ne valide pas `structuredContent` par rapport à `outputSchema` côté
  client, mais l'exercice `try_tool` le fait.

## Exécuter le contrôle de parité

Utilisez Rust 1.100.1 et Python 3.13.17 avec `mcp==2.3.0`. À partir de
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Attendez-vous à :

- **Cargo:** `4 passed` (tests unitaires) et `2 passed` (`tests/wire.rs`).
- **Test du protocole:** `Ran 5 tests` et `OK`.
- **Test de la trace:** `Ran 1 test` et `OK`. Le test rejoue les neuf étapes
  de la trace de communication partagée.

Pour reproduire une ligne du tableau de sélection, exécutez l' `lifecycle` exemple avec un
mode (`initialize`, `discover`, `auto`, ou `auto-pinned`) et un pair :

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Attendez-vous à `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Avec
`discover`, attendez-vous à `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` et au code de sortie 1. Les durées varient.

Pour un pair HTTP, démarrez `http_peer.py` dans un terminal. Il affiche
`Serving http://127.0.0.1:<port>/mcp`. Dans un deuxième terminal, fournissez cette URL :

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Pour exécuter le test de vérification rapide du client de la leçon 06, depuis
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Attendez-vous à `1 passed` à partir de `tests/smoke.rs`.

Ces vérifications couvrent la découverte, l'enveloppe par requête et les erreurs de version,
les indications de cache avec un ordre fixe des outils, un handle lié à l'appelant sur deux
réplicas, et la sélection du cycle de vie face à des pairs figés. Elles ne couvrent pas
MRTR `input_required` tours, `subscriptions/listen`, les ressources, ni aucune
extension.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->