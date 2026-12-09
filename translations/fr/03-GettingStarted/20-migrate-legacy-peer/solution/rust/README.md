# Exercice avec un ancien pair en Rust

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ce projet Cargo exécute l'exercice de la leçon avec un ancien pair/et un pair moderne, à l'aide du
SDK Rust officiel, `rmcp` 3.12.1. Les tests démarrent les pairs Python figés dans
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), se connectent avec chaque mode de cycle de vie de rmcp et enregistrent
chaque message JSON-RPC. Ils prouvent quelle révision a été utilisée, échouent en cas de
rétrogradation silencieuse et distinguent une fonctionnalité non prise en charge d'une fonctionnalité en échec.
Lisez d'abord la [leçon](../../README.md) et la
[fiche de migration Rust](../../cards/rust.md) .

## Prérequis

- Rust 1.100.1 (édition 2024, `rust-version = "1.100"`). La crate fixe la version de
  `rmcp = "=3.12.1"`, et `Cargo.lock` est inclus dans le dépôt, donc passez toujours
  `--locked`.
- Python 3.13 accessible sur le `PATH` sous le nom `python`. Les pairs n'utilisent que la bibliothèque standard,
  il n'y a donc rien à installer. Pour utiliser un autre interpréteur, définissez la `PYTHON`
  variable d'environnement avec son chemin.

Les tests HTTP utilisent le transport reqwest de rmcp sans TLS, donc la compilation
ne nécessite pas de compilateur C. Avec la chaîne d'outils Windows GNU, suivez les
[notes sur la chaîne d'outils Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
de la leçon 17.

## Exécuter les tests

Depuis ce dossier :

```powershell
cargo test --locked
```

Vous devriez obtenir quatre lignes de résultats, une par binaire de test :

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` prend environ 13 secondes, car `Auto` attend 10 secondes
qu'un pair silencieux réponde avant de se replier. Chaque démarrage est soumis à un délai limite,
de sorte qu'un pair défaillant fait échouer un test au lieu de le bloquer.

## Contenu du projet

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) contient les fonctions auxiliaires. Elles reproduisent
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` englobe n'importe quel transport client rmcp et écrit chaque message dans un
    `Trace`, au même `{"dir", "message"}` format que les traces Python.
  - `connect` appelle `serve_with_lifecycle` dans `tokio::time::timeout`.
  - `refuse_downgrade` échoue si rmcp n'a pas sélectionné 2026-07-28.
  - `prove_revision` et `require_modern` déterminent à partir de la seule trace quelle
    révision a été utilisée.
  - `try_tool` et `try_resources` renvoient `ok`, `unsupported`, ou `failed`.
  - `check_output` vérifie `structuredContent` par rapport au
    `outputSchema`de l'outil. Cette fonction couvre `type`, `properties`, `required`, et `items`,
    ce qui suffit pour l'outil de cette leçon. Utilisez un validateur JSON Schema complet
    en production.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) montre comment `Discover` et `Auto`
  sélectionnent une révision.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) couvre les réponses Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) couvre les résultats correspondant à des fonctionnalités non prises en charge ou en échec
  ainsi que le schéma de sortie.

Les pairs sont les suivants :

