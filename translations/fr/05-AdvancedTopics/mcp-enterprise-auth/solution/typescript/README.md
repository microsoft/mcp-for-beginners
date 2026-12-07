# Atelier d’authentification d’entreprise : solution TypeScript

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ce portage exécute le contrat principal de l’atelier en processus, avec les mêmes émetteurs locaux,
audiences et ID client que la [solution Python](../python/README.md). Il
ne nécessite pas le SDK MCP, car il porte sur l’émission et la vérification des jetons plutôt que sur un
transport MCP. Chaque exécution génère ses clés de signature ; le dépôt ne contient donc aucune
clé.

## Prérequis

- Node.js 26.14.0
- Aucune ressource cloud, aucun compte ni accès réseau

## Exécution

Depuis ce dossier, exécutez :

```powershell
npm ci
npm run build
npm test
```

Attendez-vous à `tests 13`, `pass 13` et `fail 0`. Pour afficher le résumé de chaque scénario
sans jeton, exécutez `npm start`.

## Ce que les tests démontrent

Chaque test se termine par un audit, dans `src/audit.ts`, qui vérifie chaque jeton
émis ou accepté et échoue si un flux a élargi l’accès. Un flux qui doit
s’arrêter ne renvoie pas non plus de réponse contenant un jeton ni de résultat d’outil.

| Critère | Test |
| --- | --- |
| Trois audiences distinctes dans l’échange ID-JAG, et le serveur MCP rejette un ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Un jeton d’identifiants client n’a pas de sujet utilisateur et ne peut pas appeler un outil délégué par un utilisateur | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Un jeton destiné à une mauvaise audience est rejeté, avec un jeton de contrôle ayant la bonne audience | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Repli sur la délégation utilisateur lorsque EMA n’est pas annoncée | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Échec propre si EMA est requise ou s’il n’y a pas de solution de repli | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Une incompatibilité de `iss` RFC 9207 arrête le client avant toute demande de jeton | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Le refus d’un jeton d’actualisation entraîne une nouvelle autorisation avec les mêmes portées | `handles a declined refresh token by re-authorizing with the same scopes` |
| Aucune demande `offline_access` si l’AS ne la répertorie pas | `doesn't ask for offline_access when the AS doesn't list it` |
| Une actualisation n’ajoute jamais de portées | `never lets a refresh add scopes` |
| URL de métadonnées avec chemin, dans l’ordre SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Les identifiants sont indexés par émetteur | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Délégation utilisateur avec PKCE, `resource` et authentification renforcée | `user delegation steps up to notes:write and acts for Alice` |

Si vous supprimez la comparaison `iss` de `checkAuthorizationResponse` dans
`src/client.ts`, les deux tests RFC 9207 échouent.

## Ce que ce portage ne reprend pas

L’atelier Python couvre également les éléments suivants, absents de ce portage :

- Les fournisseurs d’authentification du SDK MCP Python face aux fixtures
- L’enregistrement CIMD et DCR après le déplacement du serveur, ainsi que DCR `application_type`
- Les tableaux des violations de revendications ID-JAG et de la politique de groupes de l’IdP
- Un test qui envoie des en-têtes `Mcp-Method` ou `Mcp-Name` incompatibles. Le
  serveur de ressources les vérifie, mais aucun test de ce portage n’envoie de valeurs incompatibles.
- Les vérifications de cohérence entre la transcription et le README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->