# Fiche de migration Java

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez cette fiche pour faire passer un pair MCP Java de la révision 2025-11-25 à la
2026-07-28. Elle couvre uniquement la parité des fonctionnalités de base et ne comporte aucun exercice sur les extensions.

## Choisir la bibliothèque

- **SDK officiel.** Utilisez MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  L'API 2026-07-28 se trouve dans `io.modelcontextprotocol.modern.server` (point
  d'entrée `McpServer`) et `io.modelcontextprotocol.modern.client` (point d'entrée
  `McpClient`). Les `io.modelcontextprotocol.server` et
  `io.modelcontextprotocol.client` packages hérités sont inchangés et prennent toujours en charge les
  anciennes révisions. Vous choisissez le protocole en choisissant le package. Consultez les
  [notes de version 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  et le
  [guide du serveur moderne](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Sélectionnez explicitement le protocole moderne. Sans le
  paramètre, un serveur ou une connexion reste sur le protocole hérité :
  - Serveur : `spring.ai.mcp.server.protocol=MODERN`. Consultez
    [MCP 2026-07-28 (« Moderne ») Serveurs](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client : définissez `protocol: MODERN` sur chaque
    `spring.ai.mcp.client.streamable-http.connections.<name>` point d'entrée. Consultez
    [MCP 2026-07-28 (« Moderne ») Connexions](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** n'est pas le SDK MCP officiel. La
  [liste des SDK](https://modelcontextprotocol.io/docs/sdk) mentionne
  `modelcontextprotocol/java-sdk` pour Java. Un exemple LangChain4j ne démontre pas la conformité à
  2026-07-28.

## Le mode sans état hérité n'est pas le mode sans état de juillet

Le serveur sans état hérité du SDK (`McpStatelessSyncServer` avec
`HttpServletStatelessServerTransport`) prend en charge 2025-11-25 et les révisions antérieures
révisions. L'exécuter sans sessions n'en fait pas un serveur 2026-07-28.
Les notes de version 2.2.0 placent le nouveau protocole dans son propre package « afin de
distinguer ce protocole “moderne, sans état” de l’implémentation “héritée, sans état”
».

## Ce qui change

- Il n'y a pas de `initialize` négociation initiale. Le serveur moderne rejette `initialize`
  avec une erreur de version non prise en charge. Les clients appellent `server/discover`, ou envoient directement une
  requête.
- Chaque requête contient la version du protocole, les capacités du client et les
  informations du client dans `_meta`. Une enveloppe manquante entraîne une erreur Invalid Params (`-32602`), et une
  version non prise en charge entraîne `-32022`.
- Il n'y a pas d' `Mcp-Session-Id` en-tête. L'état réside dans des identifiants émis par le serveur
  et associés à l'appelant.
- Les clients HTTP envoient `Mcp-Method` et `Mcp-Name`, et le serveur les vérifie
  par rapport au corps (`-32020` en cas de divergence).
- Les requêtes initiées par le serveur sont remplacées par des requêtes à plusieurs allers-retours : le
  serveur renvoie un résultat avec `resultType: "input_required"`. Les racines,
  l'échantillonnage et la journalisation sont
  [obsolètes](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Consultez le
  [journal des modifications](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Niveau et extensions

Java est de niveau 2 dans la [liste des SDK](https://modelcontextprotocol.io/docs/sdk).
La [page des niveaux des SDK](https://modelcontextprotocol.io/community/sdk-tiers) indique que
les SDK de niveau 2 « sont activement maintenus et progressent vers une prise en charge complète de la spécification ». Aucun niveau ne garantit la prise en charge des extensions : la même page indique que les extensions du protocole, comme Tasks, « ne sont requises pour aucun niveau ». Java SDK
2.2.0 répertorie Tasks dans la catégorie « Pas encore pris en charge » pour le
serveur
et répertorie « Extensions, y compris Tasks » pour le
[serveur](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
client
[N'affirmez pas que Java prend en charge les extensions sur la foi de cette fiche.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Exécuter le contrôle de parité

## La version Java de la

leçon sur le cœur sans état
[exécute](../../17-stateless-core/solution/java/README.md) les mêmes tests indépendants du langage que les solutions Python, TypeScript et C.
Utilisez Temurin JDK 25.0.5.1+2, Maven 3.9.x et Python 3.13.17. Depuis# Utilisez Temurin JDK 25.0.5.1+2, Maven 3.9.x et Python 3.13.17. Depuis
Résultat attendu :
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Maven

- **Test de protocole:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **et:** `Ran 5 tests` Test de trace `OK`.
- **et:** `Ran 1 test` . Le test rejoue les neuf étapes `OK`de la trace réseau partagée.
  Ces vérifications couvrent la découverte, l'enveloppe par requête et les erreurs de version, les indications de cache avec un ordre d'outils fixe, ainsi qu'un identifiant associé à l'appelant entre

deux répliques. Elles ne couvrent pas les requêtes à plusieurs allers-retours,
, les ressources ni aucune extension.
Exécuter l'exercice avec l'ancien pair
`subscriptions/listen`L'

## exercice Java avec l'ancien pair

connecte les clients modernes et hérités du SDK 2.2.0 [aux mêmes pairs Python figés que la solution Python et vérifie les échanges réseau. Utilisez le même JDK et Maven, ainsi que Python 3.10 ou](../solution/java/README.md) une version ultérieure comme
. Depuis
Résultat attendu
. Les tests `python`ont observé ce qui suit à propos du SDK 2.2.0 :
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Il n'y a pas de repli automatique `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`Le client moderne n'envoie jamais
, tandis que le client hérité l'envoie toujours. Choisir le package, c'est

- **choisir l'époque ; la solution n'effectue donc un repli que si vous l'activez..** Le client moderne ne fait pas de détection par lui-même
  `initialize`Appelez
  d'abord.
- **Sans cela, un.** à un pair 2025-11-25 réussit sans erreur, `discover()` car le client considère une absence de
  comme complète. Seule une `tools/call` garde de trace permet de le détecter.
  Le client moderne ne valide pas `resultType` par rapport au
  . La solution effectue la validation avec le
- **du SDK. `structuredContent`** Le client hérité ne valide que si vous appelez
  `outputSchema`Les réponses HTTP 401 et 403 arrivent sous forme de
  `JsonSchemaValidator`avec le statut,
  `enableCallToolSchemaCaching(true)`.
- **les en-têtes et le corps, si bien que le défi `McpHttpStatusException`** est conservé. La
  solution n'envoie jamais `WWW-Authenticate` après ces réponses.
  après ces réponses. `initialize` après ces réponses.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->