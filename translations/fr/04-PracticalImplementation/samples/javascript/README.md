# Serveur JavaScript pratique

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez Node.js `26.14.0`, `@modelcontextprotocol/server` et le client de test `2.4.0`,
ainsi que Zod `4.6.7`. Il s'agit d'une option de la
[leçon de mise en œuvre pratique](../../README.md), estimée à 60–120
minutes hors installation et téléchargements. Des notions de base en JavaScript et sur les outils MCP sont nécessaires.
Vous exécuterez le serveur, testerez un outil et une ressource, et identifierez
les réponses simulées.
Le SDK est la bibliothèque utilisée pour créer le serveur. Un modèle de ressource définit
des adresses comportant une partie variable ; la validation de schéma vérifie que les arguments de l'outil
ont la structure attendue. Un événement de surveillance est un message émis par le programme
pour consigner ce qui s'est passé.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) présente un outil de complétion, une ressource
`search://{query}` fondée sur un modèle, la validation de schéma et des événements de surveillance locaux.
L'identifiant du modèle est `demo-model` : les réponses, les nombres de jetons et les délais sont
simulés. Aucun fournisseur d'IA ou de recherche n'est contacté et cet exemple ne montre pas de génération
en flux continu. Les jetons sont des fragments de texte utilisés par un modèle ; dans cet exemple,
leur nombre est simulé et ne mesure pas l'utilisation d'un modèle.

## Installer et exécuter

Depuis ce répertoire :

```powershell
npm ci
npm start
```

Le serveur attend un client via l'entrée/sortie standard (stdio). Ne saisissez pas
de commandes shell dans celui-ci. Les journaux sont envoyés vers l'erreur standard (stderr) ; la sortie standard
(stdout) est réservée aux messages MCP.
Appuyez sur Ctrl+C pour arrêter le serveur. Pour le tester sans Inspector, arrêtez-le
et exécutez la suite de tests partagée ci-dessous ; celle-ci lance son propre serveur.

L'implémentation utilise les méthodes `registerTool` et `registerResource`
du SDK. `serveStdio` démarre la communication avec le protocole actuel et
rejette les ouvertures de connexion plus anciennes. Une liste de versions prises en charge ne suffit pas
à déterminer comment les messages sont envoyés.

## Exécuter les tests de protocole partagés

La suite lance à la fois ce serveur et la variante TypeScript compilée :

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

La découverte permet à un client de connaître les fonctionnalités prises en charge par le serveur. Les quatre tests
vérifient la découverte réelle, l'outil de complétion, une entrée de modèle
invalide, les modèles de ressources et leur lecture, la cohérence de la liste des outils, les métadonnées de requête et
de cache, les versions non prises en charge et l'absence d'anciennes négociations. Les métadonnées de cache
indiquent si un résultat peut être stocké et réutilisé.
Ils utilisent le véritable SDK officiel et des messages stdio bruts, et non un protocole simulé.
Les quatre tests devraient réussir sans échec. Si `npm ci` échoue, vérifiez la version de Node
et la connexion au registre de paquets. Si la suite ne trouve pas la version compilée de
TypeScript, répétez les étapes d'installation et de compilation avant d'exécuter `npm test`.

## Inspecter le serveur

Suivez d'abord les instructions de [configuration de l'interface en ligne de commande Inspector](../../README.md#inspector-cli-setup).
Depuis ce répertoire :

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Sinon, les commandes Inspector ponctuelles utilisent par défaut l'ancienne version du protocole.
Cet exemple ne comporte ni écouteur distant ni implémentation OAuth. OAuth est un
cadre permettant d'accorder l'accès à des services ; ici, la limite de confiance est le
processus local qui lance le serveur.

## Vérifier et poursuivre

Trouvez l'enregistrement de `completion` dans [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Que
renvoie-t-il sans contacter de modèle ?

Le serveur valide les entrées des outils et fournit un modèle de ressource ; ses réponses de
complétion et de recherche sont toutes deux simulées. Revenez à
[l'exercice de la leçon](../../README.md#exercise) ou essayez
[la pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->