# Noyau sans état avec Java

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Découvrez la découverte, les métadonnées par requête, les handles explicites et l’autorisation
avec le SDK Java officiel MCP. Consultez la
[leçon et l’avertissement sur l’identité réservée à l’environnement local](../../README.md) avant d’exécuter le
mode.

Ce port n’utilise que l’API moderne du SDK, `io.modelcontextprotocol.modern`. Il
n’utilise pas les packages hérités `io.modelcontextprotocol.server` ni les packages
`io.modelcontextprotocol.client` ni Spring. Il se comporte comme les solutions Python,
TypeScript et C# et réussit les mêmes tests indépendants du langage.

## Prérequis et configuration

Utilisez Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x et Python 3.13.17 pour
les exécutants de tests de la bibliothèque standard. Dans ce répertoire :

```powershell
mvn -B -ntp clean verify
```

La compilation s’effectue avec `--release 25`, exécute trois tests JUnit et génère deux
JAR exécutables : `target\server.jar` et `target\client.jar`. La compilation traite les
avertissements comme des erreurs.

Les versions épinglées sont :

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` plus le mappeur JSON Jackson 3
  de).
- `tomcat-embed-core` 11.0.29, le conteneur de servlets qui exécute le SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, qui écrit les journaux sur stderr pour que STDIO reste propre.
- JUnit 6.1.3.

Le SDK lui-même apporte `reactor-core` 3.9.0-RC1, qui est la version que
`mcp-core` 2.2.0 déclare. Cet exemple ne la remplace pas.

Les fichiers source se trouvent dans `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` contient les deux outils et le magasin de paniers partagé :
  des handles attribués par le serveur et associés à l’appelant, une expiration de 300 secondes et une
  limite de 100 paniers.
- `StatelessServer.java` exécute un SDK `McpServer` sur STDIO, ou, avec `--http`
  exécute deux réplicas Tomcat derrière une passerelle.
- `LocalBoundary.java` est un filtre de servlet qui vérifie Origin, Host et les
  jetons pédagogiques. Il transmet l’appelant au SDK via le contexte de
  transport.
- `Gateway.java` est une passerelle HTTP à répartition circulaire qui ajoute un en-tête `X-Replica` à chaque réponse
  à chaque réponse.
- `StatelessClient.java` est le client du SDK : découverte, sonde de version non prise en charge, indications de cache et handle qui continue sur un autre réplica.
  sur un autre réplica.

## Exécution

```powershell
java -jar target\client.jar
```

Le client lance `target\server.jar` sur STDIO et affiche :

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Le client épingle la révision et effectue une véritable découverte, sans solution de repli héritée.
solution de repli héritée.

Pour HTTP, laissez ce serveur en cours d’exécution :

```powershell
java -jar target\server.jar --http
```

Il affiche `{"url":"http://127.0.0.1:8017/mcp"}`. Utilisez `--port 0` pour choisir un
port libre. Dans un autre terminal :

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Attendez-vous à `Created on A; continued on B` (ou `B` puis `A`) et
`Documents: guide`. Arrêtez le serveur avec Ctrl+C.

## Vérification

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.17.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Attendez-vous à :

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test du protocole:** cinq tests réussis.
- **Test de transcription:** un test réussi qui rejoue les neuf étapes de la
  transcription réseau partagée.
- **Inspecteur:** deux outils répertoriés, dans l’ordre : `create_basket` puis
  `add_document`.

Les tests lancent et arrêtent leurs propres serveurs. La provenance des API et les limites des éléments probants
sont indiquées dans la [leçon](../../README.md#inspector-and-source-provenance).

## Ce que le SDK Java fait ou ne fait pas ici

Le SDK gère le cœur du protocole. Cet exemple s’appuie sur lui pour :

- `server/discover` et l’enveloppe par requête `_meta` . Une requête sans
  `_meta` renvoie Invalid Params (`-32602`). Une version non prise en charge renvoie
  `-32022`, avec les versions prises en charge répertoriées dans `data.supported`.
- Indications de cache. `ToolsFeature.ofSync` a par défaut la valeur `tools/list` et `ttlMs=0` à
  `cacheScope=private`. Le dépôt renvoie les outils dans un ordre fixe.
- La vérification que les en-têtes `Mcp-Method` et `Mcp-Name` correspondent au corps, avec
  `-32020` en cas de divergence.
- La validation des arguments des outils et des résultats structurés selon les schémas d’entrée et de sortie de chaque outil.
  et de sortie de chaque outil.
- Vérifications des en-têtes Host via `DefaultServerTransportSecurityValidator`.
- En HTTP, aucun en-tête de session. Chaque requête est traitée séparément, de sorte que la
  passerelle peut l’envoyer à l’un ou l’autre des réplicas.

L’exemple ajoute lui-même certains éléments, et certaines fonctionnalités ne sont pas implémentées :

- **Validation d’Origin.** La leçon n’accepte que les `http` origines pour
  `localhost` ou `127.0.0.1`; les origines vides et non locales reçoivent une réponse 403.
- **Identité de l’appelant.** La correspondance entre le jeton Bearer et l’appelant est du code d’exemple et
  n’accepte que les deux jetons pédagogiques locaux documentés. Le SDK fournit le
  `contextExtractor` point d’extension qui transmet l’appelant aux outils. Avec STDIO, il n’y a
  pas d’en-têtes, donc l’appelant est `local-process`.
- **Sonde de version non prise en charge.** Le client du SDK envoie toujours sa propre version de protocole. Le client construit l’
  enveloppe de requête `1900-01-01` à la main et l’
  envoie via la méthode `exchange` du transport du SDK.
- **Réplicas et passerelle.** Les deux réplicas s’exécutent dans une seule JVM et partagent le magasin de paniers
  ainsi que la clé qui scelle l’état des requêtes à plusieurs allers-retours. Une flotte de
  processus distincts nécessiterait une base de données et une clé partagée configurée. La
  passerelle est du code d’exemple, elle ne fait pas partie du SDK.
- **Non testé.** Les requêtes à plusieurs allers-retours (`input_required`),
  `subscriptions/listen`, ainsi que les ressources, sont prises en charge par le SDK, mais ne sont pas utilisées
  dans cette leçon ; les tests ne les vérifient donc pas.
- **Non pris en charge.** L’extension Tasks n’est pas prise en charge par le SDK Java 2.2.0
  ([serveur](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Cet exemple ne prétend pas prendre en charge l’extension.
- **Stabilité de l’API.** L’API moderne peut changer dans les versions mineures jusqu’à la version 3.0.
- **Répertoires temporaires.** Tomcat crée des répertoires temporaires vides sous
  `%TEMP%\mcp-for-beginners-17-java`. Vous pouvez les supprimer après une exécution.

## Différences de migration

Voici les changements par rapport à un serveur Java écrit pour la révision 2025-11-25.
Sources : les
[notes de version du SDK Java 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[Serveur MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[Client MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
et le [journal des modifications de la spécification](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Pour les changements d’API au sein de la branche 2.x, consultez
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Choix de l’API.** Un serveur datant de la révision 2025-11-25 utilise l’API héritée
  `io.modelcontextprotocol.server.McpServer`. Ce serveur utilise
  `io.modelcontextprotocol.modern.server.McpServer`. Le choix du protocole se fait en
  choisissant le package ; rien ne bascule automatiquement.
- **Échange de version.** L’échange `initialize` et `notifications/initialized` a disparu. Le serveur moderne rejette
  avec une erreur de version non prise en charge. Les clients appellent `initialize` , ou envoient directement une requête.
  Échange de version `server/discover`, ou envoient directement une requête.
- **Capacités et version.** Ces éléments étaient négociés une seule fois par connexion. Désormais,
  chaque requête les transporte dans son `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, et
  `clientInfo`).
