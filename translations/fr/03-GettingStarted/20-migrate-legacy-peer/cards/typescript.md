# Fiche de migration TypeScript

> Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez cette fiche pour migrer un serveur et un client MCP TypeScript de la version v1
`@modelcontextprotocol/sdk` du package (et antérieures) vers la version v2.4.0 des
packages modulaires (2026-07-28). Chaque nom d’API ici a été vérifié par rapport au
[tag v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
du code source du SDK.

> [!IMPORTANT]
> L’étape 5 a été exécutée avec Node.js 26.14.0 et Python 3.13.14 (2026-12-04). Les
> autres extraits n’ont pas été exécutés séparément. Leurs noms d’API et les comportements cités
> proviennent du code source marqué et de la documentation liés dans chaque section.

Les deux guides officiels sont les suivants :

- [Mise à niveau de v1.x vers v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  le changement de packages.
- [Prise en charge de la révision du 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  le changement de protocole. Sauf indication contraire, les numéros de ligne ci-dessous se rapportent à ce fichier.

## Étape 1 : abandonner le monolithe v1

La v1 regroupait tout dans `@modelcontextprotocol/sdk`. La v2 répartit les éléments :

| Package | Version | Contenu importé depuis ce package |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio se trouve dans le sous-chemin `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio se trouve dans le sous-chemin `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` constantes. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. L’adaptateur Node a sa propre séquence de versions. |

Exécutez le codemod à la racine du package, et non dans `./src`, car il réécrit également
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Le codemod prend en charge la plupart des renommages. Voici ceux que vous remarquerez :

- **Les imports Stdio passent à un sous-chemin**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` devient
  `@modelcontextprotocol/client/stdio`.
- **La fonction variadique `server.tool()` est supprimée**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Utilisez `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` est désormais `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Les erreurs locales sont des `SdkError`, et les erreurs HTTP sont des
  `SdkHttpError` avec un `.status`.

## Étape 2 : la mise à niveau seule utilise toujours la version 2025-11-25

Le déplacement des packages ne change pas le protocole. Le guide de mise à niveau le précise à l’étape 7
(`SKILL.md` L38-44): un serveur qui appelle encore
`server.connect(new StdioServerTransport())` ne sert que les clients de l’ère 2025, et
« un client configuré pour 2026-07-28 ne peut pas s’y connecter ». Côté client,
« Par défaut, `Client.connect()` effectue la même négociation `initialize` de poignée de main
que la v1.x, octet pour octet » (L43-44).

Ainsi, un client par défaut construit manuellement reste un client hérité :

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Étape 3 : activer la version sur le client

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

`VersionNegotiationMode` est à `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
et `getNegotiatedProtocolVersion()` se trouvent aux lignes `client.ts` L1397 et L1386.

| `mode` | Comportement face à un pair qui ne prend en charge que 2025 |
| --- | --- |
| absent ou `'legacy'` (par défaut) | Aucune vérification préalable. `initialize`, comme dans la v1. |
| `'auto'` | Vérifie au préalable `server/discover`, puis revient à `initialize`. `getProtocolEra()` renvoie `'legacy'`. |
| `{ pin: '2026-07-28' }` | Aucun retour en arrière. `connect()` rejette avec `SdkError(EraNegotiationFailed)` (L57-58 ; « aucun retour en arrière en mode épinglé » à la ligne `versionNegotiation.ts` L528-530). |

La ligne du mode épinglé correspond à la règle de ce labo : « échec de la rétrogradation silencieuse », intégrée au SDK.

### Ce que `'auto'` considère comme un indice de génération

La politique de vérification préalable du guide (L68-89) correspond aux règles de compatibilité descendante de la spécification pour
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
et
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, et elle est plus stricte que le SDK Python 2.3.0 en matière d’authentification :

- **L’authentification ne détermine jamais la génération.** « Une réponse HTTP `401` ou `403` qui rejette la vérification préalable n’est
  jamais un indice de génération ». `connect()` rejette avec un `SdkHttpError` dont le code est
  `ClientHttpAuthentication` ou `ClientHttpForbidden`, et ne revient pas en arrière
  (L75-82). Dans le code source, la vérification préalable la classe comme `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Une erreur 5xx n’est pas non plus un indice de génération.** Elle rejette avec
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Les délais d’attente dépendent du transport.** Sur stdio, l’absence de réponse dans le délai de `timeoutMs`
  signifie qu’il s’agit d’un client hérité, et le client revient donc en arrière. Sur HTTP, il rejette avec
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` se trouve à
  `versionNegotiation.ts` L53.
- **La vérification préalable Stdio s’exécute dans un processus frère.** Sur `StdioClientTransport`, le
  SDK effectue la vérification préalable depuis un second processus de courte durée. Le processus propre à votre session
  ne voit jamais `server/discover` (L91-98). Le motif indiqué dans le guide : les serveurs rmcp se terminent
  à la réception de toute requête arrivant avant `initialize`. Par conséquent, un enregistrement du protocole TypeScript
  d’un retour en arrière ne montrera pas la vérification préalable comme le fait la trace Python de ce labo
  . Enregistrez le processus frère ou consultez `getProtocolEra()`.

Le guide indique également qui ne devrait pas utiliser par défaut `'auto'`: les CLI qui créent un processus à chaque invocation
et les outils de débogage, car la vérification préalable modifie les transcriptions enregistrées (L118-123).

## Étape 4 : servir les deux générations côté serveur

Un serveur construit sur `McpServer` ne change pas. C’est son point d’entrée qui change.

**Stdio.** Remplacez `await server.connect(new StdioServerTransport())` par
`serveStdio(() => buildServer())` depuis `@modelcontextprotocol/server/stdio`
(L197-213). Passez `{ legacy: 'reject' }` pour refuser les ouvertures de l’ère 2025. L’option
est déclarée comme `legacy?: 'serve' | 'reject'` à la ligne
`packages/server/src/server/serveStdio.ts` L98, et `serveStdio` se trouve à la ligne L375.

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

**HTTP.** Utilisez `createMcpHandler(factory)` depuis `@modelcontextprotocol/server`
(L138-155 ; `createMcpHandler.ts` L682). Par défaut, il `legacy: 'stateless'`
sert les requêtes de l’ère 2025 sans session et `'reject'` les refuse
(`createMcpHandler.ts` L168). Sous Node, enveloppez-le une seule fois avec `toNodeHandler(handler)`
depuis `@modelcontextprotocol/node` (L176 ; `packages/middleware/node/src/toNodeHandler.ts`
L129). Si vous avez un serveur HTTP v1 avec sessions, acheminez le trafic 2025 vers lui en plaçant
`isLegacyRequest(request)` devant un gestionnaire `{ legacy: 'reject' }` de requêtes
(L157-174).

L’exemple du SDK lui-même
[de prise en charge des deux générations](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
montre les deux : `serveStdio(buildServer)` (`server.ts` L47) et
`createMcpHandler(buildServer)` (`server.ts` L50), avec un client qui se connecte
une fois avec `mode: 'legacy'` et une fois avec `mode: 'auto'` (`client.ts` L24-43).

## Étape 5 : exécuter la transcription partagée

La solution TypeScript de la leçon sur le cœur sans état [de la leçon sur le cœur sans état](../../17-stateless-core/solution/typescript/README.md)
utilise déjà `serveStdio(..., { legacy: 'reject' })` et
`createMcpHandler(..., { legacy: 'reject' })` avec les packages verrouillés à la version 2.4.0
et l’adaptateur Node à la version 2.1.2. Utilisez Node.js 26.14.0 et Python 3.13.17. Depuis
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Attendez-vous à ce que `Ran 1 test` et `OK`. `npm test` exécute cette transcription après le
propre à la leçon `test_protocol.py`, et que l’exécution CI d’exemple utilise `npm test`. Le test
rejoue la transcription partagée du
[protocole](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), la même que celle
rejouée dans toutes les autres langues.

### Problème connu : le contrôle Stdio du SDK 2.4.0 ne vérifie la version qu’à l’ouverture

La spécification stipule que si un serveur n’implémente pas la version demandée, il
**DOIT** répondre avec `UnsupportedProtocolVersionError`, et que « le serveur
accepte ou rejette chaque requête indépendamment »
([Négociation de version du protocole](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

Dans le SDK 2.4.0, `serveStdio` ne classe que les messages d’ouverture. Après la
première requête moderne qui n’est pas `server/discover`, la connexion est épinglée
et les requêtes suivantes sont transmises directement au serveur sans vérification de version. L’étape
de la transcription `unsupported-version` a détecté ce problème : après `tools/list` à la ligne
`2026-07-28`, un `tools/list` qui affirmait `1900-01-01` a renvoyé un résultat au lieu
de `-32022`. Le gestionnaire HTTP n’est pas concerné, car il vérifie chaque requête.

Le serveur de la leçon contourne ce problème avec un petit `VersionCheckedStdio`
transport, transmis via l’option `serveStdio`de `transport` . Le transport
répond à toute requête qui revendique une version non prise en charge avec `-32022` et les valeurs
`supported` et `requested` , et transmet toutes les autres. Supprimez-le
dès qu’une version du SDK vérifie chaque requête Stdio. **NON VÉRIFIÉ:** si une
version ultérieure du SDK corrige ce problème. Aucun problème n’a été signalé en amont dans le cadre de ce
cours.

## Étape 6 : exécuter l’exercice avec un ancien pair

La solution TypeScript pour l’ancien pair [de la leçon](../solution/typescript/README.md) exécute la version
`@modelcontextprotocol/client` 2.4.0 avec les mêmes pairs Python figés que
la solution Python, et enregistre chaque message échangé sur le protocole. Utilisez Node.js
26.14.0 et Python 3.10 ou une version ultérieure. Depuis
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Attendez-vous à ce que `tests 30` et `pass 30`. Les tests confirment le tableau des modes de l’étape 3 :
`'auto'` reste en mode moderne face à un pair 2026-07-28, revient à `initialize`
pour chaque réponse héritée à la vérification préalable, et `{ pin: '2026-07-28' }` rejette avec
`EraNegotiationFailed` avant `initialize`. Ils ont également mis en évidence les détails suivants,
qui ne sont pas précisés dans les puces de l’étape 3 :

- **La vérification préalable dans le processus frère masque la génération dans votre propre trace.** Avec
  `StdioClientTransport`, la trace de la session ne contient aucun `server/discover`, elle
  ne peut donc pas prouver `2026-07-28` non plus. Une sous-classe vide de
  `StdioClientTransport` effectue la vérification préalable dans le processus de la session, où vous pouvez
  l’enregistrer.
- **Une erreur 403 peut être renvoyée sous la forme de `InsufficientScopeError`.** Un 403 brut renvoie
  `SdkHttpError(ClientHttpForbidden)`, mais un 403 avec
  `error="insufficient_scope"` et sans fournisseur OAuth renvoie
  `InsufficientScopeError`, ce qui n’est pas une `SdkError`. Aucun des deux n’envoie
  `initialize`.
- **Sur stdio, une erreur d’autorisation lors de la sonde sélectionne bien une génération.** Si la
  sonde reçoit `-32010`, `'auto'` la traite comme héritée et envoie `initialize`.
  Utilisez le mode d’épinglage, ou refusez vous-même le repli, comme la solution, dont le
  `refusePermissionFallback()` fait de même. Cette protection relève de la pratique de ce labo, pas
  d’une règle de spécification.
- **La validation de la sortie nécessite `listTools()` en premier.** `callTool()` rejette
  le contenu structuré qui enfreint les exigences de l’outil concernant `outputSchema`, dans les deux générations, mais
  uniquement lorsqu’un élément antérieur a `listTools()` mis le schéma en cache.

Retour à l’ [aperçu de la leçon](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->