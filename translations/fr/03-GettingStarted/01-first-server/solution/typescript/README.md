# Exécuter cet exemple

Cette leçon cible la [spécification MCP du 28/07/2026](https://modelcontextprotocol.io/specification/2026-07-28).

## Ce que vous apprendrez

Démarrer un serveur et examiner son outil, sa ressource et son prompt.

## Prérequis

Vous avez besoin de [Node.js](https://nodejs.org/) 26.14.0 LTS, qui inclut `npm` et `npx`. Utilisez une version LTS prise en charge.
Cet exemple accompagne [votre premier serveur](../../README.md). Il fournit un
outil d’addition, une ressource de salutation et un prompt de revue de code. Exécutez les commandes
ci-dessous depuis ce répertoire.

## Concepts

Un outil effectue une action, une ressource fournit des données et un prompt fournit un
message réutilisable. Stdio transporte les messages MCP via l’entrée et la sortie standard
d’un processus.

## -1- Installer les dépendances

```bash
npm ci
```

## -2- Compiler l’exemple

```bash
npm run build
```

Cela compile `src/index.ts` dans `build/index.js`.

## -3- Exécuter l’exemple

```bash
npm start
```

Le serveur utilise le transport stdio : il n’affiche donc rien et attend un client sur stdin. Appuyez sur `Ctrl+C` pour l’arrêter.

## -4- Tester l’exemple

Vous n’avez pas besoin de laisser en cours d’exécution le serveur de l’étape 3 : l’inspecteur démarre sa propre copie du serveur. Exécutez la commande suivante :

```bash
npm run inspector
```

Cela devrait démarrer un serveur web doté d’une interface visuelle qui vous permet de tester l’exemple.

Une fois le serveur connecté :

- essayez d’afficher la liste des outils et d’exécuter `add` avec les arguments 2 et 4 ; le résultat devrait être 6.
- accédez aux ressources et aux modèles de ressources, puis sélectionnez `greeting` ; saisissez un nom et vous devriez voir une salutation contenant le nom indiqué.
- accédez aux prompts et sélectionnez `review-code` ; saisissez du code et vous devriez voir un prompt vous demandant de le réviser.

### Tester en mode CLI

L’inspecteur que vous avez exécuté est une application Node.js. Vous pouvez aussi le lancer en mode CLI en exécutant la commande suivante :

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Cette commande affiche la liste des outils du serveur. Le résultat comprend un outil `add` avec des entrées numériques
`a` et `b`, comme ci-dessous ; des métadonnées supplémentaires peuvent apparaître :

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Pour appeler un outil, saisissez :

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Le texte renvoyé inclut `3`, comme ci-dessous ; des métadonnées supplémentaires
peuvent apparaître :

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Pour lire la ressource de salutation, saisissez :

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Le contenu renvoyé comprend une salutation, comme ci-dessous ; des métadonnées supplémentaires
peuvent apparaître :

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Pour en savoir plus, consultez [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Dépannage

Si votre registre npm ne trouve pas Inspector 2.18.0, utilisez les
[instructions de compilation à partir des sources](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pour compiler son interface en ligne de commande à la place. L’interface en ligne de commande compilée à partir des sources est distincte de l’interface web.

## Vérifier votre compréhension

L’inspecteur a-t-il besoin que le serveur de l’étape 3 reste en cours d’exécution ? Non. Inspector
démarre son propre serveur.

## Résumé

Le serveur expose un outil, un modèle de ressource et un prompt via stdio.

## Et ensuite

Poursuivez avec [votre premier client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->