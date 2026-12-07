# Exemple : Hôte de base

Cette leçon porte sur [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Un hôte de référence local qui se connecte aux serveurs MCP actuels et affiche
les interfaces des outils dans un bac à sable iframe d’origine distincte. Ce n’est pas une
frontière de sécurité de production pour des applications arbitraires non fiables.

Cet hôte de base peut également être utilisé pour tester des applications MCP pendant le développement local.

## Ce que vous apprendrez

Connectez l’hôte à un serveur d’application local et examinez comment il affiche l’interface utilisateur d’un outil.

## Prérequis

Utilisez Node.js 26.14.0 LTS et un navigateur. Commencez à partir d’un clone complet du dépôt et
consultez la [leçon MCP Apps](../../../README.md).

## Fichiers clés

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Hôte React
  pour la sélection des outils, les paramètres et la gestion des iframes.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Proxy
  d’iframe externe avec validation et relais bidirectionnel des messages.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Connexion au serveur,
  appels d’outils et configuration d’AppBridge.

## Commencer

Exécutez `npm test` pour le test de régression du thème avec Vitest 4, et
`npm run build` pour vérifier les types et générer les bundles des deux pages hôtes.
Construisez d’abord et démarrez le [serveur App](../../../code/typescript/README.md).
Ensuite, depuis ce répertoire, démarrez l’hôte :

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Par défaut, l’hôte se connecte à `http://127.0.0.1:3001/mcp` à l’aide de la découverte
`2026-07-28` avec épinglage, sans SSE ni solution de repli héritée. Les deux ports de l’hôte
8080 et 8081 doivent être libres. Les serveurs se lient uniquement à `127.0.0.1` et rejettent
les Hosts et Origins non répertoriés. Configurez différents points de terminaison MCP avec un tableau
JSON dans `SERVERS` :

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Dans le navigateur, sélectionnez le serveur et l’outil `get-time`, puis sélectionnez **Appeler
l’outil**. Examinez l’horodatage renvoyé et l’interface affichée ; l’horodatage
varie.

## Architecture

Cet exemple utilise un modèle de bac à sable à double iframe pour isoler l’interface utilisateur :

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Pourquoi deux iframes ?**

- L’iframe externe s’exécute sur une origine distincte (port 8081), ce qui empêche tout accès direct
  à l’hôte.
- L’iframe interne reçoit du HTML via `srcdoc` et est restreinte par des attributs
  sandbox.
- Les messages transitent par l’iframe externe, qui les valide et les relaie.

La séparation des origines et les restrictions du bac à sable réduisent l’accès au DOM de l’hôte.
Examinez la validation des messages, la CSP, les domaines de ressources autorisés, l’autorisation,
et la configuration du déploiement avant de faire confiance au contenu d’applications externes.

## Dépannage

Si l’hôte ne peut pas se connecter, vérifiez que le serveur de l’application est en cours d’exécution à
`http://127.0.0.1:3001/mcp` et que les ports 8080 et 8081 sont libres.
Si l’interface n’apparaît pas, inspectez le résultat de l’outil et reconstruisez l’interface utilisateur du
serveur de l’application.

## Vérifiez votre compréhension

Les restrictions des iframes remplacent-elles l’examen des contrôles de sécurité d’une application ? Non.
Examinez également la validation des messages, les autorisations et les paramètres de déploiement.

## Résumé

L’hôte se connecte à un serveur MCP et affiche la ressource d’application qui lui est liée.

## Et ensuite

Retour à la [leçon MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->