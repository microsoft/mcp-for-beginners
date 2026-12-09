# Utiliser un serveur depuis le mode Agent de GitHub Copilot

Cette leçon s’appuie sur la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Débutant. **Durée estimée :** 45–90 minutes, hors configuration.
**Prérequis :** [Créer un client](../02-client/README.md), un serveur MCP
local, Visual Studio Code et l’extension GitHub Copilot.
L’exercice utilise Node.js 26.14.0 LTS et un clone complet du dépôt.

**Parcours :** [Précédent : Client avec un LLM](../03-llm-client/README.md) |
[Suivant : transport stdio](../05-stdio-server/README.md).

Visual Studio Code avec GitHub Copilot est un hôte MCP. L’hôte crée un
client MCP pour chaque serveur, rendant les outils de ce serveur disponibles dans votre
éditeur. Par exemple, un serveur MCP GitHub peut vous permettre de travailler avec GitHub au moyen
d’invites plutôt que de saisir chaque commande dans un terminal.

## Présentation

Cette leçon explique comment connecter un serveur MCP à une session Copilot dans
Visual Studio Code.

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez capable de :

- Utiliser un serveur MCP via Visual Studio Code.
- Exécuter des fonctionnalités comme les outils via GitHub Copilot.
- Configurer Visual Studio Code pour trouver et gérer votre serveur MCP.

## Utilisation

Utilisez l’interface de VS Code pour ajouter le serveur à une session Copilot. Vérifiez la
commande et les autorisations d’un serveur avant de le démarrer.

### Exemples d’interface antérieure

Ces captures d’écran illustrent une interface antérieure. Suivez les étapes actuelles
ci-dessous pour les sessions Copilot.

![Ancien menu du mode de conversation avec Agent sélectionné.](../../../../translated_images/fr/chat-mode-agent.729a22473f822216.webp)
![Ancien sélecteur d’outils répertoriant les outils des serveurs fetch et memory.](../../../../translated_images/fr/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Ancienne liste de serveurs affichant les serveurs fetch et memory arrêtés.](../../../../translated_images/fr/mcp-list-servers.fce89eefe3f30032.webp)

Voyons plus en détail comment utiliser l’interface visuelle dans les sections suivantes.

## Approche

Voici l’approche générale à suivre :

- Configurer un fichier pour trouver notre serveur MCP.
- Démarrer/Se connecter audit serveur pour qu’il répertorie ses fonctionnalités.
- Utiliser ces fonctionnalités via l’interface de discussion de GitHub Copilot.

Maintenant que nous comprenons le déroulement, essayons d’utiliser un serveur MCP depuis Visual Studio Code au moyen d’un exercice.

## Exercice : utiliser un serveur

Dans cet exercice, nous allons configurer Visual Studio Code pour qu’il trouve votre serveur MCP afin qu’il puisse être utilisé depuis l’interface de discussion de GitHub Copilot.

### -1- Construire le serveur

Cet exemple suppose que vous avez ouvert ce dépôt dans VS Code et utilise le
[premier serveur TypeScript](../01-first-server/solution/typescript/README.md).
Construisez d’abord ce serveur, dans son propre dossier de projet :

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Ajouter le serveur à Copilot

1. Dans une session de discussion VS Code, sélectionnez **Copilot** comme cible de session.
1. Ouvrez la palette de commandes, exécutez **MCP: Add Server**, puis choisissez **Command
   (stdio)**.
1. Saisissez `node` suivi du chemin absolu vers le fichier
   `01-first-server/solution/typescript/build/index.js` construit dans votre copie de travail.
   Mettez le chemin entre guillemets s’il contient des espaces.
1. Nommez le serveur `hello-mcp`, puis choisissez **Global** > **Copilot Global**.
   Vérifiez l’invite de confiance du serveur avant de l’accepter.

La configuration guidée utilise la configuration native de Copilot. L’ancien format
`.vscode/mcp.json` `servers` est géré par l’éditeur et appartient au
banc d’essai local obsolète ; les entrées existantes admissibles peuvent être transférées, mais
ne doivent pas être utilisées par défaut pour une nouvelle configuration Copilot. Consultez la
[référence de configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pour le partage d’espace de travail et la compatibilité.

### -3- Exécuter un outil

1. Demandez à Copilot d’utiliser l’outil d’addition `hello-mcp` pour additionner 22 et 1.
1. Vérifiez et approuvez l’appel d’outil si vous y êtes invité. Consultez les détails de l’appel
   pour confirmer qu’il a utilisé l’outil `add` et renvoyé 23.

Si le serveur ne démarre pas, vérifiez le chemin absolu, confirmez que `node` figure dans
votre PATH et examinez la sortie du serveur via **MCP: List Servers**. Pour
obtenir davantage d’aide, consultez le [dépannage MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Travail à réaliser

Ajoutez le serveur à Copilot, appelez son outil `add` et examinez le résultat.
Désactivez ensuite le serveur lorsque vous n’en avez plus besoin.

## Solution

[Solution](./solution/README.md)

## Points à retenir

Voici les points à retenir de ce chapitre :

- Visual Studio Code avec GitHub Copilot est un hôte qui crée un client pour
  chaque serveur MCP auquel il se connecte.
- L’interface de discussion de GitHub Copilot permet d’interagir avec les serveurs.
- La configuration native de Copilot diffère de l’ancien format géré par l’éditeur.
  Ne placez pas de clés API dans des fichiers de configuration partagés.

## Vérifiez votre compréhension

Pourquoi vérifier l’appel d’outil ainsi que la réponse de la discussion ? Les détails de l’appel
indiquent quel outil MCP a été invoqué et ce qu’il a renvoyé.

## Exemples

- [Calculatrice Java](../samples/java/calculator/README.md)
- [Calculatrice .NET](../samples/csharp/README.md)
- [Calculatrice JavaScript](../samples/javascript/README.md)
- [Calculatrice TypeScript](../samples/typescript/README.md)
- [Calculatrice Python](../samples/python/README.md)

## Ressources supplémentaires

- [Documentation Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Et ensuite

- Suivant : [Créer un serveur stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->