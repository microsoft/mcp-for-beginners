# Fiche de migration Java

> Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez cette fiche pour faire passer un pair MCP Java de la révision 2025-11-25 à la
2026-07-28. Elle couvre uniquement la parité des fonctionnalités de base et ne comporte aucun exercice sur les extensions.

## Choisir la bibliothèque

- **SDK officiel.** Utilisez MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  L’API 2026-07-28 se trouve dans `io.modelcontextprotocol.modern.server` (le point
  d’entrée `McpServer`) et dans `io.modelcontextprotocol.modern.client` (le point d’entrée
  `McpClient`). Les packages `io.modelcontextprotocol.server` et
  `io.modelcontextprotocol.client` n’ont pas changé et utilisent toujours les
  anciennes révisions. Vous choisissez le protocole en choisissant le package. Consultez les
  [notes de version 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  et le
  [guide du serveur moderne](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Sélectionnez explicitement le protocole moderne. Sans le paramètre
  , un serveur ou une connexion reste sur le protocole hérité :
  - Serveur : `spring.ai.mcp.server.protocol=MODERN`. Consultez
    [MCP 2026-07-28 (« Moderne ») Serveurs](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client : définissez `protocol: MODERN` sur chaque
    `spring.ai.mcp.client.streamable-http.connections.<name>` . Consultez
    [MCP 2026-07-28 (« Moderne ») Connexions](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** n’est pas le SDK MCP officiel. La
  [liste des SDK](https://modelcontextprotocol.io/docs/sdk) mentionne
  `modelcontextprotocol/java-sdk` pour Java. Un exemple LangChain4j ne démontre pas la conformité à
  2026-07-28.

## Le mode sans état hérité n’est pas celui de juillet

Le serveur sans état hérité du SDK (`McpStatelessSyncServer` avec
`HttpServletStatelessServerTransport`) utilise les révisions 2025-11-25 et antérieures
. L’exécuter sans sessions n’en fait pas un serveur 2026-07-28.
Les notes de version 2.2.0 indiquent que le nouveau protocole est dans son propre package « afin de
distinguer ce protocole “moderne, sans état” de l’“implémentation héritée, sans état”
».

## Ce qui change

- Il n’y a pas de `initialize` poignée de main. Le serveur moderne rejette `initialize`
  avec une erreur de version non prise en charge. Les clients appellent `server/discover`, ou envoient directement une
  requête.
- Chaque requête contient la version du protocole, les capacités du client et les informations
  du client dans `_meta`. Une enveloppe manquante entraîne une erreur Invalid Params (`-32602`), et une version
  non prise en charge entraîne `-32022`.
- Il n’y a pas d’ `Mcp-Session-Id` en-tête. L’état réside dans des poignées émises par le serveur,
  liées à l’appelant.
- Les clients HTTP envoient `Mcp-Method` et `Mcp-Name`, et le serveur les vérifie
  par rapport au corps (`-32020` en cas de divergence).
- Les requêtes initiées par le serveur sont remplacées par des requêtes à plusieurs allers-retours : le
  serveur renvoie un résultat avec `resultType: "input_required"`. Les racines,
  l’échantillonnage et la journalisation sont
  [obsolètes](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Consultez le
  [journal des modifications](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Niveaux et extensions

Java est de niveau 2 dans la [liste des SDK](https://modelcontextprotocol.io/docs/sdk).
La [page des niveaux des SDK](https://modelcontextprotocol.io/community/sdk-tiers) indique que
les SDK de niveau 2 « sont activement maintenus et progressent vers une prise en charge complète de la spécification ». Un niveau ne garantit jamais la prise en charge des extensions : la même page indique que
les extensions de protocole telles que Tasks « ne sont requises pour aucun niveau ». Java SDK
2.2.0 répertorie Tasks sous « Pas encore pris en charge » pour le
serveur
[et répertorie « Extensions, y compris Tasks » pour le](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
client
[.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Ne prétendez pas que Java prend en charge les extensions en vous fondant sur cette fiche.

## Exécuter le contrôle de parité

Le portage Java de la
[leçon de base sur le mode sans état](../../17-stateless-core/solution/java/README.md) exécute
les mêmes tests indépendants du langage que les solutions Python, TypeScript et C# .
Utilisez Temurin JDK 25.0.5.1+2, Maven 3.9.x et Python 3.13.17. Depuis
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Résultat attendu :

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test de protocole:** `Ran 5 tests` et `OK`.
- **Test de transcription:** `Ran 1 test` et `OK`. Le test rejoue les neuf étapes
  de la transcription réseau partagée.

Ces vérifications couvrent la découverte, l’enveloppe par requête et les erreurs de version,
les indications de cache avec un ordre d’outils fixe, ainsi qu’une poignée liée à l’appelant sur
deux réplicas. Elles ne couvrent pas les requêtes à plusieurs allers-retours,
`subscriptions/listen`, les ressources ni les extensions.

## Exécuter l’exercice avec l’ancien pair

L’ [exercice Java avec l’ancien pair](../solution/java/README.md) connecte les clients modernes et hérités du SDK 2.2.0
aux mêmes pairs Python figés que la solution Python, puis vérifie les échanges réseau. Utilisez le même JDK et Maven, ainsi que Python 3.10 ou
une version ultérieure, comme
indiqué dans `python`. Depuis
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Résultat attendu `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Les tests
ont observé le comportement suivant avec SDK 2.2.0 :

- **Il n’y a pas de repli automatique.** Le client moderne n’envoie jamais
  `initialize`, et le client hérité le fait toujours. Choisir le package, c’est choisir l’époque ; la solution ne bascule donc que si vous l’activez explicitement.
  Le client moderne ne détecte pas automatiquement le protocole
- **Le client moderne ne vérifie pas lui-même la compatibilité.** Appelez `discover()` en premier.
  Sans cela, un `tools/call` vers un pair 2025-11-25 réussit sans erreur,
  car le client considère qu’une absence de `resultType` signifie que tout est complet. Seule une vérification
  par trace détecte cela.
- **Le client moderne ne valide pas `structuredContent`** par rapport au
  `outputSchema`. La solution effectue la validation avec le
  `JsonSchemaValidator`du SDK. Le client hérité ne valide que si vous appelez
  `enableCallToolSchemaCaching(true)`.
- **Les réponses HTTP 401 et 403 arrivent sous forme de `McpHttpStatusException`** avec leur statut, leurs
  en-têtes et leur corps ; le défi `WWW-Authenticate` est donc conservé. La
  solution n’envoie jamais `initialize` après celles-ci.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->