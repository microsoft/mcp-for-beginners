# Cœur sans état en Rust

> Cette leçon cible [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Découvrez la découverte, les métadonnées par appel, les handles explicites et l’autorisation inter-réplicas
avec le SDK Rust officiel (`rmcp`). Lisez la
[leçon et l’avertissement sur l’identité réservée à l’exécution locale](../../README.md) avant d’exécuter le mode HTTP
. Ce portage comporte les mêmes outils, le même comportement sur le fil et les mêmes tests que les versions Python,
TypeScript et C# solutions.

## Prérequis et configuration

Utilisez Rust 1.100.1 (édition 2024, `rust-version = "1.100"`). La crate verrouille
`rmcp = "=3.12.1"`; `Cargo.lock` est versionné, alors passez toujours `--locked`. Dans
ce répertoire :

```powershell
cargo build --locked
```

Compilez avant d’exécuter le client : celui-ci lance le binaire frère `server` depuis
le même `target` dossier. Python 3.13.17 avec `mcp==2.3.0` est nécessaire uniquement pour
les tests de protocole partagés dans [Vérifier](#verify).

## Exécuter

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
`{"url":"http://127.0.0.1:8017/mcp"}`; passez `--port 0` pour utiliser un port éphémère.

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

Exécutez ces commandes depuis ce dossier après `cargo build --locked`. Sur macOS ou Linux,
utilisez `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Attendez-vous à obtenir `4 passed` (tests unitaires) et `2 passed` (`tests/wire.rs`) de Cargo, cinq
tests de protocole réussis, un test de transcription réussi (neuf étapes sur le fil)et deux
outils listés. Le `tools/call` résultat contient un `basket_id` et
`"replica": "stdio"`.

Pointez les scripts de test Python vers le binaire compilé, et non vers `cargo run`. Chaque script
attend 15 secondes par réponse, et une compilation à froid `cargo run` est comptabilisée dans
ce délai.

## Ce que rmcp fait et ne fait pas ici

rmcp 3.12.1 fournit, sans code supplémentaire dans cet exemple :

- `server/discover` et des vérifications par requête `_meta` . Une version non prise en charge
  renvoie `-32022`; des métadonnées manquantes renvoient `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, les champs d’indication de cache et `Mcp-Method`/`Mcp-Name`
  la validation des en-têtes (`-32020`).
- Le cycle de vie du client, les métadonnées par requête, les tours MRTR dans
  `RunningService::call_tool`et les en-têtes HTTP standard.
- Les vérifications `Host` de bouclage `Origin` et `localhost` sont effectuées ; seules les origines `127.0.0.1` et
  utilisant HTTP sont acceptées.

Cet exemple implémente :

- **Ordre des outils.** `ToolRouter::list_all()` trie les outils par nom
  (`handler/server/router/tool.rs`), donc `list_tools` est écrit manuellement afin de conserver
  `create_basket` avant `add_document`. Il définit `ttlMs: 0` et
  `cacheScope: "private"`.
- **La `1900-01-01` requête de test délibérée.** Sur STDIO, le client remplace
  `_meta` pour une requête par `PeerRequestOptions::with_meta`. Sur HTTP, il
  envoie un POST brut : le transport du SDK ajoute `Mcp-Method` uniquement pour
  2026-07-28 ou ultérieurement (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identité, réplicas et passerelle.** Le middleware axum applique les
  jetons de démonstration et n’accepte que les Origins de bouclage. rmcp copie la requête HTTP
  `Parts` dans le contexte de la requête, ce qui permet au gestionnaire de lire l’appelant.
  Les deux réplicas et la passerelle à tour de rôle sont implémentés avec axum, et non rmcp.
- **Handles.** Le stockage, les handles aléatoires de 24 octets, l’expiration après cinq minutes et la
  limite de 100 paniers sont définis dans `Store`, partagé au moyen d’un `Arc`.

Cet exemple n’expose pas de ressources ; il ne vérifie donc pas que `resources/read`
renvoie `-32602` pour une ressource manquante. Il ne teste pas non plus les résultats MRTR,
`input_required` , ni l’extension Tasks. rmcp `subscriptions/listen`dispose de types pour tout cela, mais cette leçon ne les vérifie pas.
a des types pour tout cela, mais cette leçon ne les vérifie pas.

### Remarques sur la chaîne d’outils GNU de Windows

Nous avons validé avec `x86_64-pc-windows-gnu`, car la chaîne d’outils MSVC nécessite
Visual Studio Build Tools. Avec la chaîne d’outils GNU :

- La `windows-link` dépendance nécessite `dlltool`, qui nécessite un assembleur
  (`as.exe`) que la chaîne d’outils GNU de Rust ne fournit pas. Le
  `dlltool` de la chaîne d’outils s’exécute `as` depuis son propre dossier, et non depuis `PATH`, alors copiez un
  binutils `as.exe` (et les DLL à ses côtés) dans
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Une nouvelle tentative
  qui a placé `as.exe` uniquement sur `PATH` a échoué avec `CreateProcess`.
- MinGW `dlltool` échoue avec les chemins de plus de 260 caractères. Si la compilation
  signale `Can't open def file`, définissez un `CARGO_TARGET_DIR`court, par exemple
  `C:\t`. Les binaires y seront alors placés au lieu de `target\debug`.

Ces étapes s’appliquent uniquement à la chaîne d’outils GNU de Windows. Les compilations Linux, macOS et MSVC
n’ont pas été exécutées pour cet exemple.

## Différences liées à la migration

Voici les changements entre un serveur et un client rmcp 2.x de l’époque du 2025-11-25 et cet exemple
du 2026-07-28. rmcp 3.0.0 est la première version prenant en charge 2026-07-28.

- **Démarrage du client.** Dans rmcp 2.x, `client_config.serve(transport)` s’exécute
  `initialize`, puis `notifications/initialized`. Ce client appelle
  `serve_with_lifecycle` avec
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Il envoie `server/discover` et sélectionne la première version préférée répertoriée par le
  serveur.
- **Négociation.** Une session 2025-11-25 est négociée une seule fois. 2026-07-28 n’a pas de
  négociation. Ce serveur ne répertorie que 2026-07-28, donc rmcp rejette un
  `initialize` héritage avec `-32022`.
- **Métadonnées de requête.** En 2025-11-25, la session transporte la version et les
  capacités. Désormais, chaque requête transporte `_meta` avec la version du protocole,
  les informations du client et les capacités du client. Le serveur rejette une version non prise en charge
  ou des champs manquants (`-32022`) ou des champs manquants (`-32602`).
- **HTTP.** Les serveurs 2025-11-25 utilisent `Mcp-Session-Id`, un flux GET et
  `with_stateful_mode`. Ce serveur n’envoie aucun en-tête de session. Il utilise
  `with_legacy_session_mode(false)` (renommé depuis `with_stateful_mode`) et
  `with_stateless_protocol_metadata_required(true)`.
- **État du serveur.** L’état du gestionnaire durait auparavant le temps d’une session. Sur HTTP, rmcp
  crée maintenant un nouveau gestionnaire pour chaque requête, de sorte que le stockage des paniers se trouve à l’extérieur de
  celui-ci.
- **Résultats des outils.** `call_tool` renvoyait auparavant `CallToolResult`. Il
  renvoie désormais le résultat compatible avec MRTR `CallToolResponse`; `.into()` convertit un
  `CallToolResult`.
- **Politique de version.** La version était auparavant implicite. Désormais,
  `supported_protocol_versions()` et `get_info().with_protocol_version(...)`
  indiquent 2026-07-28. Le client utilise `Discover`, et non `Auto`, donc un pair hérité
  provoque une erreur, et non une rétrogradation silencieuse.

Pour savoir comment `Discover` et `Auto` choisir un protocole, consultez la
[fiche de migration Rust](../../../20-migrate-legacy-peer/cards/rust.md). Pour
comparer vous-même les modes, exécutez l’ `lifecycle` exemple avec un pair :

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Attendez-vous à obtenir `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Les
modes sont `initialize`, `discover`, `auto`, et `auto-pinned`. Pour un pair HTTP,
passez `http <url>` au lieu d’une commande.

Sources :

- [notes de publication de rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  et le [guide de migration RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [publication de rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  et son [journal des modifications](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Le [journal des modifications de la spécification](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [le cycle de vie](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  et le [transport HTTP en continu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->