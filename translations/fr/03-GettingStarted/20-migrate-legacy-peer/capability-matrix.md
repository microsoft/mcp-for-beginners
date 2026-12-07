# Matrice des capacités : ce que chaque langage prouve

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cette page présente les comportements `2026-07-28` de MCP que ce cours prouve dans chaque
langage, et comment. Chaque cellule correspond à l’un des éléments suivants :

- **Testé** : un test de l’intégration continue des exemples exerce le comportement et échoue pour la
  bonne raison. La cellule nomme le test.
- **Non pris en charge attendu** : le SDK épinglé ne propose pas la fonctionnalité. Il s’agit d’une
  limite connue, et non d’un échec.
- **Non implémenté** : le cours ne propose aucun exemple pour cette paire. La cellule en donne la
  raison.
- **NON VÉRIFIÉ** : il existe un exemple ou un extrait, mais aucun test de ce dépôt
  n’exécute le comportement. La cellule en donne la raison.

Go est uniquement une colonne de référence. Le cours ne comporte pas de parcours Go, donc aucune cellule Go n’est
évaluée. Voir les [notes de référence Go et Ruby](cards/reference-go-ruby.md).

Dernière vérification le 2026-12-05 par rapport aux versions épinglées dans [AGENTS.md](../../AGENTS.md) :
Python `mcp` 2.3.0, TypeScript 2.4.0 avec l’adaptateur Node 2.1.2, C# 2.4.1, Java
2.2.0 et Rust `rmcp` 3.12.1. Toutes les cellules « Testé » ont réussi lors d’une exécution locale de l’intégration continue des exemples
le 2026-12-04 et le 2026-12-05.

> [!IMPORTANT]
> Cette matrice ne garantit pas que chaque cellule soit couverte. L’API moderne de Java 2.2.0 ne prend pas en charge les Tasks,
> deux points de terminaison Foundry hébergés n’attestent pas d’une révision du protocole, et le
> cours ne comporte pas de module Go. Ne réétablissez la base de référence de cette page qu’à partir d’une révision MCP stable balisée
> .

## Protocole de base

