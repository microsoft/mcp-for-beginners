# Noyau sans état en Rust

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Découvrez la découverte, les métadonnées par appel, les handles explicites et l’autorisation inter-réplicas
avec le SDK Rust officiel (`rmcp`). Lisez la
[leçon et l’avertissement sur les identités réservées à l’environnement local](../../README.md) avant d’exécuter le mode HTTP
. Ce portage dispose des mêmes outils, du même comportement sur le réseau et des mêmes tests que les versions Python,
TypeScript et C# .

## Prérequis et configuration

Utilisez Rust 1.100.1 (édition 2024, `rust-version = "1.100"`). La crate épingle
`rmcp = "=3.12.1"`; `Cargo.lock` est validé dans le dépôt ; transmettez-le donc toujours `--locked`. Dans
ce répertoire :

```powershell
cargo build --locked
```

Compilez avant d’exécuter le client : celui-ci démarre le binaire frère `server` depuis
le même `target` répertoire. Python 3.13.17 avec `mcp==2.3.0` est nécessaire uniquement pour
les tests de protocole partagés dans [Vérifier](#verify).

## Exécutez

```powershell
cargo run --locked --quiet --bin client
```

Sortie attendue :

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Pour HTTP, laissez ce serveur en cours d’exécution. Il affiche
`{"url":"http://127.0.0.1:8017/mcp"}`; transmettez `--port 0` pour utiliser un port éphémère.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Dans un autre terminal :

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Attendez-vous aux mêmes lignes, sauf que `Created on A; continued on B` (l’ordre peut être
inversé). Arrêtez le serveur avec Ctrl+C.

## Vérifier

Exécutez ces commandes depuis ce répertoire après `cargo build --locked`. Sous macOS ou Linux,
utilisez `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Attendez-vous à `4 passed` (tests unitaires) et `2 passed` (`tests/wire.rs`) de Cargo, cinq
tests de protocole réussis, un test de transcription réussi, (neuf étapes réseau)et deux
outils répertoriés. Le `tools/call` résultat contient un `basket_id` et un
`"replica": "stdio"`.

Indiquez aux scripts de test Python le chemin vers le binaire compilé, et non `cargo run`. Chaque script de test
attend 15 secondes par réponse ; une compilation à froid est comptabilisée dans `cargo run` ce délai.
Cette attente.

## Ce que rmcp fait et ne fait pas ici

rmcp 3.12.1 fournit, sans code supplémentaire dans cet exemple :

- `server/discover` et des vérifications par requête `_meta` . Une version non prise en charge
  renvoie `-32022`; des métadonnées manquantes renvoient `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, les champs d’indication de cache et `Mcp-Method`/`Mcp-Name`
  la validation des en-têtes (`-32020`).
- Le cycle de vie du client, les métadonnées par requête, les tours MRTR dans
  `RunningService::call_tool`et les en-têtes HTTP standard.
- Les vérifications de boucle locale `Host` et les vérifications `Origin` ; seuls `localhost` et les origines `127.0.0.1` sont acceptés avec HTTP.
  Ces vérifications.

Cet exemple implémente :

- **Ordre des outils.** `ToolRouter::list_all()` trie les outils par nom
  (`handler/server/router/tool.rs`), donc `list_tools` est écrit à la main afin de conserver
  `create_basket` avant `add_document`. Il définit `ttlMs: 0` et
  `cacheScope: "private"`.
- **La `1900-01-01` sonde intentionnelle.** Avec STDIO, le client remplace
  `_meta` pour une requête par `PeerRequestOptions::with_meta`. Avec HTTP, il
  envoie une requête POST brute : le transport du SDK ajoute `Mcp-Method` uniquement pour
  2026-07-28 ou une version ultérieure (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identité, réplicas et passerelle.** Le middleware axum impose les
  jetons pédagogiques et n’accepte que les origines de boucle locale. rmcp copie la requête HTTP
  `Parts` dans le contexte de la requête, ce qui permet au gestionnaire de lire l’appelant.
  Les deux réplicas et la passerelle à tour de rôle sont implémentés avec axum, et non rmcp.
- **Handles.** Le stockage, les handles aléatoires de 24 octets, l’expiration après cinq minutes et la
  limite de 100 paniers se trouvent dans `Store`, partagé au moyen d’un `Arc`.

Cet exemple n’expose pas de ressources ; il ne vérifie donc pas que `resources/read`
renvoie `-32602` en cas de ressource manquante. Il ne teste pas non plus les résultats MRTR,
`input_required` les `subscriptions/listen`ni l’extension Tasks. rmcp
dispose de types pour tous ces éléments, mais cette leçon ne les vérifie pas.

### Remarques sur la chaîne d’outils Windows GNU

Nous avons validé avec `x86_64-pc-windows-gnu`, car la chaîne d’outils MSVC nécessite
Visual Studio Build Tools. Avec la chaîne d’outils GNU :

- La `windows-link` dépendance nécessite `dlltool`, qui requiert un assembleur
  (`as.exe`) que la chaîne d’outils Rust GNU ne fournit pas. L’outil de la chaîne d’outils
  `dlltool` s’exécute `as` depuis son propre répertoire, et non depuis `PATH`; copiez donc les
  binutils `as.exe` (MinGW-w64 ainsi que les DLL à côté) de celui-ci
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Une nouvelle exécution
  qui plaçait `as.exe` uniquement dans `PATH` a échoué avec `CreateProcess`.
- MinGW `dlltool` échoue lorsque les chemins dépassent 260 caractères. Si la compilation
  signale `Can't open def file`, définissez un chemin `CARGO_TARGET_DIR`court, par exemple
  `C:\t`. Les binaires seront alors générés à cet emplacement plutôt que dans `target\debug`.

Ces étapes ne s’appliquent qu’à la chaîne d’outils Windows GNU. Les compilations Linux, macOS et MSVC
n’ont pas été exécutées pour cet exemple.

## Différences liées à la migration

Voici les modifications apportées entre un serveur et un client rmcp 2.x de l’époque de 2025-11-25 et cet exemple
de 2026-07-28. rmcp 3.0.0 est la première version à prendre en charge 2026-07-28.

- **Démarrage du client.** Dans rmcp 2.x, `client_config.serve(transport)` s’exécute
  `initialize`, puis `notifications/initialized`. Ce client appelle
  `serve_with_lifecycle` avec
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Il envoie `server/discover` et sélectionne la première version préférée répertoriée par le
  serveur.
- **Négociation.** Une session 2025-11-25 est négociée une seule fois. 2026-07-28 ne comporte pas de
  négociation. Ce serveur ne répertorie que 2026-07-28 ; rmcp rejette donc une version héritée
  `initialize` avec `-32022`.
- **Métadonnées de requête.** Dans 2025-11-25, la session transporte la version et les
  capacités. Désormais, chaque requête transporte `_meta` avec la version du protocole,
  les informations sur le client et les capacités du client. Le serveur rejette une version non prise en charge
  ou (`-32022`) des champs manquants (`-32602`).
- **HTTP.** Les serveurs 2025-11-25 utilisent `Mcp-Session-Id`, un flux GET et
  `with_stateful_mode`. Ce serveur n’envoie aucun en-tête de session. Il utilise
  `with_legacy_session_mode(false)` (renommé depuis `with_stateful_mode`) et
  `with_stateless_protocol_metadata_required(true)`.
- **État du serveur.** L’état du gestionnaire persistait auparavant pendant une session. Avec HTTP, rmcp
  crée désormais un nouveau gestionnaire pour chaque requête ; le stockage des paniers se trouve donc en dehors
  de celui-ci.
- **Résultats des outils.** `call_tool` renvoyait auparavant `CallToolResult`. Il
  renvoie désormais le résultat tenant compte de MRTR `CallToolResponse`; `.into()` convertit un
  `CallToolResult`.
- **Politique de version.** La version était auparavant implicite. Désormais,
  `supported_protocol_versions()` et `get_info().with_protocol_version(...)`
  indiquent 2026-07-28. Le client utilise `Discover`, et non `Auto`, une version héritée
  constitue donc une erreur, et non une rétrogradation silencieuse.

Pour savoir comment `Discover` et `Auto` choisir un protocole, consultez la
[fiche de migration Rust](../../../20-migrate-legacy-peer/cards/rust.md). Pour
comparer vous-même les modes, exécutez l’ `lifecycle` exemple avec un pair :

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Attendez-vous à `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Les
modes sont `initialize`, `discover`, `auto`et `auto-pinned`. Pour un pair HTTP,
transmettez `http <url>` au lieu d’une commande.

Sources :

- [notes de version de rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  et le [guide de migration RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [version rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  et son [journal des modifications](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- journal des modifications de la spécification [journal des modifications](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [cycle de vie](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  et le [transport HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->