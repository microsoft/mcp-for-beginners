# Exercice sur les pairs anciens en TypeScript

> Cette leçon cible [la spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voici la version TypeScript de l'exercice de la leçon sur les pairs anciens et modernes.
Vous connectez le client TypeScript officiel aux mêmes pairs figés que ceux utilisés par la
[solution Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), puis vous prouvez à partir des échanges sur le réseau quelle révision du protocole
a été utilisée. Les tests montrent quand le SDK 2.4.0 revient à 2025-11-25, quand
il refuse et comment faire échouer une rétrogradation silencieuse.

Lisez d'abord la [leçon](../../README.md) et la
[fiche de migration TypeScript](../../cards/typescript.md). Elles expliquent les
règles vérifiées par cette suite.

## Ce dont vous avez besoin

- Node.js 26.14.0.
- Python 3.10 ou ultérieur sur votre `PATH` comme `python`. Les pairs utilisent uniquement la
  bibliothèque standard Python, vous n'avez donc rien à installer pour eux. Si votre
  interpréteur s'appelle `python3`, définissez `PYTHON=python3` avant d'exécuter les
  tests.

Le client est `@modelcontextprotocol/client`, verrouillé à la version 2.4.0. TypeScript est
verrouillé à la version 6.0.3 et `@types/node` à la version 26.0.0. La surcharge `cross-spawn` verrouille
le commit de la version amont 7.1.1 `f408280b07671b1c24d22c7282259016da80403a`,
selon la même convention de dépôt que celle utilisée par la [solution du noyau sans état](../../../17-stateless-core/solution/typescript/README.md).
npm vérifie l'intégrité de l'archive du fichier de verrouillage.

## Exécuter les tests

Depuis ce dossier :

```powershell
npm ci
npm run build
npm test
```

Attendez-vous à `tests 30`, `pass 30` et `fail 0` en moins de 15 secondes. Chaque test
démarre son propre processus pair et l'arrête à la fin du test.

## Fonctionnement de la suite

Les tests n'incluent pas de serveur MCP. Ils démarrent les pairs Python depuis
`../python` avec `python <peer>.py` :

| Pair | Description |
| --- | --- |
| `auth_error_peer.py` | Un serveur stdio strict au 2026-07-28. `get_forecast` nécessite `WEATHER_TOKEN=let-me-in`, sinon il renvoie `-32010`. Il répond à `initialize` avec `-32022`. |
| `legacy_peer.py` | Un serveur stdio figé au 2025-11-25. `--discover-error` détermine sa réponse à `server/discover`. |
| `broken_peer.py` | Un pair inactif qui ne répond pas ou écrit des données incorrectes. |
| `http_peer.py` | Un serveur HTTP Streamable figé au 2025-11-25 qui répond à `server/discover` par 400, 401 ou 403. |

Les aides dans `src` effectuent le travail du labo :

- `trace.ts` enregistre chaque message JSON-RPC, sur stdio (`recordTransport`) ou
  HTTP (`recordingFetch`). `proveRevision()` détermine à partir de la seule trace
  quelle révision a été utilisée. `requireModern()` lève `SilentDowngradeError` sauf si
  la trace montre un `server/discover` réussi et que chaque requête ultérieure
  contenait `2026-07-28` dans `_meta`. Utilisez-le comme garde-fou CI.
- `peers.ts` démarre les pairs. `InPlaceStdioClientTransport` est une sous-classe
  vide de `StdioClientTransport`. Le SDK 2.4.0 exécute la sonde stdio dans un
  processus frère de courte durée uniquement pour la classe de base ; la sous-classe maintient
  la sonde dans le processus de la session, où la trace peut la voir.
- `outcomes.ts` signale `unsupported` lorsque le pair n'annonce pas une
  capacité ou ne répertorie pas un outil, sans envoyer la requête. Il signale
  `failed` lorsqu'une requête a été envoyée et a échoué.
- `policy.ts` contient la règle d'autorisation du labo, décrite dans
  [Comportement observé du SDK](#observed-sdk-behavior).

## Ce que prouve chaque test

Les noms des tests sont affichés sous la forme `suite > test`.

| Test | Ce qu'il prouve | Règle |
| --- | --- | --- |
| un pair 2026-07-28 en mode automatique > détecte 2026-07-28, n'envoie jamais initialize et obtient un contenu structuré conforme au schéma | `mode: 'auto'` donne `getProtocolEra() === 'modern'` et `2026-07-28`. La trace est `server/discover`, `tools/list`, `tools/call`, chaque requête contient `2026-07-28` dans `_meta`, et `requireModern()` réussit. | stdio : un client compatible avec les deux époques « **DEVRAIT** sonder avec `server/discover` avant d'envoyer toute autre requête » ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| un pair 2026-07-28 en mode automatique > sonde dans un processus frère avec StdioClientTransport de base, de sorte que la trace de session ne peut pas prouver l'époque | Avec le `StdioClientTransport` de base, la trace de session commence par `tools/list`, donc `proveRevision()` indique `unproven` et `requireModern()` lève une exception, même si `getProtocolEra()` indique `modern`. | Pratique : prouver l'époque à partir d'un échange enregistré |
| un pair 2025-11-25 en mode automatique > revient à initialize lorsque server/discover renvoie method-not-found, invalid-params, une erreur définie par l'implémentation ou un résultat vide (4 tests) | `-32601`, `-32602`, `-32000` et un résultat vide reviennent tous à `initialize` à `2025-11-25`. L'appel fonctionne toujours et `requireModern()` lève une exception. | stdio : « Le mécanisme de repli **NE DOIT PAS** dépendre d'un seul code d'erreur précis » |
| un pair 2025-11-25 en mode automatique > montre initialize, mais pas la sonde, lorsque StdioClientTransport de base sonde dans un processus frère | Avec la sonde dans le processus frère, la trace de session montre `initialize` et `notifications/initialized`, mais aucun `server/discover`. | Pratique, comme ci-dessus |
| une rétrogradation silencieuse échoue > le mode épinglé refuse un pair 2025-11-25 avant initialize | `{ pin: '2026-07-28' }` rejette avec le code `SdkError` `EraNegotiationFailed`. Seul `server/discover` a été envoyé. | [Gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix), client moderne face à un serveur ancien : « Sur stdio, les clients **DEVRAIENT** envoyer `server/discover` en premier pour échouer de manière déterministe » |
| une rétrogradation silencieuse échoue > le mode épinglé avec une sonde dans un processus frère ne démarre jamais le processus propre à la session | Avec la sonde dans le processus frère, le mode épinglé échoue avant que le processus de session n'envoie quoi que ce soit. | Gestion des versions, comme ci-dessus |
| une rétrogradation silencieuse échoue > le mode par défaut utilise 2025-11-25 sans sonde, et la garde de trace le détecte | Le mode par défaut (`'legacy'`) envoie d'abord `initialize`, se connecte avec `2025-11-25` et l'appel fonctionne. Seul `requireModern()` le détecte. | Pratique : la garde de trace du labo |
| une rétrogradation silencieuse échoue > le mode par défaut échoue bruyamment face à un pair qui ne prend en charge que 2026-07-28 | Le pair strict refuse `initialize` avec `UnsupportedProtocolVersionError` (`-32022`) et `supported: ['2026-07-28']`, donc `connect()` rejette. | [Gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix) : un client ancien face à un serveur moderne échoue, et le code d'erreur est défini par l'implémentation. Un serveur moderne uniquement « **DEVRAIT** nommer les versions du protocole qu'il prend en charge dans toute erreur qu'il renvoie à une requête `initialize` » |
| un pair qui ne répond jamais à la sonde > est considéré comme ancien sur stdio après le délai de sonde de 500 ms en mode automatique | Aucune réponse dans le délai `probe.timeoutMs` entraîne un repli vers `initialize`. | stdio : « ne répond pas dans un délai raisonnable : le serveur est ancien » |
| un pair qui ne répond jamais à la sonde > échoue en mode épinglé au lieu de revenir à une version antérieure | Le même silence entraîne un rejet avec `EraNegotiationFailed` en mode épinglé. | Gestion des versions, comme ci-dessus : échouer de manière déterministe |
| un pair qui ne répond jamais à la sonde > échoue dans le délai imparti lorsque le pair est inactif (silencieux, données incorrectes) | Un pair inactif entraîne un rejet avec le code `SdkError` `RequestTimeout` avant l'expiration des délais de sonde et de requête. La trace reste `unproven`. | Pratique : limiter la durée de chaque attente |
| l'authentification ne détermine jamais une époque sur HTTP Streamable > un 401 sur la sonde rejette connect() et n'envoie jamais initialize | Un 401 entraîne un rejet avec le code `SdkHttpError` `ClientHttpAuthentication`, statut 401. Le seul échange HTTP est la sonde. | Pratique : les 401 et 403 relèvent de l'[autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), pas de la gestion des versions |
| l'authentification ne détermine jamais une époque sur HTTP Streamable > un 403 avec insufficient_scope est propagé comme InsufficientScopeError et n'envoie jamais initialize | Un 403 avec `WWW-Authenticate: Bearer error="insufficient_scope"` entraîne un rejet avec `InsufficientScopeError`, qui n'est pas un `SdkError`. Aucun `initialize`. | Comme ci-dessus |
| l'authentification ne détermine jamais une époque sur HTTP Streamable > un 403 sans en-tête particulier sur la sonde entraîne un rejet avec ClientHttpForbidden | Un 403 sans cet en-tête entraîne un rejet avec le code `SdkHttpError` `ClientHttpForbidden`. Le test répond à la sonde avec un stub `fetch` local. | Comme ci-dessus |
| une panne n'est pas une preuve d'époque sur HTTP Streamable > un 500 sur la sonde entraîne un rejet avec EraNegotiationFailed | Un 500 entraîne un rejet avec le code `SdkHttpError` `EraNegotiationFailed`, statut 500. Utilise un stub. | Pratique : une panne n'est pas une preuve d'époque |
| une panne n'est pas une preuve d'époque sur HTTP Streamable > l'absence de réponse dans le délai de la sonde entraîne un rejet avec RequestTimeout | Une sonde bloquée entraîne un rejet avec le code `SdkError` `RequestTimeout` sur HTTP. Il n'y a pas de repli. Utilise un stub. | Comme ci-dessus |
| un 400 vide sur la sonde > revient à 2025-11-25 en mode automatique | Un 400 vide entraîne un repli vers `initialize`, puis `tools/list` et `tools/call` fonctionnent. | HTTP Streamable : sur un 400, le client « **DEVRAIT** examiner le corps de la réponse » ; un corps vide signifie « revenir à `initialize` » ([HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| un 400 vide sur la sonde > échoue en mode épinglé au lieu de revenir à une version antérieure | Le même 400 entraîne un rejet avec `EraNegotiationFailed` en mode épinglé. | Comme ci-dessus |
| non pris en charge ne signifie pas échec > signale une capacité manquante et un outil manquant comme non pris en charge sans les envoyer | `resources` et `get_alerts` sont `unsupported`. Ni `resources/list` ni `tools/call` n'est envoyé. | Pratique : les cas non pris en charge et les échecs nécessitent des correctifs différents |
| une erreur d'autorisation est un échec, jamais une rétrogradation > un tools/call refusé est en échec et la session reste en 2026-07-28 | `-32010` sur `tools/call` est `failed`, l'époque reste `modern` et aucun `initialize` n'est envoyé. Avec le jeton, l'appel est `ok`. | Pratique : corriger les identifiants, ne jamais rétrograder |
| une erreur d'autorisation est un échec, jamais une rétrogradation > le mode automatique du SDK 2.4.0 interprète une sonde stdio refusée comme un serveur ancien et envoie initialize | Avec `--guard-discover`, la sonde reçoit `-32010` et `'auto'` envoie tout de même `initialize`. Enregistre le comportement du SDK. | stdio, à la lettre : « toute autre erreur ... le serveur est ancien » |
| une erreur d'autorisation est un échec, jamais une rétrogradation > la garde du labo interrompt une sonde stdio refusée avant initialize | `refusePermissionFallback()` rejette `connect()` avec `PermissionDeniedError` avant l'envoi de `initialize`. | Pratique : l'écart délibéré du labo par rapport au texte |
| une erreur d'autorisation est un échec, jamais une rétrogradation > le mode épinglé interrompt également une sonde stdio refusée avant initialize | Le mode épinglé rejette avec `EraNegotiationFailed` et seul `server/discover` a été envoyé. | Gestion des versions, comme ci-dessus : échouer de manière déterministe |
| le contenu structuré qui ne respecte pas le schéma de sortie > est rejeté par le client et signalé comme ayant échoué (moderne, ancien) | Avec `--bad-output`, `callTool()` déclenche `ProtocolError` `-32602` « Le contenu structuré ne respecte pas le schéma de sortie de l’outil », dans les deux versions. Le contenu incorrect est transmis, donc l’outil a bien été exécuté. | [Outils](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema) : « Les serveurs **DOIVENT** fournir des résultats structurés conformes à ce schéma » et « Les clients **DEVRAIENT** valider les résultats structurés par rapport à ce schéma » |
| le contenu structuré qui ne respecte pas le schéma de sortie > n’est pas vérifié par le SDK 2.4.0 lorsque callTool() est exécuté avant listTools() | En l’absence d’un `listTools()` préalable, `callTool()` renvoie le contenu incorrect sans erreur. Ce comportement du SDK est consigné. | Idem ci-dessus |

## Comportement observé du SDK

Ces résultats proviennent des tests exécutés le 2026-12-05 avec le SDK 2.4.0, Node.js 26.14.0
et Python 3.13.14 sous Windows.

- **La sonde stdio s’exécute dans un processus frère.** Le
  `StdioClientTransport` lance la sonde dans un deuxième processus de courte durée, de sorte que la trace de
  votre session ne montre jamais `server/discover`. Utilisez une sous-classe, comme
  `InPlaceStdioClientTransport`, si vous avez besoin que la sonde apparaisse dans la même trace.
- **L’authentification sur HTTP ne sélectionne jamais une version.** Un 401 renvoie
  `SdkHttpError(ClientHttpAuthentication)` et un 403 sans autre information renvoie
  `SdkHttpError(ClientHttpForbidden)`. Un 403 avec
  `error="insufficient_scope"` renvoie plutôt `InsufficientScopeError` : le
  mécanisme de montée en privilèges de portée du transport déclenche cette erreur si vous n’avez pas configuré de fournisseur
  OAuth, et l’erreur parvient à `connect()` sans modification. Interceptez les deux si
  vous gérez les 403. Le SDK Python 2.3.0 utilise une solution de repli en cas de 401 sans autre information ; le SDK TypeScript
  2.4.0 ne le fait pas.
- **Une erreur d’autorisation sur la sonde stdio sélectionne une version.** `'auto'`
  traite `-32010` comme toute autre erreur non reconnue et envoie `initialize`.
  Cela respecte à la lettre la règle stdio, mais masque le véritable problème.
  Utilisez le mode de version fixe ou un garde-fou comme `refusePermissionFallback()`.
- **La validation de la sortie nécessite un cache préchauffé.** `callTool()` vérifie
  `structuredContent` par rapport à `outputSchema` mis en cache lors d’un précédent
  `listTools()`, dans les deux versions. Sans cet appel, la validation n’est pas effectuée. C’est
  pourquoi `tryTool()` commence par lister les outils.
- **Un pair stdio inactif aboutit à `initialize`.** L’absence de réponse à la sonde stdio
  signifie qu’il s’agit de l’ancienne version, donc `'auto'` envoie `initialize`, puis expire après un délai d’attente avec
  `RequestTimeout`. Passez `{ timeout }` à `connect()` pour limiter ce délai d’attente.

## Non couvert

**NON VÉRIFIÉ :**

- **Linux et macOS.** La suite n’a été exécutée que sous Windows. L’exemple de CI l’exécute sous
  Linux, mais aucun lancement de CI ne l’a encore exécutée.
- **La nouvelle tentative corrective `-32022`.** La suite Python vérifie qu’un client
  effectue une nouvelle tentative unique avec une version commune après `-32022`. Ce portage ne le fait pas, car
  il nécessiterait un client qui propose d’abord une version inconnue. L’option
  `supportedProtocolVersions` du SDK pourrait le permettre, mais cela n’a pas été testé.
- **`-32020` et `-32021` sur la sonde.** Aucun pair figé ne les envoie, donc
  leur traitement par le SDK n’a pas été testé.
- **`npm ci` public.** Le fichier de verrouillage indique le proxy npm interne utilisé par les
  autres fichiers de verrouillage versionnés. `npm ci` depuis le registre public n’a pas été
  exécuté.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->