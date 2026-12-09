# Migrer un pair de novembre en Python

> Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sondez des pairs MCP anciens et nouveaux figés, ne revenez à 2025-11-25 que si vous l’autorisez
et prouvez à partir du fil quelle révision a été utilisée. Lisez d’abord la
[présentation de la leçon](../../README.md).

## Prérequis et configuration

Utilisez Python 3.13.17. Dans ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sur macOS/Linux, activez plutôt avec `source .venv/bin/activate`. La seule
version épinglée est MCP SDK 2.3.0. Les tests utilisent également `jsonschema`, dont le SDK dépend déjà.
Pour les exécuter avec pytest, installez aussi `"pytest>=9.2.0,<10"`.

## Contenu de ce dossier

| Fichier | Rôle |
| --- | --- |
| `modern_peer.py` | Le serveur migré. `MCPServer` de SDK 2.3.0 sert 2026-07-28 et accepte toujours une négociation `initialize`. |
| `legacy_peer.py` | Un serveur 2025-11-25 figé. `--discover-error` choisit sa réponse à `server/discover` : `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result` ou `silent`. |
| `broken_peer.py` | Un pair qui ne répond jamais (`--mode silent`) ou qui écrit du contenu non JSON (`--mode garbage`). |
| `auth_error_peer.py` | Un pair strict 2026-07-28 qui refuse les appels avec -32010 sauf si `WEATHER_TOKEN=let-me-in` est défini. `--guard-discover` refuse également la sonde. |
| `http_peer.py` | Un pair Streamable HTTP local qui répond à la sonde avec 401, 403 ou un 400 vide. Tests uniquement. |
| `frozen_wire.py` | Fonctions d’aide JSON-RPC de la bibliothèque standard pour les pairs figés. Elles n’importent pas le SDK, de sorte qu’une mise à niveau ne peut pas modifier leurs octets. |
| `probe_client.py` | Le client : un transport avec enregistrement, la politique de repli et `prove_revision`. |
| `observe_learn.py` | Observation `--live` facultative et explicite du point de terminaison public Learn : découverte ou liste d’un catalogue hérité sélectionné indépendamment, jamais un appel d’outil. |
| `traces/*.jsonl` | Traces avant, après et de repli validées. |
| `test_migration.py` | 25 tests hors ligne, y compris l’interprétation des preuves distantes datées. |

## Exécution

Essayez chaque pair. Le délai d’expiration par défaut de la sonde est de 10 secondes, car un
`MCPServer` froid peut prendre quelques secondes à démarrer.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Sortie attendue, dans l’ordre :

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

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Les deuxième et quatrième commandes se terminent avec le code 1. Ajoutez `--trace my-run.jsonl` à
n’importe quelle commande pour conserver sa trace JSON Lines.

Pour réécrire les traces validées, exécutez `python -W error probe_client.py --record-traces`.
La sortie est stable octet par octet, donc `git diff traces` reste vide sauf si le SDK ou un
pair modifie les données transmises sur le fil.

L’[observation distante](../../remote-observations/README.md) facultative compare
les pairs figés à un point de terminaison public daté. Ses commandes réseau nécessitent
`--live` ; aucun des tests ci-dessous ne contacte ce service.

## Vérification

```powershell
python -W error -m unittest -v test_migration
```

Ou, si pytest est installé, `python -m pytest -q`. Attendez-vous à
`Ran 25 tests` et `OK`. La
suite prend environ 20–60 secondes, principalement à cause du démarrage des processus pairs. Chaque pair
s’exécute localement, donc aucun réseau n’est nécessaire. Les tests qui attendent un pair silencieux utilisent un
délai d’expiration de 0,5 seconde transmis au test, et aucune attente artificielle.

| Test | Ce qu’il prouve |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Un `DiscoverResult` sélectionne 2026-07-28, et la seule requête avant l’utilisation d’un outil est `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Un `-32022` reconnu avec `data.supported` réessaie une fois avec une version mutuelle et n’envoie jamais `initialize`. Il s’exécute contre le pair SDK et le pair strict. |
| `test_no_mutual_version_never_falls_back` | (b) Un `-32022` sans version mutuelle lève `NoMutualVersionError`, et non un repli. |
| `test_other_modern_errors_never_fall_back` | `-32020` et `-32021` prouvent que le pair est moderne ; ils ne déclenchent donc jamais de repli. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 et un résultat non-discover déclenchent tous un repli, qui ne dépend donc pas d’un seul code d’erreur. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) L’absence de réponse dans le délai d’expiration injecté déclenche un repli si celui-ci est autorisé, et est refusée dans le cas contraire. |
| `test_dead_peer_fails_within_the_bound` | Un pair qui ne répond ni à la sonde ni à `initialize` échoue dans le délai imparti, et la trace reste non prouvée. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Un déclassement silencieux échoue : un client qui exige 2026-07-28 lève `DowngradeRefusedError`, et `require_modern` lève `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` n’envoie aucune sonde. L’ancien pair exécute `tools/call`, le SDK rejette ensuite la réponse et la vérification de trace le signale. |
| `test_permission_error_on_the_probe_never_falls_back` | Une erreur d’autorisation -32010 sur la sonde ne déclenche jamais `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Un appel refusé est un échec dans l’ère moderne, pas une raison de rétrograder. Avec le jeton, le même appel réussit. |
| `test_http_401_and_403_never_trigger_downgrade` | Les réponses HTTP 401 et 403 à la sonde lèvent `PermissionDeniedError` même lorsque l’utilisation de l’ancienne version est autorisée. |
| `test_http_empty_400_falls_back_only_when_allowed` | Un 400 HTTP vide constitue une preuve d’ancienne version ; le repli n’a donc lieu que s’il est autorisé. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Explique pourquoi la politique du laboratoire est plus stricte : SDK 2.3.0 `mode="auto"` rétrograde après un 401 sans autre indication. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` valide par rapport à `outputSchema` annoncé. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Cas négatif. Le contenu qui enfreint le schéma est rejeté dans les deux ères. |
| `test_unsupported_feature_is_reported_not_failed` | Une capacité ou un outil manquant est signalé comme `unsupported` et n’envoie rien. |
| `test_committed_traces_prove_old_and_new` | Les traces validées prouvent 2025-11-25 (avant), 2026-07-28 (après) et un repli intentionnel. |
| `test_fresh_captures_match_the_committed_traces` | Une nouvelle capture correspond à la trace validée ; ainsi, toute modification silencieuse du fil fait échouer CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` sur un paramètre `float` lève `InvalidSignature` lors de l’enregistrement de l’outil. |
| `test_observer_refuses_legacy_without_sending_initialize` | Une observation moderne échouée ne démarre jamais silencieusement une négociation héritée. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Une activation distincte de l’ancienne version consigne la révision négociée et répertorie une page du catalogue sans exécuter d’outil. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Les réponses HTTP 401 et 403 restent des erreurs, et non des observations de compatibilité réussies. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Omettre `--live` provoque un échec avant toute connexion réseau ou création de fichier de sortie. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Les captures Learn datées ne peuvent pas satisfaire au contrôle des preuves du fil de juillet. |

Pour vérifier la compilation du dossier, exécutez `python -m compileall -q .`.

Retournez à la [présentation de la leçon](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->