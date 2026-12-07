# Tester localement les exemples .NET

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Elle utilise le SDK C# officiel 2.4.1.

## Ce que vous apprendrez

Utilisez cette référence facultative de niveau intermédiaire avec
[Tests et débogage](../../08-testing/README.md).
Elle fait partie de l'estimation de 45 à 90 minutes de cette leçon, hors configuration.
Vous compilerez les exemples, exécuterez une vérification locale sur cinq serveurs et distinguerez un
résultat d'outil d'un test avec un modèle en production.

## Prérequis

Terminez [Premier serveur .NET](../../01-first-server/solution/dotnet/README.md).
Pour revoir les clients, les outils et les transports, consultez
[Concepts de base](../../../01-CoreConcepts/README.md).
Utilisez un clone complet du dépôt, PowerShell 7 et le
[SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Le runtime seul ne peut pas compiler les exemples.

Si le SDK ne se trouve pas dans `PATH`, définissez `DOTNET_HOST_PATH` sur son exécutable `dotnet`
et `DOTNET_ROOT` sur son répertoire d'installation.

## Fonctionnement de la vérification

Un *test de fumée* vérifie quelques opérations essentielles de bout en bout. Celui-ci démarre
les assemblys Debug compilés (DLL), détecte les fonctionnalités de chaque serveur et
appelle ses outils. Un substitut local répond à la requête du modèle ; aucun identifiant
cloud n'est nécessaire.

## Compiler et exécuter

### Étape 1 : Compiler les exemples

À la racine du dépôt, exécutez ce bloc PowerShell :

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Étape 2 : Exécuter le test de fumée

Dans le même terminal, exécutez :

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Les deux dernières lignes d'une exécution réussie sont :

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Si PowerShell ne trouve pas de SDK, exécutez `& $dotnet --list-sdks` et recherchez
`10.0.404`. Si une DLL est manquante, relancez l'étape 1 depuis la racine du dépôt :
le lanceur recherche `bin/Debug/net10.0`, et non une compilation Release.

## Ce que couvrent les tests

Le client demande `2026-07-28` sans revenir à une version antérieure.
Il utilise `server/discover` pour découvrir les capacités de chaque serveur, `tools/list`
pour répertorier ses outils et `tools/call` pour appeler chacun d'eux. Les tests vérifient aussi
les types de résultats, les informations de cache, l'ordre reproductible et l'erreur de version
non prise en charge (`-32022`). Les requêtes HTTP contiennent leurs propres informations de routage ;
elles n'ont pas besoin d'une ancienne négociation d'initialisation ni d'un en-tête de session.

Les tests unitaires arithmétiques vérifient directement la calculatrice, notamment les nombres premiers
et la division par zéro. Le client de base doit afficher `Result: Sum 4`. Pour le client de modèle,
le substitut demande l'appel de `add` ; sans approbation interactive,
le client rejette l'appel avant de l'envoyer au serveur MCP.

Le lanceur compile également le véritable `02-client/client_example_csharp.cs`
dans un projet temporaire et l'exécute avec le vrai serveur stdio.

Trois vérifications de contrat précisent le comportement du SDK que pourrait modifier une mise à niveau.
Chacune exécute un serveur et un client en processus et lit le JSON transmis sur le réseau :

- **Version de protocole imposée.** Un client dont `McpClientOptions.ProtocolVersion` vaut
  `2026-07-28` envoie cette version dans le `_meta` de chaque requête. Face à un serveur
  qui ne prend en charge que `2025-11-25`, il échoue au lieu de revenir à
  `initialize`.
- **Sortie structurée nullable.** Un membre `null` exigé par le schéma de sortie de l'outil
  est écrit comme `null`, et un résultat scalaire `null` est
  accepté. Un schéma qui n'autorise pas `null` le rejette.
- **Contenu annoté.** Le contenu `annotations` (public et priorité) et
  le `icons` du lien de ressource font un aller-retour. Un rôle de public inconnu est rejeté.

Les vérifications nullable et annotée échouent avec le SDK C# 2.4.0, qui a supprimé
les membres `null` requis et renvoyait `-32603` pour le contenu annoté. La version
2.4.1 a corrigé ces deux problèmes.

Ces serveurs annoncent des outils, et non des ressources ou des invites. La suite ne
vérifie pas les appels cloud en production, Docker, le déploiement, les éditeurs interactifs ni
la publication native anticipée (la création d'un exécutable autonome).
Aucun identifiant ni service payant n'est nécessaire.

## Vérifications avec l'interface CLI Inspector

Pour inspecter vous-même un résultat individuel, utilisez Node.js 26.14.0 LTS et
[Inspector 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0).
Cette étape facultative est distincte des tests du SDK.

Transmettez `--protocol-era modern` pour tester le protocole de cette leçon. Lancez une
DLL compilée plutôt que `dotnet run` afin que la sortie de compilation n'apparaisse pas
sur la connexion. Si votre registre ne propose pas la version épinglée d'Inspector,
utilisez la version source correspondante plutôt qu'une version plus ancienne.

Suivez le [guide de compilation depuis les sources d'Inspector](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
jusqu'à la vérification de version. Dans cette session PowerShell, `$inspector` contient
le chemin absolu du fichier CLI compilé. Revenez à la racine de ce dépôt,
puis répertoriez les outils du premier serveur et appelez `add` :

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

La liste contient `add` ; l'appel renvoie le texte `Sum 6`. Pour HTTP, démarrez d'abord l'exemple
HTTP et remplacez les arguments de l'exécutable et de la DLL par
`http://127.0.0.1:3001/mcp --transport http`. Utilisez le nom d'outil `add_numbers` ;
le texte de son résultat est `6`. La sortie JSON de la CLI enveloppe les données de l'outil dans `result`.
Ces commandes ne vérifient pas l'interface interactive d'Inspector.

## Analyse des dépendances natives

Pour vérifier les projets et les packages dont ils dépendent, utilisez la même
session PowerShell qu'à l'étape 1 :

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Examinez la sortie de l'analyseur ainsi que son code de sortie. Une commande réussie peut
tout de même signaler des packages vulnérables ; une source d'avis indisponible ne constitue pas
une analyse sans problème.

## Vérifiez votre compréhension

Pourquoi l'appel simulé du modèle n'exécute-t-il pas l'outil ? Le test s'exécute sans
approbation interactive, le client rejette donc l'appel proposé.

## Résumé et étape suivante

Les vérifications locales connectent un vrai client aux exemples sans appeler de
modèle en production. Revenez à [Tests et débogage](../../08-testing/README.md) pour
choisir une vérification pour votre propre serveur.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->