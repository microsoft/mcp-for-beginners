# Exécuter cet exemple

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) avec le SDK C# officiel 2.4.1.

Exécutez un client .NET qui connecte un modèle à un serveur de calculatrice local.

## Ce que vous allez apprendre

Convertir les outils MCP en définitions d’outils pour le modèle et exécuter un outil sélectionné.

## Prérequis

> [!NOTE]
> Déployez un modèle actif tel que `gpt-5.1` dans Microsoft Foundry et configurez
> son point de terminaison, sa clé API et son nom de déploiement.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Utilisez le [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Utilisez un clone complet du dépôt et exécutez les commandes depuis ce répertoire. Les requêtes adressées
au fournisseur peuvent entraîner des frais. L’invite d’arithmétique fixe et les définitions d’outils
sont envoyées au fournisseur du modèle ; utilisez des exemples non sensibles si vous les modifiez.
Les arguments des appels d’outils sont affichés ; vérifiez la sortie avant de la partager.

Le client MCP fixe la version du protocole `2026-07-28` afin que la découverte et les métadonnées propres à chaque requête ne reviennent pas silencieusement à une négociation héritée. Le client OpenAI appelle directement le modèle ; cet exemple n’utilise pas l’échantillonnage MCP initié par le serveur.

## Générer le serveur

Le client démarre le serveur .NET compilé depuis `02-client/solution/server` ; générez-le donc d’abord :

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Installer les bibliothèques

```sh
dotnet restore
```

Cela installe le client .NET OpenAI et le SDK Model Context Protocol.

## Exécuter

```sh
dotnet run
```

Avec un modèle qui sélectionne l’outil `add`, vérifiez son nom et ses arguments, puis
saisissez `y` pour approuver. Un refus ou une entrée non interactive entraîne un échec sécurisé. La sortie
peut ressembler à ce qui suit ; le choix et la réponse du modèle peuvent varier.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Le client répertorie les outils du serveur, fournit leurs définitions au modèle
et affiche le résultat lorsque le modèle sélectionne un outil. Cet exemple ne renvoie pas
le résultat de l’outil au modèle pour obtenir une autre réponse.

## Tester sans identifiants cloud

À partir d’un clone complet du dépôt, suivez [les instructions de test .NET](../../../tests/dotnet/README.md). La suite démarre un point de terminaison local de modèle simulé, vérifie la définition d’outil générée et confirme qu’un appel d’outil non interactif est rejeté. Elle n’effectue aucun appel cloud et ne nécessite aucun identifiant.

L’exécution sur Microsoft Foundry nécessite des identifiants et un déploiement actif.
La simulation ne vérifie ni l’autorisation cloud ni la disponibilité du modèle.

## Résolution des problèmes

Si le client ne parvient pas à démarrer son serveur, vérifiez que `dotnet build` s’est exécuté correctement dans
le répertoire du serveur. En cas d’erreurs du fournisseur, vérifiez le point de terminaison, le nom du déploiement
et la clé API dans le même terminal ; ne partagez pas la clé.

## Vérifier votre compréhension

La simulation hors ligne vérifie-t-elle l’accès à votre déploiement cloud ? Non. Elle teste le
client et le serveur MCP sans effectuer de requête cloud.

## Résumé

Le client fournit les définitions des outils MCP au modèle et appelle le serveur.

## Étape suivante

Continuez avec [l’utilisation d’un serveur dans VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->