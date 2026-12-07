# Politique de passerelle en TypeScript

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ce portage du [fixture Python](../python/README.md) utilise le SDK TypeScript modulaire
2.4.0 (`@modelcontextprotocol/client` et
`@modelcontextprotocol/server`). Il ne contient que des tests, sans script de
démonstration. Consultez d’abord le [résumé de la leçon](../../README.md).

## Prérequis et configuration

Utilisez Node.js 26.14.0. Dans ce répertoire :

```powershell
npm ci
```

`npm ci` installe les versions exactes dans `package-lock.json`. Les paquets du SDK
sont épinglés à la version 2.4.0. Le laboratoire utilise aussi `jose` pour signer et vérifier les jetons du laboratoire
et `zod` pour les schémas d’entrée des outils.

## Vérification

```powershell
npm test
npm run build
```

Attendez-vous à 27 tests réussis : le résumé affiche `tests 27`, `pass 27` et
`fail 0`. `npm run build`
vérifie les types des sources et des tests en mode strict et écrit `dist/`.

Les tests sont exécutés hors ligne. Seule la passerelle écoute sur un port de bouclage, choisi par
le système d’exploitation. La passerelle appelle le serveur MCP et le stub du fournisseur
au sein du processus ; ce port n’a donc pas de serveur ni d’écouteur de fournisseur distinct.

| Groupe de tests | Critère |
| --- | --- |
| « les en-têtes de routage doivent correspondre au corps » | `Mcp-Method`, `Mcp-Name` et la version du protocole correspondent au corps ; `tools/list` sans `Mcp-Name` est accepté. |
| « Mcp-Param-Region reflète l’argument de région annoté » | Le client SDK reflète `Region` ; les annotations non valides et les divergences entre l’en-tête et le corps sont rejetées. |
| « l’autorisation provient du jeton, jamais des en-têtes » | Les échecs d’émetteur, d’audience et d’expiration (401) sont distincts des échecs de portée (403) ; l’identité provient uniquement du jeton. |
| « autorisation renforcée » | Défi, consentement, union des portées, une nouvelle tentative, refus, tentatives limitées et `iss` RFC 9207. |
| « le contexte de trace W3C traverse le saut MCP » | Même ID de trace, nouveaux ID de span, `tracestate` conservé et baggage sensible supprimé. |
| « une réponse perdue est retentée sans second effet secondaire » | Un nouvel ID de requête avec la même clé d’opération ne crée qu’une seule réservation. |

Le tableau de la leçon [Vérifier le comportement](../../README.md#verify-the-behavior)
associe chaque nom de test à son critère.

## Fichiers

| Fichier | Contenu |
| --- | --- |
| `src/gateway.ts` | La passerelle de politique, `startStack()` et la panne de réponse perdue. |
| `src/mcpParams.ts` | Analyse `x-mcp-header`, encodage `Mcp-Param-*` et validation de l’en-tête et du corps. |
| `src/server.ts` | `McpServer` avec `get_forecast` et `book_slot`, `BookingStore` idempotent et `ProviderStub`. |
| `src/client.ts` | `HostClient` : mise en miroir des en-têtes, autorisation renforcée limitée, contexte de trace et nouvelles tentatives sûres. |
| `src/tokens.ts` | L’émetteur du laboratoire : jetons HS256, hiérarchie des portées, consentement et échange de code avec `iss`. |
| `src/tracing.ts` | Analyse syntaxique du `traceparent` W3C, filtrage du baggage et journal de spans en mémoire. |
| `test/gateway.test.ts` | 27 tests `node:test` exécutés via `tsx`. |

## Différences par rapport au fixture Python

- Le SDK TypeScript 2.4.0 consigne un avertissement pour une annotation `x-mcp-header`
  non valide et enregistre tout de même l’outil. Python lève `InvalidSignature`.
  Ainsi, `src/mcpParams.ts` analyse lui-même les annotations, et la passerelle utilise cette
  analyse.
- Le SDK garde en interne ses vérifications des en-têtes de routage, donc `src/gateway.ts` vérifie
  lui-même `Mcp-Method`, `Mcp-Name` et la version du protocole.
- Seuls les tests Python couvrent la vérification de l’URI `resources/read`, les rejets de `Origin`
  et de GET, ainsi que la démonstration de réservations en double avec une nouvelle clé. La
  passerelle TypeScript rejette aussi les en-têtes `Origin` et les requêtes autres que POST, mais
  aucun test TypeScript n’exerce ces chemins.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->