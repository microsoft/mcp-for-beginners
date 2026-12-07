# Serveur pratique TypeScript

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0` et Zod
`4.6.7`. C'est l'une des options de la
[leçon d'implémentation pratique](../../README.md), estimée à 60–120
minutes, hors installation et téléchargements. Connaissez les bases de TypeScript et des outils MCP.
Vous allez créer et exécuter le serveur, tester son outil typé et sa ressource, et
déterminer quelles réponses sont simulées.
Le SDK est la bibliothèque utilisée pour créer le serveur. Un modèle de ressource définit
des adresses comportant une partie variable, et la validation vérifie les types d'arguments des outils.
Les événements de surveillance sont des messages émis par le programme pour consigner ce qui s'est passé.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) présente l'enregistrement d'un outil typé, la validation,
les événements de surveillance et le modèle de ressource `test://{query}`. Sa complétion `demo-model`
et ses résultats de recherche sont simulés ; aucun identifiant d'accès à un fournisseur n'est
requis. Les options de complétion ne constituent pas une véritable implémentation de génération
en continu ou par modèle.

## Installer, compiler et exécuter

Depuis ce répertoire :

```powershell
npm ci
npm run build
npm start
```

Le serveur attend un client via l'entrée/sortie standard (stdio). Il utilise
`serveStdio` pour démarrer le protocole actuel et rejeter les ouvertures de connexion
plus anciennes. Les journaux sont envoyés vers l'erreur standard (stderr), et non vers la sortie standard (stdout),
qui transporte les messages du protocole.
Appuyez sur Ctrl+C pour l'arrêter. Pour le tester sans Inspector, arrêtez-le et exécutez
les tests partagés ci-dessous ; ils lancent leur propre serveur.

## Tester les deux implémentations Node

La suite partagée se trouve dans
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Installez également la dépendance client :

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

La découverte permet à un client d'apprendre ce que le serveur prend en charge. Les quatre vérifications lancent
les deux serveurs et couvrent la découverte, les opérations sur les outils et les ressources, les modèles non valides,
ainsi que les versions non prises en charge. Elles examinent aussi
les métadonnées de résultat et de cache : les métadonnées de cache indiquent si un résultat peut être
stocké et réutilisé.
Attendez-vous à quatre tests réussis et aucun échec. Si une dépendance manque, vérifiez
que `npm ci` a réussi dans les deux répertoires. Si la compilation manque, relancez
`npm run build` dans ce répertoire.

## Inspecter le serveur compilé

Suivez d'abord les [instructions de configuration de l'interface de ligne de commande Inspector](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

L'exemple ne comporte ni écouteur HTTP ni implémentation OAuth. OAuth est un
cadre permettant d'accorder l'accès à des services. N'exposez pas ce transport
de sous-processus comme un service distant sans authentification.

## Vérifier et poursuivre

Repérez l'enregistrement typé de `completion` dans [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Que renvoie-t-il sans contacter de modèle ?

Le serveur utilise l'enregistrement d'outils typés et valide les entrées. Ses résultats de complétion
et de ressource sont simulés ; aucun fournisseur n'est contacté. Retournez à l'
[exercice de la leçon](../../README.md#exercise) ou essayez la
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->