- **Sessions.** Il n’y a pas d’en-tête `Mcp-Session-Id` ni d’état par session.
  Le serveur n’envoie aucun en-tête de session. L’état se trouve dans des handles attribués par le serveur
  et associés à l’appelant.
- **En-têtes HTTP.** Les clients envoient `Mcp-Method` et `Mcp-Name`, et le serveur
  les vérifie par rapport au corps.
- **Catalogues.** Les spécifications enregistrées sur le serveur sont remplacées par des
  dépôts que vous implémentez, comme `McpSyncToolRepository`, avec des indications de cache
  .
- **Requêtes du serveur vers le client.** L’échantillonnage, l’élicitation, les racines et le ping sont
  remplacés par des `input_required` résultats. Les racines, l’échantillonnage et la journalisation sont
  obsolètes.

L’option héritée sans état (`McpStatelessSyncServer` avec
`HttpServletStatelessServerTransport`) ne correspond pas au protocole 2026-07-28. Elle parle toujours
les révisions 2025-11-25 et antérieures. Les notes de version 2.2.0 indiquent que le package moderne
existe « pour différencier ce protocole “moderne, sans état” de l’implémentation
“héritée, sans état” ». Si vous utilisez Spring AI 2.1.0, sélectionnez explicitement le
`MODERN` mode ; une valeur par défaut héritée ne rend pas un serveur conforme à
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->