| Pair | Comportement |
| --- | --- |
| `auth_error_peer.py` avec `WEATHER_TOKEN=let-me-in` | Serveur strict 2026-07-28. Il refuse `initialize` avec `-32022`. Sans le jeton, `get_forecast` renvoie `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Serveur figé 2025-11-25 doté uniquement de la `tools` capacité. `<reply>` détermine comment il répond à `server/discover`. |
| `broken_peer.py --mode silent` | Lit les requêtes et ne répond jamais. |
| `http_peer.py --discover-status <status>` | Serveur Streamable HTTP figé 2025-11-25 qui répond à `server/discover` avec `<status>`. |

## Ce que prouve chaque test

| Test | Ce qu'il prouve | Règle de la spécification |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` sélectionne 2026-07-28. Les échanges sur le réseau sont `server/discover`, `tools/list`, `tools/call`, sans `initialize`. `get_forecast` renvoie `structuredContent` qui correspond à son `outputSchema`, et `require_modern` accepte la trace. | Un client compatible avec les deux générations "**DEVRAIT** sonder avec `server/discover` avant d'envoyer toute autre requête" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Face à `-32601`, `-32602`, et `-32000`, `Discover` renvoie l'erreur du pair après avoir envoyé uniquement `server/discover`. `Auto` envoie `initialize` en version 2025-11-25 et sélectionne 2025-11-25, et `refuse_downgrade` le détecte. Un résultat `{}` arrête les deux modes avec `ExpectedInitResult`. Face au pair moderne, `Auto` sélectionne également 2026-07-28. | "Le repli **NE DOIT PAS** dépendre d'un code d'erreur particulier" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Un client exclusivement moderne échoue face à un ancien serveur : "Sur stdio, les clients **DEVRAIENT** envoyer `server/discover` en premier pour échouer de manière déterministe ; le client présente ensuite à l'utilisateur une erreur exploitable" ([gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Sans `legacy_version`, le repli `initialize` demande la version 2026-07-28, la version `ClientConfig` . L'ancien pair répond toutefois 2025-11-25. | Comportement du SDK. Voir [la fiche](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Le contrôle de trace rejette une trace 2025-11-25 même si l'appel à l'outil a réussi. Un échec de `Discover` laisse une trace non probante, que le contrôle rejette également. | Même règle de gestion des versions : présenter une erreur exploitable, ne pas poursuivre silencieusement. |
| `silent_peers_are_bounded` | `Auto` se replie après 10 secondes de silence. `Discover` ne renvoie jamais de lui-même, donc la limite imposée par l'appelant (3 secondes ici) l'arrête. Après que `Auto` s'est replié, il attend sur `initialize` sans limite propre ; un pair inactif n'est donc arrêté que par la limite de l'appelant (13 secondes ici). | Un pair qui "ne répond pas dans un délai raisonnable" est ancien ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Une réponse 401 ou 403 sur `server/discover` arrête les deux modes, avec le challenge `WWW-Authenticate` provenant de `auth_challenge()`. Aucun des deux n'envoie `initialize`. | Les codes 401 et 403 relèvent de [l'autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), pas de la gestion des versions ; ils ne prouvent donc pas la génération (règle de la leçon). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp transforme une réponse 400 vide en `-32600`. `Discover` le renvoie ; `Auto` se replie sur 2025-11-25. | Un client compatible avec les deux générations "**PEUT** détecter la génération implémentée par le serveur en essayant d'abord une requête moderne. Sur `400 Bad Request`, le client **DEVRAIT** examiner le corps de la réponse avant de se replier" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | L'ancien pair n'a ni la capacité `resources` ni l'outil `get_alerts` . Les deux sont `unsupported`, et les échanges ne contiennent aucun `resources/list` et un seul `tools/call`, pour `get_forecast`. | Les deux parties **DOIVENT** "n'utiliser que les capacités qui ont été négociées avec succès" ([cycle de vie 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Sans le jeton, `get_forecast` renvoie `-32010`. Le résultat est `failed`, le client reste sur 2026-07-28 et rien n'envoie `initialize`, dans les deux modes. | Seule la sonde détermine la génération. Un appel en échec est un échec à examiner (règle de la leçon). |
| `a_guarded_discover_fails_both_modes` | Lorsque le pair refuse `server/discover` avec `-32010`, `Discover` renvoie `-32010`. `Auto` le considère comme ancien, envoie `initialize`, et renvoie `LegacyFallbackFailed` avec `-32010` et le `-32022`. | Tout résultat autre qu'une erreur moderne reconnue "identifie un ancien serveur" ([gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). La règle de la leçon exclut le repli sur une erreur d'autorisation ; en Rust, utilisez `Discover` à cette fin. |
| `output_that_breaks_the_schema_is_a_failure` | Avec `--bad-output`, le `call_tool` de rmcp renvoie le `structuredContent` incorrect comme un succès. `try_tool` signale `failed`, dans les deux générations. | "Les serveurs **DOIVENT** fournir des résultats structurés conformes à ce schéma. Les clients **DEVRAIENT** valider les résultats structurés par rapport à ce schéma" ([outils](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Les deux tests unitaires dans `src/lib.rs` vérifient `check_output` et que
`prove_revision` signale une requête dépourvue de la version 2026-07-28 `_meta` .

## Ce que rmcp fait et ne fait pas

Nous avons observé ces comportements dans rmcp 3.12.1. Les lignes du code source figurent dans la
[fiche de migration Rust](../../cards/rust.md).

- `Discover` ne se replie jamais. Il renvoie l'erreur du pair et ne dispose d'aucun
  délai d'expiration propre.
- `Auto` se replie sur toute erreur JSON-RPC en réponse à la sonde, sauf les erreurs modernes
  . `-32022`, `-32021`, et `-32020`. Les tests le montrent pour `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), et `-32010`. Il se replie également après
  10 secondes de silence. Ce délai n'est pas configurable.
- Après que `Auto` s'est replié, la requête `initialize` n'a pas de délai d'expiration. Encadrez le
  démarrage par `tokio::time::timeout` dans les deux modes.
- Un succès qui n'est pas un `DiscoverResult`, tel que `{}`, arrête les deux modes
  avec `ExpectedInitResult`. Le tableau stdio de la leçon classe cette réponse
  comme ancienne, donc `Auto` ne se replie pas là où la leçon indique qu'il le peut.
- Sur HTTP, une réponse 401 ou 403 reste une erreur de transport, donc `Auto` ne rétrograde
  pas. `auth_challenge()` renvoie la valeur `WWW-Authenticate` pour les deux,
  mais `is_authorization_required()` vaut `true` uniquement pour 401.
- rmcp ne vérifie pas `structuredContent` par rapport à `outputSchema` sur le
  client. Validez-le vous-même, comme le fait `try_tool` .

## NON VÉRIFIÉ

- **Autres plateformes.** Nous n'avons exécuté les tests que sur Windows avec la
  `x86_64-pc-windows-gnu` chaîne d'outils. Les compilations Linux, macOS et MSVC n'ont pas
  été exécutées.
- **Formatage et analyse statique.** `rustfmt` et `clippy` n'étaient pas installés dans la
  chaîne d'outils de validation, donc `cargo fmt --check` et `cargo clippy` n'ont pas
  été exécutés.
- **Non couvert.** Les tests ne couvrent pas une nouvelle tentative `-32022` ,
  `-32020` ou `-32021` sur la sonde, des échanges MRTR `input_required` ni l'extension
  Tasks. Aucun pair figé de cette leçon ne produit ces réponses.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->