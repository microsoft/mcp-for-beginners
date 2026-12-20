# Calculatrice C# sur HTTP

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) avec le SDK C# officiel 2.4.1.

Utilisez le [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) et un clone complet du dépôt. Un SDK est un ensemble d’outils et de
bibliothèques permettant de créer des logiciels. Le test automatisé partage un utilitaire avec
le module 03, donc copier uniquement ce répertoire ne suffit pas.

Il s'agit d'une option dans la [leçon d'implémentation pratique](../../README.md),
estimée à 60–120 minutes, hors configuration et téléchargements. Terminez d'abord la
leçon du [premier serveur](../../../03-GettingStarted/01-first-server/README.md)
et apprenez à exécuter un projet .NET.
Vous exécuterez la calculatrice via HTTP, appellerez ses outils et identifierez les
contrôles supplémentaires nécessaires à l'accès à distance.

Contrairement à un serveur lancé via l'entrée/sortie standard (`stdio`), cet exemple
écoute localement via HTTP. Un transport réseau ne rend pas à lui seul un serveur
sûr à exposer à distance.

Le `src/Calculator` projet réutilise les outils arithmétiques de l’exemple précédent
et ajoute `next_five_prime_numbers`. Il utilise `ModelContextProtocol.AspNetCore`
pour gérer les requêtes HTTP. Sa fonction auxiliaire de vérification de primalité est privée plutôt que d’être
exposée comme outil. L’outil de recherche des nombres premiers accepte des valeurs de départ allant jusqu’à 1 000 000 ;
pour les valeurs supérieures, il renvoie une erreur d’outil. Pour les entrées négatives, la recherche commence à 2.
Chaque requête vérifie au plus 1 000 candidats et prend en charge l’annulation, de sorte que
les entrées extrêmes ne peuvent pas déclencher une recherche sans fin.

Les projets [Aspire](https://aspire.dev/get-started/what-is-aspire/)
orchestrent le serveur local et fournissent un tableau de bord. Aspire n'est pas nécessaire
pour exécuter directement la calculatrice.

La découverte permet à un client de savoir ce que le serveur prend en charge. Le SDK gère
la découverte et les requêtes indépendantes : chaque requête transporte les détails du protocole et
les en-têtes HTTP `Mcp-Method`/`Mcp-Name` requis. Un en-tête est une information
jointe à une requête HTTP. Le protocole actuel n'établit pas de
session au niveau de la connexion.

## Compiler et tester sans Azure

Depuis la racine du dépôt :

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Les tests vérifient les calculs arithmétiques et utilisent un client SDK officiel via HTTP en boucle locale,
qui reste sur votre machine. Ils découvrent le serveur, répertorient et appellent chaque
outil, et vérifient les erreurs et les en-têtes HTTP. Ils vérifient également les champs de cache, qui
indiquent si un client peut réutiliser un résultat. Le serveur n'expose ni
ressources ni invites.

La suite lance `Calculator` directement, puis démarre l’AppHost Aspire et
répète les vérifications via l’adresse HTTP qui lui a été attribuée.

Si vous utilisez un SDK portable, définissez `DOTNET_HOST_PATH` sur son exécutable, `DOTNET_ROOT` sur son répertoire d’installation, puis ajoutez ce répertoire au début de `PATH` du processus en cours. Les processus enfants d’Aspire invoquent `dotnet` ; `DOTNET_ROOT` seul ne sélectionne pas l’exécutable du SDK. Ne modifiez pas `PATH` à l’échelle de la machine.

Résumé attendu :

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Pour exécuter uniquement la calculatrice sans Aspire, utilisez cette commande depuis ce répertoire :

```shell
dotnet run --project src/Calculator --launch-profile http
```

L’adresse par défaut est `http://127.0.0.1:5058/mcp`. Le serveur n’accepte que
les noms d’hôte et adresses locaux configurés. Un en-tête `Origin` identifie le
schéma, l’hôte et le port de la page à l’origine d’une requête du navigateur. Une requête
peut omettre `Origin` ; si elle le fournit, il doit correspondre au schéma et à
l’adresse de la requête. Il s’agit d’une démo locale non authentifiée. Avant un déploiement distant, ajoutez
une autorisation et
une politique d’origine appropriée. Définissez `AllowedHosts` sur le nom d’hôte de votre déploiement
plutôt que sur `*`.

Gardez le terminal ouvert pendant les tests et appuyez sur Ctrl+C pour arrêter le serveur. Si
le port est occupé, arrêtez l’autre processus ou configurez un autre
port de bouclage, puis utilisez ce même port dans votre client. Si la compilation signale
une erreur de SDK, consultez `dotnet --list-sdks` pour connaître le SDK requis.

## Démarrer le serveur localement

1. Dans un terminal, accédez au répertoire `04-PracticalImplementation/samples/csharp`.
1. Exécutez la commande suivante pour démarrer le serveur :

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Le profil `http` ne nécessite aucun certificat HTTPS. Pour utiliser plutôt le profil `https` par défaut, faites d’abord confiance au certificat de développement .NET avec `dotnet dev-certs https --trust`.

1. Ouvrez le tableau de bord Aspire à l’aide du lien de connexion affiché dans le terminal.
   Dans la liste **Resources**, notez l’URL du point de terminaison de `calc-mcp`. Le port
   peut différer de celui du serveur autonome.

   ![Capture d’écran du tableau de bord Aspire montrant la calculatrice en cours d’exécution et son point de terminaison.](../../../../../translated_images/fr/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Tester le Streamable HTTP avec MCP Inspector

Utilisez [Node.js 26.14.0](https://nodejs.org/) et le
[CLI Inspector compilé à partir des sources](../../README.md#inspector-cli-setup). Avec la
calculatrice autonome en cours d’exécution, ouvrez un deuxième terminal PowerShell, définissez
`INSPECTOR_CLI` comme décrit dans cette configuration, et exécutez :

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

La liste contient cinq outils ; l’appel initial renvoie `[11,13,17,19,23]`.
Utilisez le véritable point de terminaison du tableau de bord et ajoutez `/mcp` si vous testez Aspire
à la place. Si la connexion échoue, vérifiez que le serveur est en cours d’exécution et que le
port correspond.

## Tester avec GitHub Copilot Chat dans VS Code

Une fois le serveur autonome en cours d’exécution, sélectionnez l’environnement Copilot dans VS Code.
Exécutez **Chat : Ouvrir les personnalisations**, sélectionnez **Serveurs MCP**, puis **Ajouter un serveur**.
Choisissez un serveur HTTP et saisissez `http://127.0.0.1:5058/mcp`. Choisissez la
destination `.mcp.json` à la racine de l’espace de travail lorsqu’elle est proposée, ou **Global** >
**Copilot Global** pour votre configuration personnelle.

Vous pouvez également ajouter cette entrée à l’objet `mcpServers` à la racine de l’espace de travail
`.mcp.json` ou à votre configuration utilisateur Copilot. Conservez toutes les entrées existantes ;
consultez la [référence de configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pour connaître l’emplacement des fichiers et la configuration :

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

L’ancien `.vscode/mcp.json` utilise le format `servers` géré par l’éditeur pour
la compatibilité locale ; les définitions admissibles peuvent être transférées à Copilot, mais
l’environnement d’exécution de Copilot ne lit pas directement ce fichier.

Dans le chat, demandez « 3 nombres premiers après 6780 » et approuvez l’appel d’outil si
vous y êtes invité. Vérifiez les valeurs renvoyées : l’outil renvoie cinq nombres premiers, donc
l’assistant doit sélectionner les trois premiers. Si l’outil n’est pas disponible, vérifiez
que le serveur est en cours d’exécution et consultez son état dans **Serveurs MCP**.
Ajouter une configuration ne confirme pas à elle seule qu’un appel d’outil fonctionne.
Vous pouvez aussi demander sept nombres premiers après 111, ou demander comment partager 24 bonbons
équitablement entre trois enfants, puis examiner quels outils l’assistant utilise.

## Envisager un déploiement Azure

Les tests locaux ne déploient pas sur Azure et n'effectuent pas d'appels actifs au cloud. Le déploiement
peut entraîner des frais. Configurez l'autorisation avant de rendre cette démonstration publiquement
accessible, et vérifiez séparément le comportement du cloud.

Le `azure.yaml` inclus décrit un déploiement Azure Container Apps, mais
l’exemple local ne fournit pas d’authentification ni d’autorisation à distance.
Ne le publiez pas tel quel et n’utilisez pas une URL de déploiement d’exemple comme la vôtre. Suivez
la [liste de vérification du déploiement à distance](../../README.md#secure-a-remote-deployment),
configurez et vérifiez les contrôles d’accès, et prévoyez le nettoyage des ressources avant
le provisionnement.

## Et après ?

**Vérification :** Une adresse HTTP autorise-t-elle un appelant à utiliser ces outils ? Non.
HTTP transporte les requêtes ; un serveur accessible à distance doit également
authentifier les appelants et autoriser leurs opérations.

Le serveur HTTP expose localement des outils arithmétiques ; HTTP seul ne les sécurise pas
pour les utilisateurs distants. Revenez à l’[exercice de la leçon](../../README.md#exercise)
ou poursuivez avec les [bonnes pratiques](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->