| Comportement | Python | TypeScript | C# | Java | Rust | Go (référence) |
| --- | --- | --- | --- | --- | --- | --- |
| Transcript partagé en neuf étapes sur le protocole : découverte, `_meta`, `-32022`, `tools/list` comme première requête moderne, identité facultative | Testé : [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) avec `solution/python` | Testé : `npm test` exécute `test_transcript.py` avec `solution/typescript` | Testé : `test_transcript.py` avec `solution/dotnet` | Testé : `test_transcript.py` avec `solution/java` | Testé : `test_transcript.py` avec `solution/rust` | Référence uniquement |
| Handles sans état liés à l’appelant entre les réplicas (M1) | Testé : [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testé : même script via `npm test` | Testé : même script avec `solution/dotnet` | Testé : `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testé : `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Référence uniquement |
| Vérification de version à chaque requête sur stdio (M2) | Testé : `17 test_protocol.py` | Testé, avec une solution de contournement signalée : le SDK 2.4.0 `serveStdio` ne vérifie que la première requête. Voir la [fiche TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testé : `17 test_protocol.py` | Testé : `17 test_protocol.py` | Testé : `17 test_protocol.py` | Référence uniquement |
| Le client SDK épingle la révision (`ProtocolVersion`, sortie structurée nullable, contenu annoté) | Testé : [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testé : [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testé : [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NON VÉRIFIÉ : la fiche Java présente le client moderne, mais seuls le serveur et le client URL ont des tests | Testé : `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Référence uniquement |
| Repli en cas de pair ancien, protection contre la rétrogradation silencieuse, différence entre non pris en charge et échec (leçon 3.20) | Testé : [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 tests, dont des vérifications de preuves distantes datées | Testé : [`solution/typescript`](solution/typescript/README.md), 30 cas `node --test`, dont une erreur d’autorisation qui ne déclenche jamais de rétrogradation et un `structuredContent` incorrect | Testé : [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 vérifications ; le SDK effectue un repli après une erreur de sonde stdio `-32010`, le wrapper du labo le refuse donc | Testé : [`solution/java`](solution/java/README.md), 19 tests JUnit sur l’API moderne du SDK 2.2.0 ; aucun repli automatique, la rétrogradation doit donc être explicitement activée et un client strict échoue clairement | Testé : [`solution/rust`](solution/rust/README.md), 13 cas `cargo test` ; `Discover` refuse `-32010`, `Auto` effectue un repli | Référence uniquement |
| Conformité en amont, `0.2.0-alpha.12` à `c37eec8` | Testé : 32 scénarios obligatoires du client SDK et contrôles négatifs pour les deux rôles dans [`conformance.yml`](../../../../.github/workflows/conformance.yml). Le dispositif de test de référence réussit les 37/37 scénarios obligatoires du serveur sans base de référence ; cela ne certifie pas le serveur de panier canonique, qui conserve 29 vérifications étiquetées `not implemented in lesson scope`. [Un mock du banc de test client est explicitement ancien](../../.github/conformance/README.md#sdk-client-and-negative-client) | Non implémenté : un seul langage canonique par conception | Non implémenté : un seul langage canonique par conception | Non implémenté : un seul langage canonique par conception | Non implémenté : un seul langage canonique par conception | Référence uniquement |

## Modèles d’interaction

| Comportement | Python | TypeScript | C# | Java | Rust | Go (référence) |
| --- | --- | --- | --- | --- | --- | --- |
| `input_required` MRTR, nouvel ID de requête, état opaque lié (M7) | Testé : [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testé : `npm test` exécute `18 test_protocol.py` | Testé : `18 test_protocol.py` avec `solution/dotnet` | Non implémenté : l’exemple Java 3.18 est un client en mode URL uniquement | Non implémenté : aucun exemple Rust 3.18 ; la [fiche Rust](cards/rust.md) nomme les types de réponse compatibles MRTR | Référence uniquement |
| `resultType` inconnu rejeté ; l’absence signifie que le traitement est complet uniquement pour les pairs plus anciens (M8) | Testé : [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Non implémenté | Non implémenté | Testé : [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) réécrit un `resultType` | Non implémenté | Référence uniquement |
| Élicitation en mode URL : destination exacte, consentement, aucune prélecture, nouvelle tentative pour obtenir le résultat (m11) | Testé : [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Non implémenté | Non implémenté | Testé (parité client) : `UrlClientTest` et `parity_check.py` | Non implémenté | Référence uniquement |
| `subscriptions/listen` : acquittement, filtre, réabonnement, aucune relecture ; progression sur le flux de l’appel (M4, M9) | Testé : [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Non implémenté : le descriptif demande TS ou Python | Non implémenté | Non implémenté | Non implémenté | Référence uniquement |
| Cache privé entre les contextes d’autorisation ; `listChanged` invalide une seule fois (m5) | Testé : [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testé : [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Non implémenté | Non implémenté | Non implémenté | Référence uniquement |

## Extensions

| Comportement | Python | TypeScript | C# | Java | Rust | Go (référence) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (stable) avec solution de repli textuelle | Non implémenté | Testé : [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Non implémenté | Non implémenté | Non implémenté | Référence uniquement |
| Tasks (bêta) : activation facultative, interrogation, `tasks/update`, annulation, liaison à l’appelant, redémarrage (M6) | Testé : [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Non implémenté | Testé : [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) avec `ModelContextProtocol.Extensions.Tasks` | Non pris en charge attendu : l’API moderne du SDK Java 2.2.0 ne prend pas en charge les Tasks | Non implémenté | Référence uniquement |
| Négociation de l’extension avec et sans l’extension (m1) | Testé : `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` ; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Non implémenté | Testé : `SelfTest.cs` | Non pris en charge attendu : aucun exercice d’extension Java | Non implémenté | Référence uniquement |
| Événements (bêta), option au choix | Testé : `test_events.py` | Non implémenté | Non implémenté | Non implémenté | Non implémenté | Référence uniquement |
| Autorisation gérée par l’entreprise et justificatifs du client (stable) | Testé : [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testé : [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), contrat de base uniquement | Non implémenté | Non implémenté | Non implémenté | Référence uniquement |

## Transport, passerelle et autorisation

| Comportement | Python | TypeScript | C# | Java | Rust | Go (référence) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` correspondent au corps ; `400` avec `-32020` (m4) | Testé : [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testé : [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Non implémenté | Non implémenté | Non implémenté | Référence uniquement |
| Les en-têtes projetés n’autorisent jamais ; refus de portée et authentification renforcée | Testé : `test_gateway.py` | Testé : `gateway.test.ts` | Non implémenté | Non implémenté | Non implémenté | Référence uniquement |
| Contexte de trace W3C pendant le relais (m2) | Testé : `test_gateway.py` ; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testé : `gateway.test.ts` | Non implémenté | Non implémenté | Non implémenté | Référence uniquement |
| Vérification de `iss` RFC 9207 avant la requête de jeton (m7) | Testé : `test_gateway.py` tests d’authentification renforcée ; `test_enterprise_auth.py` | Testé : [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts) ; `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Non implémenté | Non implémenté | Non implémenté | Référence uniquement |
| CIMD d’abord, DCR comme solution de repli pour compatibilité (D4, m8) | Testé : `test_enterprise_auth.py` tests d’enregistrement | Testé : [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Non implémenté | Non implémenté | Non implémenté | Référence uniquement |

## Observations à distance

Le **2026-12-05 à 01:47 UTC**, Python `mcp==2.3.0` a observé le point de terminaison public de Microsoft
Learn. Les [captures datées et la reproduction](remote-observations/README.md)
distinguent l’échec d’une sonde moderne d’une connexion ancienne sélectionnée explicitement.

| Comportement distant | Preuves et état |
| --- | --- |
| Juillet `server/discover` | Non pris en charge observé : HTTP 200 contenait `-32601`. Le client strict a refusé une rétrogradation ; la prise en charge de juillet n’a pas été établie. |
| Initialisation ancienne et énumération du catalogue | Observé : une connexion distincte a négocié **2025-06-18** et répertorié trois outils publics. Aucun outil n’a été appelé. |
| Autorisation, abonnements, extensions et exécution d’outils | NON VÉRIFIÉ : métadonnées uniquement ; les capacités annoncées n’ont pas été exercées. |
| Points de terminaison hébergés de Foundry Toolbox | NON VÉRIFIÉ : aucun point de terminaison de projet ni identifiant d’accès n’a été utilisé. [3.16](../16-foundry-toolbox/README.md) et [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) conservent leurs réserves ; leurs clients utilisent des dispositifs de test locaux en intégration continue. |
| Inspector, VS Code et autres hôtes interactifs | NON VÉRIFIÉ par cette observation : elle utilise le client du SDK Python, et non ces hôtes. |

Le `RemoteObservationTests` local vérifie ces captures sans contacter
Microsoft Learn, y compris une affirmation négative qui ne prouve pas non plus la prise en charge de juillet
. Un point de terminaison hébergé peut changer indépendamment de son SDK ou de ces
instantanés ; ne transformez pas une observation en garantie de protocole.

## Comment mettre à jour cette page

1. Ajoutez ou modifiez une cellule uniquement si un test est exécuté par la CI de l’exemple, ou avec une raison
   indiquée comme NON VÉRIFIÉE.
2. Consignez la date et les versions de SDK verrouillées que vous avez vérifiées.
3. Si un SDK ajoute une fonctionnalité indiquée comme **Non prise en charge attendue**, ne modifiez la cellule
   qu’après la réussite d’un test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->