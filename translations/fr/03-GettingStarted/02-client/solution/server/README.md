# Serveur de calculatrice pour le client .NET

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) avec le SDK C# officiel 2.4.1.

Créez le serveur de calculatrice utilisé par le client .NET.

## Ce que vous allez apprendre

Démarrer un serveur stdio et le connecter au client associé.

## Prérequis

Utilisez le [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) et un clone complet du dépôt.
Consultez la [première leçon sur le client](../../README.md).

## Compiler et exécuter

Depuis ce répertoire :

```shell
dotnet build
dotnet run --no-build
```

Le serveur attend les requêtes stdio et consigne les journaux sur stderr. Le SDK gère la découverte, les métadonnées de protocole par requête et les enveloppes de résultat. Son outil `add` prend des arguments entiers `a` et `b` ; `a=2, b=4` renvoie `Sum 6`.

Le [client de base](../dotnet/README.md) démarre automatiquement le serveur compilé. Ne laissez pas un processus serveur distinct en cours d'exécution.

## Tester

Depuis la racine du dépôt, suivez [les instructions de test .NET](../../../tests/dotnet/README.md). La suite utilise un client `2026-07-28` strict pour découvrir le serveur, répertorier et appeler `add`, et vérifier les erreurs de version non prise en charge sans poignée de main d'initialisation.

## Dépannage

Si le client ne parvient pas à démarrer le serveur, exécutez `dotnet build` dans ce répertoire
et vérifiez que le SDK .NET 10 est sélectionné.

## Vérifier votre compréhension

Avez-vous besoin d'un processus serveur distinct pour le client .NET ? Non. Le client
démarre automatiquement le serveur compilé.

## Résumé

Le client associé lance ce serveur compilé en tant que sous-processus.

## Étape suivante

Exécutez le [client .NET de base](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->