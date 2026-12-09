# Authentification locale par jeton porteur

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un serveur local protégé par un identifiant d’authentification porteur.

## Ce que vous allez apprendre

Envoyez un jeton pédagogique avec une requête et observez le rejet d’un jeton invalide.

## Prérequis

Utilisez Node.js 26.14.0 LTS. Il s’agit d’un identifiant pédagogique local, et non d’un serveur
d’autorisation OAuth ou d’une conception d’authentification destinée à la production. Les déploiements distants
nécessitent HTTPS et le flux d’autorisation de la spécification.
Consultez d’abord la [leçon sur l’authentification](../../../README.md).

## Configurer et exécuter

Depuis ce répertoire, installez les dépendances et compilez l’exemple :

```sh
npm ci
npm run build
```

Dans PowerShell, générez un jeton pédagogique aléatoire et démarrez le serveur :

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Copiez le jeton affiché et gardez-le privé ; ne le validez pas dans le dépôt et ne partagez pas la sortie du terminal.
Dans un deuxième terminal PowerShell ouvert dans ce répertoire, définissez
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` et exécutez
`npm run client`.
Le client épinglé découvre le serveur et appelle `get-current-time`.
La sortie répertorie cet outil et inclut l’heure UTC actuelle ; celle-ci varie.
Le serveur se lie uniquement à `127.0.0.1:8000`, vérifie Host et Origin, et valide
l’identifiant d’authentification porteur à chaque requête. Il ne crée pas de session MCP.

Modifiez la valeur d’environnement du client pour vérifier `401 Unauthorized`. Les identifiants
manquants et ceux qui ne commencent pas par le préfixe `Bearer` sont également rejetés.

## Concepts

Un identifiant d’authentification porteur accorde l’accès à toute personne qui le présente. Gardez-le privé.
Cet exemple compare un jeton local ; il n’émet ni ne valide de jetons OAuth.

## Dépannage

Si le client ne parvient pas à se connecter, vérifiez que le serveur est toujours en cours d’exécution, que les deux
terminaux utilisent le même jeton et que le port 8000 n’est pas occupé par un autre processus.

## Vérifiez votre compréhension

Le jeton pédagogique est-il une implémentation OAuth de production ? Non. Cet exemple
utilise un identifiant d’authentification porteur local et n’implémente pas de serveur d’autorisation.

## Résumé

Le client envoie un jeton pédagogique local au serveur avec chaque requête.

## Étape suivante

Continuez avec la [solution d’authentification](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->