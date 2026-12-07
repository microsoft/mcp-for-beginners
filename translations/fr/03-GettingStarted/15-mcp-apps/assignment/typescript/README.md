# Devoir : application pierre-feuille-ciseaux

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Il s'agit d'un projet de démarrage stdio, et non d'un ensemble de fichiers à copier sur un autre projet.

## Ce que vous apprendrez

Étendre la présentation du résultat d’un outil dans une application MCP.

## Prérequis

Consultez la [leçon sur les MCP Apps](../../README.md) et utilisez Node.js 26.14.0 LTS
avec un clone complet du dépôt.

## Construire et exécuter

Depuis ce répertoire :

```sh
cd my-app
npm ci
npm run build
```

À partir de `my-app`, configurez un hôte moderne compatible avec MCP Apps pour démarrer le serveur
avec `node --import tsx main.ts`, ou utilisez Inspector pour le démarrer et l’appeler :

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Le résultat indique une victoire, une défaite ou une égalité ; le choix du serveur est aléatoire.
L’hôte ou Inspector démarre le serveur via l’entrée et la sortie standard
(stdio), donc ne lancez pas de `npm start` distinct pour cette connexion.

## Étendre l’application

L’outil `play-rps` est lié à la ressource `ui://get-time/mcp-app.html` fournie.
Étendez la présentation du résultat dans `src/mcp-app.ts`, puis reconstruisez. Utilisez l’
[exemple HTTP complet](../../code/typescript/README.md) pour vous connecter à l’
hôte de navigateur inclus au lieu de configurer un hôte stdio de bureau.

## Dépannage

Si la ressource de l’interface utilisateur ne peut pas se charger, reconstruisez à partir de `my-app` pour générer son HTML.
Si Inspector ne peut pas s’installer depuis votre registre, consultez
[l’alternative consistant à compiler à partir des sources](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Vérifiez votre compréhension

Ce projet de démarrage stdio inclut-il l’hôte du navigateur ? Non. Utilisez l’exemple HTTP
lié et son hôte pour les tests dans le navigateur.

## Résumé

L’hôte affiche une ressource d’application liée à l’outil `play-rps`.

## Et ensuite

Comparez vos modifications à l’[exemple HTTP complet](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->