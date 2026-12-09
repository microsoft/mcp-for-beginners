# Fiche de migration TypeScript

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez cette fiche pour migrer un serveur et un client MCP TypeScript du package v1
`@modelcontextprotocol/sdk` package (2025-11-25 et versions antérieures) vers les
packages modulaires v2.4.0 (2026-07-28). Tous les noms d’API indiqués ici ont été vérifiés par rapport au
[tag v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
du code source du SDK.

> [!IMPORTANT]
> L’étape 5 a été exécutée avec Node.js 26.14.0 et Python 3.13.14 (2026-12-04). Les
> autres extraits n’ont pas été exécutés séparément. Leurs noms d’API et les comportements cités
> proviennent du code source associé au tag et de la documentation liés dans chaque section.

Les deux guides officiels sont :

- [Mise à niveau de v1.x vers v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  la migration des packages.
- [Prise en charge de la révision 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  la migration du protocole. Les numéros de ligne ci-dessous renvoient à ce fichier, sauf indication contraire.

## Étape 1 : Quitter le monolithe v1

La v1 regroupait tout dans `@modelcontextprotocol/sdk`. La v2 sépare les composants :

| Package | Version | Éléments à importer |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio se trouve dans le sous-chemin `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio se trouve dans le sous-chemin `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Constantes Zod `*Schema` . |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. L’adaptateur Node possède sa propre séquence de versions. |

Exécutez le codemod à la racine du package, et non dans `./src`, car il réécrit également
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Le codemod prend en charge la plupart des renommages. Voici ceux que vous remarquerez :

- **Les imports Stdio passent dans un sous-chemin**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` devient
  `@modelcontextprotocol/client/stdio`.
- **La forme variadique de `server.tool()` est supprimée**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Utilisez `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` devient `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Les erreurs locales sont des `SdkError`, et les erreurs HTTP sont des
  `SdkHttpError` avec un `.status`.

## Étape 2 : Après la mise à niveau, le protocole utilisé reste 2025-11-25

La migration des packages ne change pas le protocole sur le réseau. Le guide de mise à niveau le précise à l’étape 7
(`SKILL.md` L38-44): un serveur qui appelle encore
`server.connect(new StdioServerTransport())` ne sert que les clients de l’ère 2025, et
« un client épinglé à 2026-07-28 ne peut pas s’y connecter ». Côté client,
« Par défaut, `Client.connect()` effectue la même poignée de main `initialize` 2025
que la v1.x, octet pour octet » (L43-44).

Un client par défaut construit manuellement reste donc un client historique :

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Étape 3 : Activer la prise en charge côté client

Ajoutez `versionNegotiation` aux options du client (L47-58 ;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` est `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
et `getNegotiatedProtocolVersion()` se trouvent respectivement aux `client.ts` L1397 et L1386.

| `mode` | Comportement face à un pair limité à 2025 |
| --- | --- |
| absent ou `'legacy'` (valeur par défaut) | Aucune sonde. `initialize`, comme en v1. |
| `'auto'` | Sonde `server/discover`, puis revient à `initialize`. `getProtocolEra()` renvoie `'legacy'`. |
| `{ pin: '2026-07-28' }` | Aucun repli. `connect()` rejette avec `SdkError(EraNegotiationFailed)` (L57-58 ; « aucun repli en mode épinglé » à `versionNegotiation.ts` L528-530). |

La ligne du mode épinglé correspond à la règle « l’échec du déclassement silencieux » de ce laboratoire, intégrée au SDK.

### Ce que `'auto'` considère comme preuve de l’ère

La politique de sondage du guide (L68-89) correspond aux règles de rétrocompatibilité de la spécification pour
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
et
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, et elle est plus stricte que le SDK Python 2.3.0 en matière d’authentification :

- **L’authentification ne détermine jamais l’ère.** « Une réponse HTTP `401` ou `403` qui rejette la sonde ne constitue
  jamais une preuve de l’ère ». `connect()` rejette avec un `SdkHttpError` dont le code est
  `ClientHttpAuthentication` ou `ClientHttpForbidden`, et ne revient pas en arrière
  (L75-82). Dans le code source, la sonde classe cette réponse comme `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Une réponse 5xx ne prouve pas non plus l’ère.** Elle est rejetée avec
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Les délais d’attente dépendent du transport.** Sur stdio, l’absence de réponse dans le délai `timeoutMs`
  indique un pair historique, donc le client revient en arrière. Sur HTTP, il rejette avec
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` se trouve à
  `versionNegotiation.ts` L53.
- **La sonde stdio s’exécute dans un processus frère.** Sur `StdioClientTransport`, le
  SDK effectue la sonde depuis un second processus de courte durée. Le processus propre à votre session
  ne voit jamais `server/discover` (L91-98). Selon le guide, cela tient au fait que les serveurs rmcp se terminent
  à toute requête reçue avant `initialize`. Ainsi, un enregistrement réseau TypeScript
  d’un repli ne montrera pas la sonde comme le fait la trace Python de ce laboratoire.
  Enregistrez le processus frère ou vérifiez `getProtocolEra()`.

Le guide indique aussi qui ne devrait pas utiliser `'auto'`par défaut : les CLI qui créent un processus à chaque invocation
et les outils de débogage, car la sonde modifie les transcriptions enregistrées (L118-123).

## Étape 4 : Prendre en charge les deux ères côté serveur

Un serveur construit sur `McpServer` ne change pas. Son point d’entrée, en revanche, change.

**Stdio.** Remplacez `await server.connect(new StdioServerTransport())` par
`serveStdio(() => buildServer())` de `@modelcontextprotocol/server/stdio`
(L197-213). Passez `{ legacy: 'reject' }` pour refuser les ouvertures de l’ère 2025. L’option
est déclarée comme `legacy?: 'serve' | 'reject'` à
`packages/server/src/server/serveStdio.ts` L98, et `serveStdio` se trouve à L375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** Utilisez `createMcpHandler(factory)` de `@modelcontextprotocol/server`
(L138-155 ; `createMcpHandler.ts` L682). Sa valeur par défaut `legacy: 'stateless'`
sert les requêtes de l’ère 2025 sans session, tandis que `'reject'` les refuse
(`createMcpHandler.ts` L168). Sur Node, enveloppez-le une fois avec `toNodeHandler(handler)`
de `@modelcontextprotocol/node` (L176 ; `packages/middleware/node/src/toNodeHandler.ts`
L129). Si vous disposez d’un serveur HTTP v1 avec sessions, dirigez le trafic 2025 vers celui-ci avec
`isLegacyRequest(request)` devant un gestionnaire `{ legacy: 'reject' }` .
(L157-174).

L’
[exemple à deux ères](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
du SDK montre les deux : `serveStdio(buildServer)` (`server.ts` L47) et
`createMcpHandler(buildServer)` (`server.ts` L50), avec un client qui se connecte
une fois avec `mode: 'legacy'` et une fois avec `mode: 'auto'` (`client.ts` L24-43).

## Étape 5 : Exécuter la transcription partagée

La [solution TypeScript de la leçon sur le cœur sans état](../../17-stateless-core/solution/typescript/README.md)
utilise déjà `serveStdio(..., { legacy: 'reject' })` et
`createMcpHandler(..., { legacy: 'reject' })` avec des packages épinglés à la version 2.4.0
et l’adaptateur Node à la version 2.1.2. Utilisez Node.js 26.14.0 et Python 3.13.17. Depuis
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Attendez-vous à obtenir `Ran 1 test` et `OK`. `npm test` exécute cette transcription après le
de la leçon, et l’exemple de CI exécute `test_protocol.py`, `npm test`. Le test
rejoue la
[transcription réseau](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)partagée, celle-là même
que tous les autres langages rejouent.

### Problème connu : le SDK 2.4.0 ne vérifie la version stdio qu’à l’ouverture

La spécification indique que si un serveur n’implémente pas la version demandée, il
**DOIT** répondre avec `UnsupportedProtocolVersionError`, et que « le serveur
accepte ou rejette chaque requête indépendamment »
([Négociation de la version du protocole](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

Dans le SDK 2.4.0, `serveStdio` ne classe que les messages d’ouverture. Après la
première requête moderne qui n’est pas `server/discover`, la connexion est épinglée
et les requêtes ultérieures sont transmises directement au serveur sans vérification de version. L’étape
de la transcription `unsupported-version` a révélé ce problème : après `tools/list` à
`2026-07-28`, un `tools/list` annonçant `1900-01-01` a renvoyé un résultat au lieu
de `-32022`. Le gestionnaire HTTP n’est pas concerné, car il vérifie chaque requête.

Le serveur de la leçon contourne ce problème avec un petit transport `VersionCheckedStdio`
transmis via l’option `serveStdio`de `transport` . Le transport
répond à toute requête annonçant une version non prise en charge avec `-32022` et les valeurs
`supported` et `requested` , et transmet tout le reste. Supprimez
ce transport lorsqu’une version du SDK vérifiera chaque requête stdio. **NON VÉRIFIÉ:** On ignore si une
version ultérieure du SDK corrige ce problème. Aucun ticket n’a été déposé en amont dans le cadre de ce
cours.

## Étape 6 : Exécuter l’exercice avec un pair ancien

La [solution TypeScript pour les pairs anciens](../solution/typescript/README.md) exécute
`@modelcontextprotocol/client` 2.4.0 face aux mêmes pairs Python figés que
la solution Python et enregistre chaque message sur le réseau. Utilisez Node.js
26.14.0 et Python 3.10 ou une version ultérieure. Depuis
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Attendez-vous à obtenir `tests 30` et `pass 30`. Les tests confirment le tableau des modes de l’étape 3 :
`'auto'` reste moderne face à un pair 2026-07-28, revient à `initialize`
pour chaque réponse de sonde historique, et `{ pin: '2026-07-28' }` rejette avec
`EraNegotiationFailed` avant `initialize`. Ils ont également révélé les détails suivants,
que les points de l’étape 3 n’explicitent pas :

- **La sonde du processus frère masque l’ère dans votre propre trace.** Avec
  `StdioClientTransport`, la trace de la session ne contient aucun `server/discover`, elle
  ne peut donc pas non plus prouver `2026-07-28` . Une sous-classe vide de
  `StdioClientTransport` effectue la sonde dans le processus de la session, où vous pouvez
  l’enregistrer.
- **Une réponse 403 peut remonter sous la forme `InsufficientScopeError`.** Une réponse 403 seule produit
  `SdkHttpError(ClientHttpForbidden)`, mais une réponse 403 avec
  `error="insufficient_scope"` et sans fournisseur OAuth produit
  `InsufficientScopeError`, qui n’est pas un `SdkError`. Aucun des deux n’envoie
  `initialize`.
- **Sur stdio, une erreur d’autorisation sur la sonde sélectionne bien une ère.** Si la
  sonde reçoit `-32010`, `'auto'` la traite comme une ancienne version et envoie `initialize`.
  Utilisez le mode pin, ou refusez vous-même le repli, comme le fait la solution
  dans `refusePermissionFallback()`. Cette protection relève des pratiques de ce labo, et non
  d’une règle de spécification.
- **La validation de la sortie nécessite d’abord `listTools()`.** `callTool()` rejette
  le contenu structuré qui enfreint `outputSchema` de l’outil, dans les deux ères, mais
  uniquement si un `listTools()` antérieur a mis le schéma en cache.

Retournez à la [présentation de la leçon](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->