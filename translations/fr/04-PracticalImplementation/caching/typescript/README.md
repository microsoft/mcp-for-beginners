# Mettre un catalogue en cache en TypeScript

> Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cette adaptation de la [leçon sur la mise en cache](../README.md) sert le même catalogue avec
le SDK TypeScript. Ses tests comptent les requêtes qui atteignent le serveur dans chaque
scénario du
[tableau du nombre de récupérations](../README.md#count-the-requests-that-reach-the-server),
alors terminez d'abord la leçon Python.

## Prérequis et configuration

Utilisez Node.js 26.14.0. Dans ce répertoire :

```powershell
npm ci
npm run build
```

Les packages client, serveur et core modulaires sont verrouillés à la version 2.4.0, Zod à la version
4.6.7, `@types/node` à la version 26.0.0 et TypeScript à la version 6.0.3.

La surcharge `cross-spawn` verrouille le commit de la version amont 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, conformément à la convention du dépôt
pour la dépendance corrigée de lancement de processus sous Windows. npm vérifie
l'intégrité de l'archive du fichier de verrouillage ; aucun contournement TLS n'est nécessaire.

## Exécution

```powershell
npm run client
```

Le client démarre le serveur sur stdio et affiche ce que chaque lecture a renvoyé.
Comme dans la leçon Python, un numéro de réponse répété signifie que le client a servi
cette lecture depuis son cache :

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

La sortie réelle est indentée sur plusieurs lignes. Chaque lecture de rapport nécessite deux
requêtes : un échange `input_required`, puis une nouvelle tentative qui transporte la réponse.
Aucune des deux n'est mise en cache, les numéros sautent donc.

`npm start` sert le même catalogue sur stdio pour n'importe quel client MCP.

## Comprendre les fichiers

| Fichier | Fonction |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Le serveur du catalogue, un `RequestLog` de chaque requête qui l'atteint, et un point de terminaison HTTP Streamable en processus derrière des jetons bearer de test. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` pour un contexte d'autorisation, `createCatalogClient()` et `readWithInput()` pour les échanges MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) et [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | La démonstration stdio ci-dessus. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Un test par scénario de nombre de récupérations. |

Le serveur utilise le `Server` de bas niveau, car le catalogue contrôle lui-même ses
pages. Il définit l'indication de liste à l'échelle du serveur avec `cacheHints` et renvoie
`ttlMs` et `cacheScope` à chaque lecture, comme le serveur Python.

`createCatalogClient()` verrouille `2026-07-28`, transmet `cachePartition` et un
`responseCacheStore` partagé facultatif, et désactive le traitement automatique des échanges MRTR.
La section suivante explique pourquoi.

## Comment le client TypeScript met en cache

Le client TypeScript met en cache par défaut, avec un stockage en mémoire privé par
client. Il diffère du client Python d'une manière que les tests rendent visible :

| Comportement | Python `mcp` 2.3.0 | Client TypeScript 2.4.0 |
| --- | --- | --- |
| Liste sans curseur | Met en cache uniquement la première page. | Parcourt toutes les pages et met en cache un agrégat sous les indications de la première page. Une liste sans cache envoie deux requêtes ici. |
| Liste avec curseur, y compris `""` | Atteint toujours le serveur. Une erreur `-32602` invalide la première page mise en cache. | Atteint toujours le serveur. Une erreur `-32602` n'invalide rien, le labo transmet donc `cacheMode: 'refresh'` pour recommencer. |
| Partition privée | `CacheConfig(partition=...)` | L'option `cachePartition`. |
| Horloge | `CacheConfig(clock=...)` | `Date.now`, lue lors de la construction du client. Les tests simulent d'abord `Date`. |
| Modification de liste ou mise à jour de ressource sur un flux `subscriptions/listen` | Le SDK invalide automatiquement l'entrée. | Le SDK invalide automatiquement l'entrée. |
| Résultat obtenu via `input_required`, ou nouvelle tentative avec données préremplies | Jamais mis en cache. | `readResource()` met en cache le résultat final d'un échange traité automatiquement, indexé par URI uniquement, et sert cette entrée lors d'une nouvelle tentative ultérieure avec données préremplies. |

La spécification indique que les résultats d'une nouvelle tentative qui transporte `inputResponses` ou
`requestState` **NE DOIVENT PAS** être mis en cache. Elle indique aussi que les clients **NE DOIVENT PAS** servir
une réponse mise en cache pour une requête dont la méthode ou les paramètres diffèrent de ceux de la
requête qui l'a produite. La dernière ligne enfreint ces deux règles. Le test sentinelle
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` le prouve : une nouvelle tentative `json` avec données préremplies reçoit le rapport `csv` mis en cache.

Le client du labo définit donc `inputRequired: { autoFulfill: false }`. Ensuite,
`readResource()` rejette un résultat `input_required` avec
`UNSUPPORTED_RESULT_TYPE`, et `readWithInput()` fait passer chaque échange par
`client.request()`, qui ne lit ni n'écrit dans le cache des réponses. Si le
test sentinelle commence à échouer après une mise à niveau du SDK, consultez les notes de version avant
de supprimer cette protection.

La spécification décrit chaque page comme une réponse pouvant être mise en cache indépendamment.
L'agrégat relève du choix de conception du SDK ; il reste sûr ici car le
serveur applique un seul `cacheScope` à chaque page, comme l'exige
la spécification.

## Vérification

```powershell
npm test
```

Attendez-vous à `pass 8` et `fail 0`. Les tests exécutent le serveur en processus sur
HTTP Streamable avec un `fetch` personnalisé, donc rien n'écoute sur un port. Les jetons de test
`Bearer local-alice` et `Bearer local-bob` remplacent des identifiants validés ; ce n'est
pas une authentification réelle.

Pour vérifier votre pratique, faites en sorte que `cachePartition()` renvoie une constante et relancez les
tests. Le test de changement d'appelant échoue, car Bob reçoit le profil d'Alice
mis en cache :

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Restaurez le hachage avant de continuer.

## Provenance des sources

- `@modelcontextprotocol/client@2.4.0` : `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` et
  `ClientResponseCache` dans le bundle `dist` publié.
- `@modelcontextprotocol/server@2.4.0` : `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` et `acceptedContent()`.
- [Spécification de mise en cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  et [spécification de pagination](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->