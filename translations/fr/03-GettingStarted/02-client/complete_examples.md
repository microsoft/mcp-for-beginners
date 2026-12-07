# Exemples de clients MCP autonomes

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ces exemples autonomes complètent le [tutoriel client](./README.md).
Choisissez un langage pour voir comment un client découvre un serveur et appelle ses outils.
Les exemples ne proposent pas tous les mêmes opérations.

## Ce que vous apprendrez

Identifiez le transport, démarrez un client et inspectez les résultats de ses outils.

## Prérequis

Terminez les leçons sur le [premier serveur](../01-first-server/README.md) et le
[premier client](./README.md). Installez l’environnement d’exécution du langage et
les dépendances répertoriées pour l’exemple choisi. Java se connecte à un serveur déjà
en cours d’exécution ; les autres exemples démarrent leur serveur via l’entrée et la
sortie standard (stdio).

## Clients disponibles

### 1. Client Java (`client_example_java.java`)

- **Transport** : HTTP avec flux
- **Serveur cible** : `http://127.0.0.1:8080/mcp`
- **Fonctionnalités** :
  - Découverte moderne et capacités du serveur
  - Liste des outils
  - Opérations de calculatrice (addition, soustraction, multiplication, division, aide)
  - Affiche les résultats des outils

**Pour l’exécuter :**

Le fichier déclare `SDKClient` et utilise le SDK Java moderne officiel 2.2.0.
Démarrez le premier serveur Java, puis compilez cette copie autonome avec Java 25
et Maven 3.9.16 depuis ce répertoire. Cet exemple PowerShell utilise un répertoire de
sortie temporaire sans remplacer le code source de la solution :

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Supprimez ce répertoire temporaire précis lorsque vous avez terminé.
La sortie inclut les outils disponibles et les résultats des opérations de la
calculatrice ainsi que de l’outil d’aide.

### 2. Client C# (`client_example_csharp.cs`)

- **Transport** : Stdio (entrée/sortie standard)
- **Serveur cible** : Le premier serveur .NET compilé, démarré avec `dotnet`
- **Fonctionnalités** :
  - Démarrage automatique du serveur via le transport stdio
  - Liste des outils
  - L’outil `add` (le SDK C# publie la méthode `Add` sous le nom `add`)
  - Extraction du résultat textuel depuis `CallToolResult`

**Pour l’exécuter :** utilisez le SDK .NET 10.0.404. Depuis ce répertoire, générez le serveur,
puis créez un projet console à côté de l’exemple :

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

La liste des outils et `Add 5 + 3 = Sum 8` apparaissent dans la sortie.
Choisissez un nouveau répertoire `csharp-example` afin de ne pas écraser les fichiers existants.

### 3. Client TypeScript (`client_example_typescript.ts`)

- **Transport** : Stdio (entrée/sortie standard)
- **Serveur cible** : Le serveur TypeScript de `01-first-server/solution/typescript`
- **Fonctionnalités** :
  - Liste des outils et outil `add`
  - Liste des modèles de ressources et lecture de `greeting://World`
  - Liste des prompts et prompt `review-code`
  - Ferme la connexion afin que le processus se termine

**Pour l’exécuter :** avec Node.js 26.14.0, le client démarre le serveur avec
`node build/index.js` ; exécutez-le donc depuis le projet TypeScript du premier serveur.
Vérifiez que `src/client_example_typescript.ts` n’existe pas avant la copie :

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

La sortie inclut `Add 5 + 3 = 8`, une ressource de salutation et le prompt de révision.
La copie reste dans le répertoire `src` du projet du premier serveur.

### 4. Client Python (`client_example_python.py`)

- **Transport** : Stdio (entrée/sortie standard)  
- **Serveur cible** : Le serveur Python de `01-first-server/solution/python`
- **Fonctionnalités** :
  - Modèle async/await pour les opérations
  - Découverte des outils et outils `add` et `subtract`
  - Liste des modèles de ressources et lecture de `greeting://World`

**Pour l’exécuter :** depuis ce répertoire, utilisez CPython 3.13.17 et un environnement virtuel
avec le SDK MCP Python installé. Consultez le
[guide du premier serveur Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

La sortie répertorie les outils, les résultats de l’addition et de la soustraction, ainsi qu’une salutation.
La représentation exacte des résultats structurés dépend du SDK.

## Principales différences entre les implémentations

| Langage | Transport | Démarrage du serveur | Exécution | SDK |
| --- | --- | --- | --- | --- |
| Java | HTTP avec flux | Externe | Synchrone | SDK MCP Java |
| C# | Stdio | Automatique | Async/await | SDK MCP .NET |
| TypeScript | Stdio | Automatique | Async/await | SDK MCP Node |
| Python | Stdio | Automatique | AsyncIO | SDK MCP Python |

## Vérifiez votre compréhension

Quel exemple nécessite de démarrer un serveur séparément ? Le client Java ; les clients
stdio démarrent leurs serveurs.

## Résumé

Ces clients illustrent la découverte et les appels d’outils via HTTP ou stdio.

## Étape suivante

Passez à la [leçon sur les clients LLM](../03-llm-client/README.md).

## Dépannage

### Problèmes courants

1. **Connexion refusée** : pour Java, vérifiez le serveur et le point de terminaison.
2. **Module introuvable** : installez le SDK MCP requis pour votre langage
3. **Accès refusé** : vérifiez les autorisations des fichiers pour le transport stdio
4. **Outil introuvable** : vérifiez que le serveur implémente les outils attendus

### Conseils de débogage

1. **Activez la journalisation détaillée** dans votre SDK MCP
2. **Consultez les journaux du serveur** pour repérer les messages d’erreur
3. **Vérifiez que les noms et signatures des outils** correspondent entre le client et le serveur
4. **Testez d’abord avec MCP Inspector** pour valider le fonctionnement du serveur

## Documentation associée

- [Tutoriel principal sur les clients](./README.md)
- [Exemples de serveurs MCP](../01-first-server/README.md)
- [MCP avec intégration LLM](../03-llm-client/README.md)
- [Documentation officielle MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->