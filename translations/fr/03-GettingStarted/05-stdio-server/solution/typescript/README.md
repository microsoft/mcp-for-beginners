# Serveur stdio TypeScript

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un serveur MCP local qui communique via l'entrée et la sortie standard.
L'hôte lance le serveur en tant que sous-processus et échange des requêtes et des réponses JSON-RPC
structurées via ces flux.

## Ce que vous apprendrez

Découvrir et appeler des outils à l'aide du transport stdio.

## Prérequis

Utilisez Node.js 26.14.0 LTS et le SDK modulaire 2.4.0.
Cet exemple accompagne [la leçon stdio](../../README.md).

## Configuration et exécution

Depuis ce répertoire :

```sh
npm ci
npm run build
npm run inspector
```

Sélectionnez l'ère de protocole moderne dans Inspector. Pour une vérification en ligne de commande uniquement :

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

La liste d'outils comprend `add`, `multiply`, `get_greeting` et `get_server_info`.
Par exemple, `add` avec `a` défini sur `2` et `b` défini sur `3` renvoie
`2 + 3 = 5`.

Si votre registre de paquets ne trouve pas Inspector 2.18.0, utilisez les
[instructions de compilation à partir des sources](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
comme solution de remplacement en ligne de commande uniquement.

Appelez `add(a,b)`, `multiply(a,b)`, `get_greeting(name)` et `get_server_info()`.
`serveStdio(createServer)` gère la découverte et les enveloppes de requête modernes
(les informations qui accompagnent chaque requête). Le SDK ajoute des champs de transmission `resultType`
et de cache pour décrire l'exhaustivité et la réutilisation des réponses ; les appelants n'initialisent pas
une session MCP. Les diagnostics de démarrage sont envoyés à stderr, jamais à stdout.

`npm start` attend les entrées JSON-RPC et n'ouvre pas de port HTTP. Un hôte
démarre généralement ce processus lui-même. Utilisez un hôte qui prend en charge la découverte `2026-07-28`
et épinglez cette version au lieu de supposer celle par défaut du SDK.

## Dépannage

Si Inspector ne parvient pas à démarrer le serveur, vérifiez que `npm ci` et `npm run build`
ont été exécutés dans ce répertoire avant de réessayer.

## Vérifiez votre compréhension

Est-ce que `npm start` ouvre un port HTTP ? Non. Le serveur attend des messages stdio.

## Résumé

Un hôte MCP démarre le serveur en tant que sous-processus et échange des messages via stdio.

## Étape suivante

Continuez avec [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->