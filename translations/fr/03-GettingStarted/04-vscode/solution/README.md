# Exemple de configuration de VS Code

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Configurez un serveur local pour Copilot dans VS Code, puis comparez avec l’ancien
format de configuration géré par l’éditeur.

## Ce que vous allez apprendre

Ajoutez un serveur stdio et vérifiez le résultat d’un appel d’outil.

## Prérequis

Utilisez VS Code avec Copilot et le [serveur TypeScript initial](../../01-first-server/solution/typescript/README.md)
construit dans un clone complet du dépôt.

## Configuration actuelle de Copilot

Construisez le [serveur TypeScript initial](../../01-first-server/solution/typescript/README.md).
Dans une session Copilot, exécutez **MCP: Add Server**, choisissez **Command (stdio)**,
puis saisissez `node` suivi du chemin absolu vers le fichier `build/index.js` construit.
Nommez-le `hello-mcp` et choisissez **Global** > **Copilot Global**. Demandez à Copilot
d’utiliser son outil `add` et vérifiez le résultat de l’outil. Consultez la [leçon](../README.md)
pour connaître toutes les étapes.

## Exemple de configuration héritée

La configuration ci-dessous est un ancien exemple géré par l’éditeur pour le
Local harness obsolète. Les entrées admissibles peuvent être transmises à Copilot, mais
l’invite de saisie spécifique à Local dans l’exemple .NET ne le peut pas. Consultez la
[référence de configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
avant de la réutiliser.

### Ancien fichier mcp.json géré par l’éditeur

Voici un fichier de référence, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Copiez-le dans un dossier `.vscode` de l’espace de travail que vous ouvrez dans VS Code.

Modifiez l’entrée du serveur au besoin pour qu’elle pointe vers votre serveur, y compris la commande complète pour le lancer. Utilisez un chemin absolu ou `${workspaceFolder}` : un chemin relatif tel que `build/index.js` ne fonctionne que si l’espace de travail ouvert est le dossier même du serveur.

Dans l’exemple de fichier mentionné ci-dessus, l’entrée du serveur ressemble à ceci. Elle suppose que vous avez ouvert ce dépôt comme espace de travail et lance le serveur TypeScript depuis [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), alors construisez d’abord ce serveur :

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Vous devrez peut-être saisir la racine du dépôt GitHub, qui peut être récupérée à partir de la commande `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

L’entrée node.js correspond à l’exécution de `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. L’entrée .NET fonctionne également avec `${workspaceFolder}` à la place de `${input:repository-root}` lorsque vous avez ouvert le dépôt comme espace de travail.

- Modifiez cette entrée du serveur en fonction de l’emplacement de votre fichier serveur ou des éléments nécessaires au démarrage de votre serveur, selon le runtime et l’emplacement du serveur que vous avez choisis.

## Utiliser les fonctionnalités du serveur hérité

- Cliquez sur l’icône `play` après avoir ajouté *mcp.json* au dossier *.vscode*,

    Observez l’icône des outils : le nombre d’outils disponibles augmente. L’icône des outils se trouve juste au-dessus du champ de discussion dans GitHub Copilot.

## Exécuter un outil dans l’interface héritée

- Saisissez dans la fenêtre de discussion une invite correspondant à la description de votre outil. Par exemple, pour déclencher l’outil `add`, saisissez quelque chose comme « ajoute 3 à 20 ».

    Vous devriez voir un outil affiché au-dessus de la zone de texte de discussion, vous invitant à le sélectionner pour l’exécuter, comme dans cet exemple :

    ![Ancienne interface de discussion demandant l’autorisation d’exécuter l’outil d’addition.](../../../../../translated_images/fr/vscode-agent.d5a0e0b897331060.webp)

    La sélection de l’outil devrait produire un résultat numérique de « 23 » si votre invite était similaire à celle mentionnée précédemment.

## Dépannage

Si Copilot ne parvient pas à démarrer le serveur, vérifiez que celui-ci a été construit et que le
chemin absolu configuré pointe vers `build/index.js`.

## Vérifier votre compréhension

À quoi `${workspaceFolder}` fait-il référence dans l’exemple géré par l’éditeur ? Il s’agit du
dossier que vous avez ouvert dans VS Code ; le chemin du serveur doit donc être relatif à ce
dossier. La configuration native de Copilot utilise un format différent.

## Résumé

La configuration actuelle de Copilot et l’ancienne configuration gérée par l’éditeur utilisent des formats différents
pour enregistrer un serveur.

## Et ensuite

Poursuivez avec le [transport stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->