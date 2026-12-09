# Client de calculatrice .NET

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) avec le SDK C# officiel 2.4.1.

Exécutez un client qui démarre un serveur de calculatrice .NET local.

## Ce que vous allez apprendre

Découvrez le serveur et appelez son outil d'addition via stdio.

## Prérequis

Utilisez le [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Utilisez un clone complet du dépôt et exécutez les commandes depuis ce répertoire.
Consultez la [première leçon sur les clients](../../README.md).

Le client épingle `McpClientOptions.ProtocolVersion` à `2026-07-28`, ce qui empêche le repli sur une négociation héritée. Le SDK découvre le serveur et envoie les métadonnées de version et de capacités avec chaque requête.

## -1- Compiler le serveur

Le client démarre le serveur compilé depuis le projet frère
[server](../server/README.md), il faut donc d'abord le compiler :

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Installer les dépendances

```bash
dotnet restore
```

## -3- Exécuter l'exemple

```bash
dotnet run
```

Le client répertorie l'outil `add` et indique `Result: Sum 4`. Les messages du journal du serveur
peuvent également apparaître sur stderr.

## Test automatisé

Depuis un clone complet du dépôt, suivez [les instructions de test .NET](../../../tests/dotnet/README.md). La suite exécute ce client et vérifie `Result: Sum 4` en plus des réponses du serveur au protocole.

## Dépannage

Si le client ne parvient pas à démarrer le serveur, compilez le projet frère `server` comme
indiqué ci-dessus et vérifiez la version du SDK. Exécutez ensuite le client depuis ce répertoire.

## Vérifiez votre compréhension

Pourquoi compiler le serveur d'abord ? Ce client démarre l'assembly compilé du serveur.

## Résumé

Le client lance le serveur, découvre son outil et l'appelle.

## Et ensuite

Continuez avec la [leçon sur le client LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->