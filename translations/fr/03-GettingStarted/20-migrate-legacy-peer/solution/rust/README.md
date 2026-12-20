# Exercice old-peer en Rust

> Cette leçon vise [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ce projet Cargo exécute l'exercice old-peer/modern-peer avec le
SDK officiel Rust, `rmcp` 3.12.1. Les tests démarrent les pairs Python figés dans
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), se connectent à chaque mode de cycle de vie rmcp et enregistrent
chaque message JSON-RPC. Ils prouvent quelle révision a été exécutée, échouent en cas de rétrogradation silencieuse
et signalent différemment une fonctionnalité non prise en charge et un échec.
Consultez la [leçon](../../README.md) et la
[fiche de migration Rust](../../cards/rust.md) d'abord.

## Prérequis

- Rust 1.100.1 (édition 2024, `rust-version = "1.100"`). Le crate épingle
  `rmcp = "=3.12.1"`, et `Cargo.lock` est validé dans le dépôt ; passez donc toujours
  `--locked`.
- Python 3.13 sur `PATH` comme `python`. Les pairs n'utilisent que la bibliothèque standard,
  il n'y a donc rien à installer. Pour utiliser un autre interpréteur, définissez la variable d'environnement `PYTHON`
  sur son chemin.

Les tests HTTP utilisent le transport reqwest de rmcp sans TLS ; la compilation n'a donc
pas besoin de compilateur C. Avec la chaîne d'outils Windows GNU, suivez les
[notes sur la chaîne d'outils Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
de la leçon 17.

## Exécuter les tests

Depuis ce dossier :

```powershell
cargo test --locked
```

Attendez-vous à quatre lignes de résultat, une par binaire de test :

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` prend environ 13 secondes, car `Auto` attend 10 secondes
une réponse d'un pair silencieux avant de se rabattre. Chaque démarrage s'exécute dans
une limite de temps, de sorte qu'un pair défectueux fait échouer un test au lieu de le bloquer.

## Contenu du projet

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) contient les helpers. Ils reproduisent
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` enveloppe tout transport client rmcp et écrit chaque message dans un
    `Trace`, selon le même `{"dir", "message"}` format que les traces Python.
  - `connect` appelle `serve_with_lifecycle` dans `tokio::time::timeout`.
  - `refuse_downgrade` échoue à moins que rmcp ait sélectionné 2026-07-28.
  - `prove_revision` et `require_modern` déterminent à partir de la seule trace quelle
    révision a été exécutée.
  - `try_tool` et `try_resources` renvoient `ok`, `unsupported`, ou `failed`.
  - `check_output` vérifie `structuredContent` par rapport à celui de l'outil
    `outputSchema`. Il couvre `type`, `properties`, `required`, et `items`,
    ce qui suffit pour l'outil de cette leçon. En production, utilisez un validateur complet de schéma JSON
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) explique comment `Discover` et `Auto`
  sélectionnent une révision.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) explique les réponses HTTP Streamable.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) explique les résultats non pris en charge et les échecs
  ainsi que le schéma de sortie.

Les pairs sont :

