# Service MCP de calculatrice de base

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) avec le SDK C# officiel 2.4.1.

Ce service fournit des opérations de calculatrice de base via le protocole Model Context Protocol (MCP). Il est conçu comme un exemple simple pour les débutants qui découvrent les implémentations MCP.

Pour plus d’informations, consultez le [SDK C#](https://github.com/modelcontextprotocol/csharp-sdk)

## Ce que vous allez apprendre

Connecter un hôte à une calculatrice locale et examiner le résultat d’un outil.

## Prérequis et tests automatisés

Utilisez le [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). À partir d’un clone complet du dépôt, suivez [les instructions de test .NET](../../tests/dotnet/README.md) pour compiler l’exemple et exécuter les tests unitaires arithmétiques ainsi qu’un test de fumée strict `2026-07-28` sur stdio.
Consultez la [leçon sur le premier serveur](../../01-first-server/README.md).

Le SDK gère la découverte, les métadonnées par requête et les enveloppes de résultat. Le test de fumée appelle chaque outil et vérifie qu’une division par zéro renvoie une erreur d’outil.

## Fonctionnalités

Ce service de calculatrice offre les capacités suivantes :

1. **Opérations arithmétiques de base** :
   - Addition de deux nombres
   - Soustraction d’un nombre à un autre
   - Multiplication de deux nombres
   - Division d’un nombre par un autre (avec vérification de la division par zéro)

## Configuration

Pour une nouvelle session Copilot, suivez la [leçon VS Code](../../04-vscode/README.md)
pour ajouter un serveur **Commande (stdio)**. Utilisez `dotnet run --project` suivi
du chemin absolu vers `03-GettingStarted/samples/csharp/src/calculator.csproj`
dans votre copie de travail. Mettez le chemin entre guillemets s’il contient des espaces.

La configuration suivante, gérée par l’éditeur, est destinée à l’ancien
environnement d’exécution local, désormais obsolète. Son invite ne peut pas être transmise à Copilot. Consultez la
[référence de configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
avant de la réutiliser.

1. **Configurer un serveur MCP hérité** :
   - Ouvrez votre espace de travail dans VS Code.
   - Créez un fichier `.vscode/mcp.json` dans le dossier de votre espace de travail pour configurer les serveurs MCP. Exemple de configuration :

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
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Vous serez invité à saisir la racine du dépôt GitHub, qui peut être récupérée à partir de la commande `git rev-parse --show-toplevel`.

## Utilisation du service

Le service expose les points de terminaison d’API suivants via le protocole MCP :

- `add(numberA, numberB)` : Additionner deux nombres
- `subtract(numberA, numberB)` : Soustraire le deuxième nombre du premier
- `multiply(numberA, numberB)` : Multiplier deux nombres
- `divide(numberA, numberB)` : Diviser le premier nombre par le deuxième (avec vérification de la division par zéro)
- `is_prime(number)` : Vérifier si un nombre est premier

## Tester avec Github Copilot Chat dans VS Code

1. Essayez d’envoyer une requête au service à l’aide du protocole MCP. Par exemple, vous pouvez demander :
   - « Additionne 5 et 3 »
   - « Soustrais 10 de 4 »
   - « Multiplie 6 par 7 »
   - « Divise 8 par 2 »
   - « 37854 est-il un nombre premier ? »
2. Sélectionnez les outils du serveur de calculatrice configuré dans Copilot. Examinez les
   détails de l’appel d’outil et le résultat pour confirmer que l’outil a été exécuté.


## Version conteneurisée

La solution précédente est idéale lorsque le SDK .NET est installé et que toutes les dépendances sont en place. Toutefois, si vous souhaitez partager la solution ou l’exécuter dans un autre environnement, vous pouvez utiliser la version conteneurisée.

1. Démarrez Docker et assurez-vous qu’il est en cours d’exécution.
1. Dans un terminal, accédez au dossier `03-GettingStarted\samples\csharp\src` 
1. Pour créer une image Docker locale du service de calculatrice, exécutez :
   ```bash
   docker build -t mcp-calculator .
   ``` 

La publication d’une image est facultative et nécessite un registre ainsi que les autorisations appropriées.
L’exemple local ne nécessite aucun téléversement.

## Utiliser la version Docker avec la configuration héritée

Les exemples `servers` et `envFile` suivants sont gérés par l’éditeur et ne constituent pas une
configuration Copilot native. Pour une nouvelle session Copilot, ajoutez la commande
`docker run --rm -i mcp-calculator` à l’aide de **MCP: Add Server** à la place.

1. Dans le fichier `.vscode/mcp.json`, remplacez la configuration du serveur par ce qui suit :
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   L’option `--rm` supprime le conteneur après son arrêt, et `-i` garde
   l’entrée standard ouverte pour les messages MCP. Le dernier argument est l’image locale.

## Tester la version conteneurisée

Dans l’ancienne configuration gérée par l’éditeur, démarrez le serveur à l’aide de son
action **Start**. Dans une session Copilot, utilisez plutôt la commande configurée.
Demandez ensuite à la calculatrice d’effectuer une opération et examinez le résultat de l’outil.

## Dépannage

Si le serveur ne démarre pas, vérifiez le chemin du projet et le SDK .NET sélectionné.
Pour l’option conteneur, vérifiez que Docker est en cours d’exécution et que l’image locale
a été créée correctement.

## Vérifier votre compréhension

Pourquoi la commande Docker utilise-t-elle `-i` ? Cette option garde l’entrée standard ouverte pour les
messages MCP.

## Résumé

La calculatrice locale expose des outils d’arithmétique et de vérification des nombres premiers via stdio.

## Et ensuite

Continuez avec [votre premier client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->