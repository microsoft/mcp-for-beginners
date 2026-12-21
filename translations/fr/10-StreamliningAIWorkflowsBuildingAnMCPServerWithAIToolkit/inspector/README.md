# Inspecter les serveurs de l’atelier

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector est un client facultatif permettant de répertorier et d'appeler les
capacités d'un serveur. Utilisez-le avec [Labs 2–4](../README.md#learning-path) après
avoir installé l'environnement Python du module. Vous avez besoin d'Inspector **2.18.0**,
Node.js **26.14.0 LTS**, de Git et d'un accès au dépôt source et à npm.
Gardez Inspector séparé des dépendances d'exécution des serveurs Python.
Cette procédure utilise la source officielle à la révision immuable
`20660ba5501e9a2637f46301782fdb4c595cad7e`, taguée `2.18.0`.

Cette compilation à partir des sources évite de dépendre de la disponibilité dans le registre du
paquet Inspector correspondant. Si l’examen ou l’installation d’une dépendance échoue, résolvez le
problème avant de poursuivre plutôt que de remplacer Inspector par une version plus ancienne.

## Compiler la CLI officielle

Exécutez les commandes depuis le répertoire du Module 10 dans PowerShell. Si votre copie locale Windows
approche la limite de longueur maximale des chemins, utilisez plutôt un chemin de copie locale court :

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Prévoyez `2.18.0`. La révision de la source reste fixe. Les substitutions locales explicites de
dépendances conservent l’épinglage immuable de la source officielle de cross-spawn de l’atelier,
en version 7.1.1, ainsi que l’épinglage de shell-quote, et mettent minimatch à jour. La mise à jour du fichier de verrouillage, de portée restreinte,
consigne l’intégrité de leurs artefacts avant `npm ci`; conservez le
fichier de verrouillage local obtenu. Les installations désactivent les scripts de cycle de vie ; la compilation est
une étape explicite qui doit faire l’objet d’une revue. N’exécutez pas `npm audit fix` ni n’assouplissez les vérifications d’intégrité
pour faire réussir la configuration. Un audit échoué ou indisponible nécessite une revue, et non l’affirmation d’un résultat sans problème. Utilisez un registre npm approuvé si le registre officiel n’est pas
accessible.
accessible.

## Exercer les trois Labs avec stdio

Définissez `$python` sur l’[environnement de validation du module](../README.md#install-and-test-the-complete-module).
Exécutez les commandes depuis le Module 10, et non depuis ce répertoire de documentation `inspector` :

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

L’ère moderne utilise `server/discover`, et non `initialize`. Attendez-vous à ce que le résultat du navigateur
comprenne `MCP browser lesson` et à ce que le résultat météo indique
une météo synthétique pour Seattle. Inspector normalise les résultats de la CLI et peut omettre l’enveloppe du protocole contenant
`resultType: "complete"` ; les tests avec le SDK réel vérifient ce champ brut. L’exemple
Git/éditeur
répertorie intentionnellement les outils sans autoriser d’effets secondaires. Ses
[tests isolés](../lab4/code/github_mcp_server/README.md#debug-and-test)
effectuent le clonage réel d’un jeu de données temporaire et capturent le lancement de l’éditeur.

## Exercer Streamable HTTP

Démarrez un seul serveur à la fois à l’aide de sa commande `http` documentée. Dans un autre
terminal, revenez au Module 10 et définissez à nouveau `$inspector` et `$modern`, puis
exécutez :

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Répétez pour les serveurs du navigateur, de météo et Git/éditeur. Arrêtez chaque écouteur
avant de réutiliser son port. Examinez les en-têtes de routage et les métadonnées dans les
[tests HTTP avec le SDK réel](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py) ; une réponse HTTP 200 à elle seule
ne garantit pas la conformité au protocole.

## Interface web facultative et débogage visuel

La compilation limitée à la CLI ci-dessus n’inclut pas l’interface web ni le lanceur. Pour les compiler
à partir de la même source vérifiée, installez leurs sous-projets et exécutez les scripts de compilation
en amont :

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Ouvrez l’URL locale complète affichée par Inspector, y compris tout jeton. Gardez le
jeton et le proxy privés, connectez-vous au point de terminaison
de bouclage, répertoriez les fonctionnalités et appelez l’outil de fixture. Ne désactivez pas l’authentification d’Inspector et n’exposez pas le proxy au public.

Les substitutions web sont indépendantes de celles de la racine, car npm traite
ce répertoire comme un projet distinct. Si l’interface facultative n’est pas disponible,
utilisez les commandes CLI ci-dessus. Arrêtez le lanceur et le serveur lorsque vous avez terminé.

## Dépannage

- Si la révision source diffère, arrêtez-vous et vérifiez la balise et la source réseau.
- Si une installation ou un audit échoue, examinez l’erreur signalée concernant la dépendance ou le registre ;
  ne contournez pas les vérifications.
- Si le client ne peut pas se connecter en HTTP, vérifiez que le serveur est en cours d’exécution à l’
  URL indiquée et qu’aucun autre processus n’occupe le port.

Retournez au [Lab 2](../lab2/README.md), au [Lab 3](../lab3/README.md) ou au
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->