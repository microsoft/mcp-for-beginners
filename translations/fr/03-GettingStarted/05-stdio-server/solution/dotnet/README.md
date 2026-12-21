# Serveur MCP stdio - solution .NET

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) avec le SDK C# officiel 2.4.1.

## Présentation

Cette solution communique par l’entrée et la sortie standard plutôt que d’ouvrir un écouteur HTTP. Le SDK implémente la découverte, les métadonnées de version et de capacités par requête, ainsi que les champs `resultType`.

## Ce que vous allez apprendre

Démarrer un serveur stdio et examiner ses quatre outils.

## Prérequis

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (environnement d’exécution 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) pour Inspector 2.18.0
- Connaissances de base de l’injection de dépendances .NET
- Consultez la [leçon sur stdio](../../README.md).

## Instructions d’installation

Exécutez ces commandes depuis ce répertoire.

### Étape 1 : Restaurer les dépendances

```bash
dotnet restore
```

### Étape 2 : Générer le projet

```bash
dotnet build
```

## Exécution du serveur

Le serveur stdio fonctionne différemment de l’ancien serveur basé sur HTTP. Au lieu de démarrer un serveur web, il communique par stdin/stdout :

```bash
dotnet run
```

**Important** : Le serveur semblera bloqué — c’est normal ! Il attend des messages JSON-RPC sur stdin.
Le serveur écrit les noms et les nombres fournis dans stderr. Utilisez des
exemples non sensibles et examinez les journaux avant de les partager.

## Tester le serveur

Pour les vérifications automatisées, suivez [les instructions de test .NET](../../../tests/dotnet/README.md) à partir d’un clone complet du dépôt. Elles fixent la version du protocole `2026-07-28` et testent la découverte ainsi que les quatre outils.

### Méthode 1 : Utiliser MCP Inspector (recommandé)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Cela va :
1. Lancer votre serveur en tant que sous-processus
2. Ouvrir une interface web pour effectuer des tests
3. Vous permettre de tester interactivement tous les outils du serveur

### Méthode 2 : Tests directs en ligne de commande

Affichez la liste des outils sans ouvrir l’interface interactive :

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Si votre registre npm ne contient pas la version épinglée d’Inspector, les
[instructions de test .NET](../../../tests/dotnet/README.md) expliquent comment le
compiler à partir du code source. Conservez `--protocol-era modern` pour éviter la valeur par défaut
héritée de l’interface en ligne de commande.

### Outils disponibles

Le serveur fournit les outils suivants :

- **add_numbers(a, b)** : Additionner deux nombres
- **multiply_numbers(a, b)** : Multiplier deux nombres
- **get_greeting(name)** : Générer un message de bienvenue personnalisé
- **get_server_info()** : Obtenir des informations sur le serveur

Les méthodes C# s’appellent `AddNumbers`, `MultiplyNumbers`, etc. ; le SDK MCP C# les publie en snake_case, utilisez donc ces noms lorsque vous appelez les outils.

### Tester avec Claude Desktop

Pour utiliser ce serveur avec Claude Desktop, ajoutez cette configuration à votre `claude_desktop_config.json` :

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Générez d’abord le projet et utilisez le chemin absolu vers la DLL compilée, car Claude
Desktop ne démarre pas le serveur depuis ce dossier. Cela permet également de ne pas envoyer
la sortie de génération dans le flux du protocole stdio.

## Structure du projet

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Choix du transport

Cette application console utilise `Host.CreateApplicationBuilder()` et `WithStdioServerTransport()`. Pour un service réseau, utilisez l’exemple distinct [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), qui utilise ASP.NET Core et `app.MapMcp()`.

**Remarque sur l’ancienne méthode :** HTTP+SSE est obsolète. Streamable HTTP reste pris en charge ; ce n’est pas le même transport que l’approche HTTP+SSE obsolète.

## Fonctionnalités de développement

- **Injection de dépendances** : prise en charge complète de l’DI pour les services et la journalisation
- **Journalisation structurée** : journalisation appropriée dans stderr avec `ILogger<T>`
- **Attributs d’outil** : définition claire des outils à l’aide des attributs `[McpServerTool]`
- **Prise en charge de l’asynchrone** : tous les outils prennent en charge les opérations asynchrones
- **Gestion des erreurs** : gestion des erreurs et journalisation sans interruption

## Conseils de développement

- Utilisez `ILogger` pour la journalisation (n’écrivez jamais directement dans stdout)
- Générez le projet avec `dotnet build` avant de le tester
- Testez avec Inspector pour un débogage visuel
- Toute la journalisation est envoyée dans stderr : `Program.cs` définit `LogToStandardErrorThreshold = LogLevel.Trace` sur le journaliseur de la console, dont la cible par défaut est stdout
- Le serveur gère les signaux d’arrêt gracieux

Cette solution illustre le transport stdio avec .NET et la spécification
MCP actuelle.

## Dépannage

Si Inspector ne parvient pas à démarrer le serveur, vérifiez que `dotnet build` s’est
terminé et que la DLL compilée existe au chemin indiqué ci-dessus.

## Vérifiez votre compréhension

Pourquoi les journaux du serveur doivent-ils être envoyés dans stderr ? stdout transporte les messages MCP vers le client.

## Résumé

Le serveur traite les appels d’outils par stdio sans ouvrir de port HTTP.

## Étape suivante

Continuez avec [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->