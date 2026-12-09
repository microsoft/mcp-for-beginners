# Autorisation JWT locale

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un serveur local qui vérifie un jeton pédagogique signé et sa portée.

## Ce que vous apprendrez

Générez un jeton, appelez un outil protégé et explorez une portée rejetée.

## Prérequis

Utilisez Node.js 26.14.0 LTS. Cet exercice local HS256 enseigne la validation des jetons et
les vérifications de portée, pas OAuth en production. Ne l'exposez pas publiquement et ne réutilisez pas ses
jetons pédagogiques.
Consultez d'abord la [leçon sur l'authentification](../../README.md).

## Configuration et exécution

Depuis ce répertoire, installez les dépendances et compilez :

```sh
npm ci
npm run build
```

Générez un secret de signature dans PowerShell, puis un jeton à courte durée de validité :

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Le générateur stocke le jeton dans le fichier ignoré `.env.token` sans
l'afficher ni modifier `.env`. Générer un autre jeton remplace `.env.token`.
Ne partagez pas le jeton et ne validez pas le fichier dans le dépôt. Limitez l'accès au fichier à l'aide des
autorisations de votre système d'exploitation. Le jeton expire au bout d'une heure.
Sur les systèmes POSIX, le générateur définit des autorisations réservées au propriétaire avant l'écriture,
y compris lors du remplacement d'un fichier existant. Sous Windows, configurez vous-même la liste de contrôle d'accès (ACL) du fichier ;
les bits de mode POSIX ne protègent pas les ACL Windows.
Dans un deuxième terminal de ce répertoire, exécutez `npm run client`. Le client lit
ce jeton et épingle `2026-07-28` ;
le serveur vérifie HS256, l'expiration, l'émetteur, l'audience, l'utilisateur et la portée `User.Read`
à chaque requête. Définissez le même `JWT_SECRET` au redémarrage du serveur.

Le serveur écoute sur `127.0.0.1:8000/mcp`, rejette les valeurs Host/Origin non fiables,
et ne gère pas de transports de session. `process-files` reçoit sa liste de fichiers
explicitement au lieu de conserver un état caché par session. Le client
indique `Files processed: 3` : l'exemple compte les noms fournis ; il ne
lit pas ces fichiers. Dans `src/server.ts`, remplacez la portée requise `User.Read`
par `User.Write`, recompilez et redémarrez pour observer un `403`. Rétablissez la portée d'origine
et recompilez une fois terminé.

## Concepts

Un jeton Web JSON (JWT) contient des revendications telles que son émetteur et son audience.
HS256 signe le jeton à l'aide d'un secret partagé ; une portée identifie une autorisation.
Cet exercice local n'est pas un serveur d'autorisation OAuth.

## Dépannage

Si le client ou le script de vérification du jeton signale `Run npm run generate first`,
exécutez `npm run generate` depuis ce répertoire pour créer `.env.token`, puis réessayez.

Si le client reçoit `401`, générez un nouveau jeton avec le même `JWT_SECRET`
que celui utilisé par le serveur en cours d'exécution. Vérifiez que le serveur est démarré si la connexion
est refusée.

## Exécuter les tests de régression

Exécutez `npm test` depuis ce répertoire pour les tests de régression de génération de jetons et de fichiers de jetons.
La suite de validation JavaScript partagée exécute également ces tests.
Le test des autorisations POSIX est ignoré sous Windows et ne valide pas les ACL Windows.

## Vérifiez votre compréhension

Une signature valide suffit-elle à accorder l'accès ? Non. Ce serveur vérifie également
les revendications du jeton et la portée requise.

## Résumé

Le serveur vérifie la signature du jeton, ses revendications et la portée requise.

## Étape suivante

Continuez avec [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->