| Pair | Comportement |
| --- | --- |
| `auth_error_peer.py` avec `WEATHER_TOKEN=let-me-in` | Serveur strict 2026-07-28. Il refuse `initialize` avec `-32022`. Sans le jeton, `get_forecast` renvoie `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Serveur figé 2025-11-25, qui ne possède que la `tools` capacité. `<reply>` détermine ses réponses `server/discover`. |
| `broken_peer.py --mode silent` | Lit les requêtes et ne répond jamais. |
| `http_peer.py --discover-status <status>` | Serveur HTTP Streamable figé 2025-11-25 qui répond `server/discover` avec `<status>`. |

## Ce que prouve chaque test

| Test | Ce qu'il prouve | Règle de spécification |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` sélectionne 2026-07-28. Sur le fil, on trouve `server/discover`, `tools/list`, `tools/call`, sans `initialize`. `get_forecast` renvoie `structuredContent` qui correspond à sa `outputSchema`, et `require_modern` accepte la trace. | Un client compatible avec les deux époques "**SHOULD** sonder avec `server/discover` avant d'envoyer toute autre requête" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Face à `-32601`, `-32602`, et `-32000`, `Discover` renvoie l'erreur du pair après avoir envoyé uniquement `server/discover`. `Auto` envoie `initialize` à 2025-11-25 et sélectionne 2025-11-25, et `refuse_downgrade` la détecte. Un `{}` résultat arrête les deux modes avec `ExpectedInitResult`. Face au pair moderne, `Auto` sélectionne aussi 2026-07-28. | « Le repli **MUST NOT** être lié à un code d'erreur spécifique » ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Un client moderne uniquement face à un serveur hérité échoue : « Sur stdio, les clients **SHOULD** envoyer `server/discover` d'abord afin d'échouer de manière déterministe ; le client présente alors à l'utilisateur une erreur exploitable » ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Sans `legacy_version`, le repli `initialize` demande 2026-07-28, la `ClientConfig` version. Le pair hérité répond toujours en 2025-11-25. | Comportement du SDK. Voir [la fiche](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Le garde-fou de trace rejette une trace 2025-11-25 même si l'appel d'outil a réussi. Un échec `Discover` laisse une trace non prouvée, que le garde-fou rejette également. | Même règle de versionnage : présenter une erreur exploitable, ne pas continuer silencieusement. |
| `silent_peers_are_bounded` | `Auto` se rabat après 10 secondes de silence. `Discover` ne renvoie jamais de réponse de lui-même ; la limite de l'appelant (3 secondes ici) l'arrête. Après le repli, `Auto` attend sur `initialize` sans limite propre ; un pair bloqué n'est donc arrêté que par la limite de l'appelant (13 secondes ici). | Un pair qui « ne répond pas dans un délai raisonnable » est hérité ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Un 401 ou 403 sur `server/discover` arrête les deux modes, avec le `WWW-Authenticate` défi provenant de `auth_challenge()`. Aucun des deux n'envoie `initialize`. | Les 401 et 403 proviennent de l' [autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), pas du versionnage ; ils ne prouvent donc pas l'époque (politique de la leçon). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp transforme un 400 vide en `-32600`. `Discover` le renvoie ; `Auto` se rabat sur 2025-11-25. | Un client compatible avec les deux époques "**MAY** détecter l'époque prise en charge par le serveur en tentant d'abord une requête moderne. Avec `400 Bad Request`, le client **SHOULD** examiner le corps de la réponse avant le repli » ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Le pair hérité ne possède pas la `resources` capacité et aucun `get_alerts` outil. Les deux sont `unsupported`, et le fil ne contient aucun `resources/list` et seulement un `tools/call`, pour `get_forecast`. | Les deux parties **MUST** « N'utiliser que les capacités ayant fait l'objet d'une négociation réussie » ([cycle de vie 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Sans le jeton, `get_forecast` renvoie `-32010`. Le résultat est `failed`, le client reste sur 2026-07-28 et aucun envoi de `initialize`, dans les deux modes. | Seule la sonde détermine l'époque. Un appel échoué ne permet pas de tirer de conclusion (politique de la leçon). |
| `a_guarded_discover_fails_both_modes` | Lorsque le pair refuse `server/discover` avec `-32010`, `Discover` renvoie `-32010`. `Auto` le considère comme hérité, envoie `initialize`et renvoie `LegacyFallbackFailed` avec `-32010` et le pair strict `-32022`. | Tout résultat autre qu'une erreur moderne reconnue « identifie un serveur hérité » ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). La politique de la leçon ne prévoit pas de repli en cas d'erreur d'autorisation ; en Rust, utilisez `Discover` dans ce cas. |
| `output_that_breaks_the_schema_is_a_failure` | Avec `--bad-output`, le `call_tool` renvoie le mauvais `structuredContent` comme un succès. `try_tool` signale `failed`, dans les deux époques. | « Les serveurs **MUST** fournir des résultats structurés conformes à ce schéma. Les clients **SHOULD** valider les résultats structurés par rapport à ce schéma » ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Les deux tests unitaires dans `src/lib.rs` vérifient `check_output` et que
`prove_revision` signale une requête sans la version 2026-07-28 `_meta` .

## Ce que rmcp fait et ne fait pas

Nous avons observé ces comportements avec rmcp 3.12.1. Les lignes sources figurent dans la
[fiche de migration Rust](../../cards/rust.md).

- `Discover` ne se rabat jamais. Il renvoie l'erreur du pair et n'a pas de
  limite de temps qui lui soit propre.
- `Auto` se rabat sur toute erreur JSON-RPC de la sonde, à l'exception des erreurs modernes
  , `-32022`, `-32021`et `-32020`. Les tests le démontrent pour `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), et `-32010`. Il se rabat aussi après
  10 secondes de silence. Ce délai n'est pas configurable.
- Après le repli, `Auto` la `initialize` requête n'a aucune limite de temps. Encadrez
  le démarrage avec `tokio::time::timeout` dans les deux modes.
- Un succès qui n'est pas un `DiscoverResult`, comme `{}`, arrête les deux modes
  avec `ExpectedInitResult`. Le tableau stdio de la leçon considère cette réponse comme
  héritée ; `Auto` ne se rabat pas dans un cas où la leçon l'autorise.
- En HTTP, un 401 ou 403 reste une erreur de transport ; `Auto` ne
  rétrograde donc pas la version. `auth_challenge()` renvoie la valeur `WWW-Authenticate` dans les deux cas,
  mais `is_authorization_required()` n'est `true` que pour 401.
- rmcp ne valide pas `structuredContent` par rapport à `outputSchema` sur le
  client. Validez-le vous-même, comme le fait `try_tool` .

## NON VÉRIFIÉ

- **Autres plateformes.** Nous avons exécuté les tests uniquement sous Windows avec la chaîne d'outils
  `x86_64-pc-windows-gnu` . Les compilations Linux, macOS et MSVC n'ont pas été
  exécutées.
- **Formatage et linters.** `rustfmt` et `clippy` n'étaient pas installés dans la chaîne d'outils de
  validation ; `cargo fmt --check` et `cargo clippy` n'ont pas été
  exécutés.
- **Non couvert.** Les tests n'exercent pas de `-32022` nouvelle tentative,
  `-32020` ni de `-32021` rounds MRTR sur la sonde `input_required` , ni l'extension
  Tasks. Aucun pair figé de cette leçon ne produit ces réponses.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->