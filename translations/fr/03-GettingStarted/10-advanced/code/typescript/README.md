# Gestionnaires d'outils de bas niveau

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un serveur local avec un registre d'outils typé et des gestionnaires de requêtes de bas niveau.

## Ce que vous allez apprendre

Répertorier les outils et valider leurs arguments avant d'appeler un gestionnaire.

## Prérequis

Utilisez Node.js 26.14.0 LTS et le SDK modulaire 2.4.0. Cet exemple conserve un registre d'outils typé
et installe des gestionnaires de méthodes chaîne de bas niveau pour `tools/list`
et `tools/call` via `McpServer.server`. Zod valide les arguments avant
l'exécution des rappels ; le SDK ajoute l'enveloppe moderne des requêtes et des réponses.
Consultez d'abord la [leçon avancée sur les serveurs](../../README.md).

## Installer, compiler et exécuter

Depuis ce répertoire :

```sh
npm ci
npm run build
npm start
```

Le serveur écrit les diagnostics de démarrage sur stderr et attend du JSON-RPC sur
stdin. L'absence de sortie sur stdout n'indique pas un échec. Arrêtez-le avec **Ctrl+C**.

## Tester

```sh
npm test
```

Le test compile l'exemple, vérifie les rappels arithmétiques et les schémas JSON,
et appelle les deux outils via le client officiel du SDK, épinglé à `2026-07-28`.

Avec Inspector 2.17.0 :

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

La liste contient `add` et `subtract`, qui nécessitent chacun `a` et `b` numériques.
L'appel renvoie un résultat textuel contenant la réponse du rappel `3`.
Le résultat de l'outil inclut également les arguments fournis ; utilisez des valeurs
non sensibles lorsque vous testez l'exemple.

Utilisez `--tool-name add2` pour essayer un outil inconnu, ou `--tool-arg a=1 c=2`
pour omettre `b` requis. Inspector peut rejeter les noms inconnus avant la répartition ;
un appel direct renvoie le résultat `isError: true` du serveur. Les arguments
non valides renvoient une erreur d'outil avec le diagnostic de Zod, et non un résultat
arithmétique réussi.

Consultez la [suite de protocoles partagée](../../../tests/javascript/README.md) pour
les vérifications brutes sur le fil et la solution de repli Inspector depuis la source officielle lorsqu'un registre
ne contient pas la version épinglée.

## Dépannage

Si une commande ne trouve pas un fichier compilé ou un paquet, exécutez `npm ci` et
`npm run build` dans ce répertoire avant de réessayer.

## Vérifiez votre compréhension

Que se passe-t-il lorsqu'un appelant omet un argument obligatoire ? Le validateur signale
une erreur d'outil au lieu de renvoyer un résultat arithmétique.

## Résumé

Le registre décrit les outils et valide leurs arguments avant la répartition.

## Et ensuite

Retournez à la [leçon avancée sur les serveurs](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->