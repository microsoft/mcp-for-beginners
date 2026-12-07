# Exécuter l’exemple d’application MCP

Cette leçon cible la [spécification MCP du 28/07/2026](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un serveur MCP local qui fournit des interfaces d’application interactives à un
hôte compatible.

## Ce que vous allez apprendre

Démarrez le serveur, connectez un hôte, puis examinez le résultat d’un outil et son interface.

## Prérequis

Terminez la [leçon MCP Apps](../../README.md), utilisez Node.js 26.14.0 LTS et
partez d’un clone complet du dépôt. Vous aurez besoin de VS Code avec Copilot, ou de l’
hôte basique inclus, ainsi que d’un navigateur.

## Installation

1. Accédez au dossier *my-app*
1. Exécutez `npm ci` pour installer les dépendances verrouillées du frontend et du backend.

Compilez les déclarations du backend et l’interface du frontend avant de démarrer le serveur :

```sh
npm run build
```

La compilation vérifie les types du backend et écrit le bundle de l’interface dans `dist/mcp-app.html`.
Les fichiers générés ne sont pas inclus dans le dépôt. Exécutez `npm test` pour reconstruire et tester le
serveur sans hôte capable d’afficher l’interface.

## Exécuter le backend

`npm start` exécute deux processus : Vite reconstruit l’interface de l’application (`mcp-app.html`)
à chaque modification, et `tsx` exécute le serveur (`main.ts`). Le script fonctionne aussi sous
Windows.

Cette application comporte deux parties : une partie backend et une partie hôte.

Démarrez le backend en appelant :

```sh
npm start
```

Cela démarre le backend sur `http://127.0.0.1:3001/mcp`. Il expose `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click` et l’outil
d’application nommé `ping` (et non la méthode de ping du protocole supprimée). Tous, sauf `ping`,
sont associés à une ressource d’interface (`ui://...`) que l’hôte affiche.

L’exemple est limité à l’interface de bouclage et autorise les origines de navigateur `http://127.0.0.1:8080`
et `http://localhost:8080`. Ne rendez pas public un port transféré. Un déploiement à distance
nécessite des paramètres Host/Origin de confiance explicites, HTTPS et
une authentification ; le déploiement ne fait pas partie de cet exercice local.

## Option 1 : tester l’application dans Visual Studio Code

Une fois le backend en cours d’exécution, sélectionnez **Copilot** comme cible de session dans VS Code.
Exécutez **MCP: Add Server**, choisissez **HTTP** et saisissez
`http://127.0.0.1:3001/mcp`. Nommez le serveur, choisissez **Global** >
**Copilot Global**, puis examinez les demandes de confiance éventuelles.

Demandez à Copilot d’utiliser l’outil `get-faq` du serveur et examinez le résultat de l’outil.
Un hôte compatible avec MCP Apps peut afficher l’interface associée, comme dans cet
exemple précédent de VS Code :

![Interface FAQ affichant une réponse sur la garantie et un champ de requête.](../../../../../../translated_images/fr/vscode-ui.f2771dcfce25ca0f.webp)

## Option 2 : tester l’application avec un hôte

Cette leçon inclut une copie de l’hôte basique de
<https://github.com/modelcontextprotocol/ext-apps> dans
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Il s’installe et se compile de manière autonome ; vous n’avez donc pas besoin de cloner le dépôt
en amont. Ce dépôt contient d’autres hôtes que vous pouvez essayer.

Laissez le backend de l’étape précédente en cours d’exécution, puis ouvrez un terminal distinct :

1. Accédez à *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Installez les dépendances :

    ```sh
    npm ci
    ```

1. Compilez et démarrez l’hôte :

    ```sh
    npm start
    ```

    Cela sert l’hôte sur `http://localhost:8080` (et son environnement isolé sur le port
    8081). Ouvrez-le dans votre navigateur ; il se connecte au backend à l’adresse
    `http://127.0.0.1:3001/mcp`. L’hôte affiche un sélecteur de serveur et d’outil :

    ![Hôte basique avec get-time sélectionné et un bouton Call Tool.](../../../../../../translated_images/fr/mcp-app.50dd20a779bea32f.webp)

L’hôte inclus épingle `2026-07-28` et ne réessaie pas avec un transport SSE
hérité. Utilisez Node.js 26.14.0 LTS et un hôte MCP Apps compatible avec cette
révision du protocole.

## Tester l’application

Essayez l’application de la manière suivante :

- Sélectionnez le bouton **Call Tool** avec `get-time` sélectionné. L’horodatage renvoyé
  varie :

    ![Résultat de l’outil affichant un horodatage et un indicateur de chargement pour l’interface.](../../../../../../translated_images/fr/tool-result.cfec4814ce8e0146.webp)

Vérifiez le résultat de l’outil et l’interface affichée avant de continuer.

## Dépannage

Si l’hôte ne parvient pas à se connecter, vérifiez que le backend est toujours en cours d’exécution à
l’adresse `http://127.0.0.1:3001/mcp`. Si l’interface n’apparaît pas, vérifiez que
votre hôte prend en charge MCP Apps et examinez le résultat de l’outil.

## Vérifier votre compréhension

L’exemple d’application locale fournit-il une authentification de production ? Non. Il est lié à
l’interface de bouclage et nécessite des mesures de sécurité supplémentaires avant un déploiement à distance.

## Résumé

Un hôte MCP Apps peut afficher la ressource d’interface associée à un outil.

## Et ensuite

Consultez l’[hôte basique](../../ext-apps/examples/basic-host/README.md) pour découvrir
comment il affiche les interfaces d’application.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->