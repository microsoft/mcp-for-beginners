# Exercice avec un pair ancien en Java

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voici la version Java de l'exercice de la leçon avec un pair ancien et un pair moderne. Vous
connectez le
[SDK Java MCP officiel 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
aux mêmes pairs figés que ceux utilisés par la [solution Python](../python/README.md),
puis prouvez à partir des échanges sur le réseau quelle révision du protocole a été exécutée. Elle couvre uniquement les fonctionnalités
de base. Il n'y a pas d'exercices d'extension pour Java.

Le SDK Java 2.2.0 ne dispose pas de repli automatique. Son client moderne
(`io.modelcontextprotocol.modern.client`) ne parle que 2026-07-28 et n'envoie jamais
`initialize`. Son client ancien (`io.modelcontextprotocol.client`)
parle les révisions 2025 et commence toujours par `initialize`. Aucun des deux
ne bascule sur l'autre. Cette solution rend donc la rétrogradation explicite,
et exige que l'utilisateur l'active ; les tests montrent qu'un client qui exige 2026-07-28
échoue clairement face à un ancien pair au lieu d'exécuter discrètement 2025-11-25.

Lisez d'abord la [leçon](../../README.md) et la
[fiche de migration Java](../../cards/java.md). Elles expliquent les règles vérifiées par cette
suite.

## Prérequis

- Temurin JDK 25 (vérifié avec 25.0.5.1+2) et Maven 3.9.x (vérifié avec
  3.9.11).
- Python 3.10 ou une version ultérieure sur votre `PATH` sous le nom `python`. Les pairs utilisent uniquement la
  bibliothèque standard Python ; vous n'avez donc rien à installer pour eux. Si votre
  interpréteur porte un autre nom, définissez la variable d'environnement `PYTHON`, par
  exemple `$env:PYTHON = "python3"`.

Le projet fixe les versions de `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 pour les journaux et JUnit 6.1.3.

## Exécuter les tests

Depuis ce dossier :

```powershell
mvn -B -ntp verify
```

Attendez-vous à voir `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` et
`BUILD SUCCESS` en une vingtaine de secondes. Chaque test démarre son propre processus pair
et l'arrête à la fin du test. Pour exécuter une seule classe, ajoutez
`-Dtest=SilentDowngradeTest`.

L'exécution affiche aussi volontairement quelques lignes de journal du SDK. Elles sont attendues :

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults` : un pair ancien a répondu à la sonde avec `{}`.
- `Ignoring a malformed message from the server` et
  `Error processing inbound message for line: <html>502 Bad Gateway</html>` :
  le pair défectueux, tel qu'il est vu par les transports moderne puis ancien.
- `Tool call result validation failed` : le client ancien rejette
  `--bad-output`.
- `MCP server process failed with code 1` : Windows renvoie ce code de sortie
  lorsque le client ancien arrête un pair.

## Fonctionnement de la suite

La suite ne comprend pas de serveur MCP. Les tests démarrent les pairs Python
depuis `../python` avec `python -u <peer>.py` :

<!-- markdownlint-disable MD013 -->
| Pair | Description |
| --- | --- |
| `auth_error_peer.py` | Un serveur stdio strict 2026-07-28. `get_forecast` nécessite `WEATHER_TOKEN=let-me-in`, sinon il renvoie `-32010`. Il répond à `initialize` par `-32022`. Avec le jeton, c'est le pair moderne. |
| `legacy_peer.py` | Un serveur stdio figé 2025-11-25. `--discover-error` détermine sa réponse à `server/discover` : `-32601`, `-32602`, `-32000`, `{}` ou le silence. |
| `broken_peer.py` | Un pair mort qui reste silencieux ou écrit des données corrompues. |
| `http_peer.py` | Un serveur HTTP Streamable figé 2025-11-25 qui répond à `server/discover` par un statut 400, 401 ou 403. |
<!-- markdownlint-enable MD013 -->

Les classes de `src/main/java/com/microsoft/mcp/sample/migration` effectuent
le travail du laboratoire :

- `Negotiator` définit la politique de connexion. Il envoie une sonde avec `server/discover`
  par l'intermédiaire du client moderne et détermine l'ère à partir de la réponse. Il se rabat
  sur le client ancien uniquement si `Options.allowLegacy()` vaut true.
  `Options.strict()` ne se rabat jamais sur l'ancien client.
- `RecordingTransport` et `RecordingLegacyTransport` enveloppent les
  transports propres au SDK et enregistrent chaque message JSON-RPC dans un seul `WireTrace`.
- `RevisionProof.prove()` détermine, à partir de la seule trace, quelle révision a été exécutée.
  `requireModern()` lance une exception `SilentDowngrade`, sauf si la trace montre un
  `server/discover` réussi et que chaque requête ultérieure transporte `2026-07-28`
  dans `_meta`. Utilisez-le comme garde-fou CI.
- `Exercise.tryTool()` et `tryResources()` renvoient un `Outcome` :
  `unsupported` lorsque le pair n'annonce pas une capacité ou ne répertorie pas d'outil
  (rien n'est envoyé), `failed` lorsqu'une requête a été envoyée et a échoué, ou `ok`.
- `NegotiationException` a une sous-classe pour chaque résultat de la politique :
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable` et `SilentDowngrade`. Les tests vérifient le type, et pas seulement
  qu'un échec s'est produit.

### Enregistrement des échanges sur le réseau

Les deux clients du SDK prennent un transport que vous construisez et leur transmettez. Le client moderne
`McpClientTransport` possède une seule méthode, `exchange()` ; `RecordingTransport`
enregistre donc chaque requête avant de la transmettre au transport réel, puis
enregistre chaque message reçu en retour. `RecordingLegacyTransport` fait de même pour les méthodes
`sendMessage()` et `connect()` du client ancien.

Chaque message envoyé par un client passe par l'enveloppe ; la liste des méthodes envoyées
est donc complète. Lorsqu'un test affirme que le client a envoyé exactement
`server/discover`, `tools/list` et `tools/call`, cela prouve qu'aucun
`initialize` n'a été envoyé. Le pair n'a pas besoin de coopérer.

## Ce que prouve chaque test

Les noms des tests sont présentés sous la forme `Class.method`. Chaque classe reflète la classe Python
de [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), dont le nom se termine par
`Tests` plutôt que par `Test`. Par exemple, `StdioCompatibilityTest` reflète
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | Ce qu'il prouve | Règle |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Face au pair moderne, un client strict négocie `2026-07-28`. Le client envoie exactement `server/discover`, `tools/list`, `tools/call` ; aucun `initialize` n'est donc envoyé. `structuredContent` correspond à `outputSchema` et `requireModern()` réussit. | Un client prenant en charge les deux ères « **DEVRAIT** envoyer `server/discover` comme sonde avant d'envoyer toute autre requête » ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Un `-32022` qui répertorie `2026-07-28` amène le SDK à réessayer `server/discover` une fois. Le résultat est moderne, sans repli, même lorsque l'ancien mode est autorisé. Utilise un transport factice. | « Le client **DEVRAIT** sélectionner une version mutuellement prise en charge dans la liste `supported` et réessayer la requête » ([gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Un `-32022` qui répertorie uniquement `2099-01-01` lance `NoMutualVersion`, même lorsque l'ancien mode est autorisé. Utilise un transport factice. | Gestion des versions : « ou afficher une erreur à l'utilisateur si aucune version compatible n'existe » ; stdio : « Ne **vous rabattez pas** sur `initialize` » |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` et `-32021` lancent `ModernPeer`. Utilise un transport factice. | « une erreur JSON-RPC moderne reconnue ... identifie un serveur moderne » ([gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000` et `{}` se rabattent tous sur `initialize` à `2025-11-25` lorsque l'ancien mode est autorisé. La trace est `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, et `requireModern()` le rejette comme étant `legacy`. | « Le repli **NE DOIT PAS** dépendre d'un code d'erreur particulier » (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | En l'absence de réponse dans le délai d'expiration de la sonde d'une seconde, le client se rabat sur l'ancien mode si celui-ci est autorisé. Un client strict lance plutôt `DowngradeRefused` (« aucune réponse à server/discover en moins d'une seconde »). | « ne répond pas dans un délai raisonnable : le serveur est ancien » (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Un pair silencieux ou corrompu lance `PeerUnavailable` en moins de 7 secondes, même après un repli. La trace reste `unproven`. | Bonne pratique : limiter la durée de chaque attente |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Un client strict face à `legacy_peer` (`-32601` et `-32000`) lance `DowngradeRefused` avec le message « server/discover a échoué avec -32601 (Method not found). Le pair est peut-être un serveur 2025-11-25, mais ce client exige 2026-07-28 et ne se rabattra pas sur initialize. » Seul `server/discover` a été envoyé. | Client moderne face à un ancien serveur : « Sur stdio, les clients **DEVRAIENT** envoyer `server/discover` en premier pour provoquer un échec déterministe ; le client affiche ensuite à l'utilisateur un message d'erreur exploitable » ([gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Un client moderne simple, sans sonde, envoie `tools/call` à `legacy_peer`. Le pair l'exécute selon les règles 2025, et le SDK renvoie les prévisions sans erreur. Seul `requireModern()` le remarque : « la trace montre un résultat non prouvé : les requêtes ont reçu une réponse, mais aucune négociation ni découverte n'a réussi ». | « la sonde reste **RECOMMANDÉE** : certains anciens serveurs ... traiteraient une méthode dont l'ère est ambiguë (telle que `tools/call`) selon la sémantique de l'ancienne ère » (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Le client ancien du SDK envoie `initialize` et `notifications/initialized`, et reçoit `2025-11-25`. Seul le choix de ce paquet permet d'utiliser 2025. `requireModern()` rejette toujours la trace comme étant `legacy`. | Bonne pratique : faire de la rétrogradation un choix visible |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Une trace où `server/discover` et `initialize` ont tous deux réussi prouve `conflict`, et `requireModern()` la rejette. | Bonne pratique : le contrôle de trace du laboratoire |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` lors de la sonde (`--guard-discover`) lance `PermissionDenied`, même lorsque l'ancien mode est autorisé. | L'écart délibéré du laboratoire par rapport à la lettre de la spécification ; voir [Décider quand se rabattre sur l'ancien mode](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Sans le jeton, l'ère reste moderne et `get_forecast` renvoie `failed` avec « Erreur JSON-RPC -32010 : autorisation refusée : définissez WEATHER_TOKEN ». `requireModern()` réussit toujours. | Bonne pratique : corriger les identifiants, ne jamais rétrograder |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Les statuts HTTP 401 et 403 lors de la sonde lancent `PermissionDenied`, et seul `server/discover` a été envoyé. Le `McpHttpStatusException` du SDK conserve le défi `WWW-Authenticate` (`resource_metadata=` ou `insufficient_scope`). | Bonne pratique : les statuts 401 et 403 relèvent de l'[autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), et non de la gestion des versions |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Un 400 vide fait qu’un client strict lève `DowngradeRefused`. Lorsque le mode hérité est autorisé, le client HTTP hérité réessaie à la même URL, et `get_forecast` fonctionne sans aucun identifiant. C’est pourquoi le repli est facultatif. | "Sur `400 Bad Request`, le client **DEVRAIT** inspecter le corps de la réponse avant de réessayer"; "Si le corps est vide ou ne contient pas d’erreur JSON-RPC moderne reconnue, réessayer avec `initialize`" ([HTTP en flux continu](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Un `structuredContent` valide est `ok` dans les deux générations. | "Les serveurs **DOIVENT** fournir des résultats structurés conformes à ce schéma" ([outils](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Avec `--bad-output`, le client moderne renvoie le contenu erroné sans le vérifier ; `Exercise` le valide et signale `failed` (« Contenu structuré invalide : ... »). Le client hérité le rejette lui-même (« Échec de la validation du résultat de l’appel d’outil »). Le contenu erroné est transmis, donc l’outil a bien été exécuté. | "Les clients **DEVRAIENT** valider les résultats structurés selon ce schéma" (outils) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Dans les deux générations, `resources` et l’outil `get_alerts` sont `unsupported`. Après la connexion, la seule requête envoyée est `tools/list` ; ni `resources/list` ni `tools/call` ne sont envoyés. | Pratique : une fonctionnalité non prise en charge et un échec nécessitent des correctifs différents ; voir [Non pris en charge ne signifie pas échoué](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | La vérification des traces Java concorde avec celle de Python pour les transcriptions dans `../python/traces` : `before` est `legacy` à `2025-11-25`, `after` réussit `requireModern()` sans `initialize`, et `fallback` est `legacy` après une réponse de sonde `-32601`. | Pratique : vérifier chaque langage avec une même transcription |
<!-- markdownlint-enable MD013 -->

## Comportement observé du SDK

Ces observations proviennent d’exécutions de tests effectuées le 2026-12-05 avec le SDK Java 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 et Python 3.13.14 sous Windows.

- **Aucun repli automatique.** Le client moderne n’envoie jamais `initialize`, et
  vous ne pouvez pas modifier sa liste de versions : la méthode de construction `protocolVersions()`
  est privée au package (`McpClient.java` L165), et la liste est définie par défaut sur
  `[2026-07-28]` (L91). Le client hérité envoie toujours `initialize`. Pour
  prendre en charge les deux générations, votre code choisit le client, comme le fait `Negotiator`.
- **Aucune sonde automatique.** Le client moderne appelle `server/discover` uniquement lorsque
  vous appelez `discover()`. Sans cela, un appel à un ancien pair peut réussir
  silencieusement, comme le montre `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt`.
- **L’absence de `resultType` est considérée comme `complete`.** La réponse de 2025 ne contient pas de
  `resultType`, et le client moderne l’accepte. Le
  [fichier README de la leçon 18 pour Java](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  décrit la même lacune.
- **Une réponse `{}` est décodée en tant que `DiscoverResult`.** Le SDK renseigne les valeurs par défaut
  et consigne un avertissement. `Negotiator` vérifie la réponse brute pour
  y trouver `supportedVersions` ; `{}` est donc considéré comme hérité.
- **Le client moderne ne vérifie pas `outputSchema`.** `Exercise` valide
  `structuredContent` avec le propre `JsonSchemaValidator` du SDK
  (`McpJsonDefaults.getSchemaValidator()`).
- **Le client hérité vérifie `outputSchema`** lorsque vous activez
  `enableCallToolSchemaCaching(true)`. Il lève alors
  `IllegalArgumentException` (« Échec de la validation du résultat de l’appel d’outil »). Lorsque
  la mise en cache est activée, il envoie aussi `tools/list` dans `initialize()`, ce qui explique pourquoi
  la trace de repli se termine par `tools/list`.
- **`-32022` fait l’objet d’une nouvelle tentative** avec la première des versions du client que contient
  la liste `supported` de l’erreur. Sinon, le client lève
  `McpException`. `-32021` arrive sous la forme de `McpMissingClientCapabilityException`,
  une sous-classe de `McpException`.
- **Les erreurs HTTP conservent leurs détails.** `McpHttpStatusException` contient
  `statusCode()`, `headers()` et `body()` ; vous pouvez donc lire le
  défi `WWW-Authenticate` et démarrer le flux d’authentification.
- **Le transport stdio moderne ignore les lignes qui ne sont pas au format JSON-RPC**, de sorte qu’un
  pair produisant des données incorrectes semble silencieux : la sonde se termine par
  `McpTimeoutException`.
- **Un repli stdio redémarre le pair.** Les deux clients ne partagent pas de
  transport ; le client hérité démarre donc un nouveau processus. Sur HTTP, il
  réutilise l’URL.

## Fonctionnalités non prises en charge attendues

Voici ce que le SDK Java 2.2.0 ne propose pas. Les tests les considèrent comme
attendus, et non comme des échecs :

- **Un mode automatique pour les deux générations.** Le `mode="auto"` de Python et le
  `versionNegotiation: { mode: 'auto' }` de TypeScript n’ont pas d’équivalent en Java ; les
  éléments probants figurent dans [Comportement observé du SDK](#observed-sdk-behavior). Ainsi,
  le `test_sdk_auto_mode_downgrades_on_a_bare_401` de Python n’a pas de
  pendant en Java : il n’existe aucun mode automatique de rétrogradation.
- **Choisir une version de protocole sur le client moderne.**
- **Valider le schéma de sortie sur le client moderne.** `Exercise` le fait.
- **Rejeter l’absence de `resultType`.** Le résultat décodé n’indique pas
  si le champ était absent ; la vérification des traces est donc le seul contrôle.
- **Les extensions, y compris Tasks.** Voir la
  [fiche](../../cards/java.md#tier-and-extensions).

## Le SDK officiel, pas LangChain4j

Cette suite utilise `io.modelcontextprotocol.sdk:mcp`, le SDK Java officiel figurant dans la
[liste des SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j n’est pas
le SDK MCP officiel, et un exemple LangChain4j ne démontre pas la conformité au 2026-07-28.
Spring AI 2.1.0 s’appuie sur le SDK officiel, mais reste sur le
protocole hérité à moins de définir `protocol: MODERN` ; voir la
[fiche](../../cards/java.md#choose-the-library).

## NON VÉRIFIÉ

- **CI de l’exemple.** Le dossier est enregistré dans `.github/samples.json`, et
  `python .github/scripts/samples_ci.py --run` a réussi en local (19 tests).
  Il n’a pas encore été exécuté dans GitHub Actions. Le travail Maven nécessite Python sur
  l’exécuteur pour démarrer les pairs.
- **macOS et Linux.** Seul Windows a été testé. Les pairs et les délais d’attente ne
  dépendent pas du système d’exploitation, mais les lignes de journal peuvent différer.
- **Spring AI `protocol: MODERN`.** La suite utilise directement le SDK.
- **`-32022`, `-32020` et `-32021` provenant d’un vrai pair.** Aucun pair figé ne les envoie ;
  ces tests utilisent donc un transport simulé.
- **HTTP 5xx, 405, 3xx et délais d’attente HTTP.** `Negotiator` les considère comme une
  panne (`PeerUnavailable`), mais aucun pair figé ne les envoie ; aucun test
  ne les couvre donc.
- **La ligne incorrecte dans la trace.** Le transport stdio moderne l’ignore
  avant que `RecordingTransport` ne la voie ; la trace ne peut donc pas l’afficher.
- **`modern_peer.py`.** Cela nécessite le SDK Python. Cette suite utilise le
  `auth_error_peer.py` de la bibliothèque standard avec le jeton comme pair moderne ; vous
  n’avez donc rien à installer pour Python.
- **Les autres vérifications de Python.** `RegistrationTests` vérifie
  l’enregistrement `x-mcp-header` d’un serveur Python, et
  `test_fresh_captures_match_the_committed_traces` réenregistre les transcriptions
  avec le SDK Python. Cette suite ne teste que le client et ne comporte ni l’une ni l’autre.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->