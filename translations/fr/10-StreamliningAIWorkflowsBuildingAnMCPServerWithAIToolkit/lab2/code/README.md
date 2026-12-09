# Exemple d’agent navigateur

Utilisez CPython **3.13.17**, le SDK MCP **2.3.0**, Playwright **1.65.2**,
le SDK OpenAI **3.59.0** et, en option, debugpy **1.8.22**.
Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Le serveur encapsule directement Playwright au lieu de démarrer un serveur MCP externe
dont la version n’est pas fixée.

Ceci est le complément exécutable du [Lab 2](../README.md). Il démarre un serveur MCP
pour une page incluse et un client qui appelle son unique outil en lecture seule.
Installez Python 3.13.17 avant d’exécuter les commandes ci-dessous.

## Installer et exécuter

Depuis ce répertoire dans PowerShell :

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Par défaut, aucune information d’identification n’est requise et le transport stdio est utilisé. Le client découvre explicitement le serveur,
affiche le protocole `2026-07-28` et renvoie un résumé de la page avec le titre
`MCP browser lesson` et trois titres. Chromium accède à
`https://lesson.invalid/`, mais Playwright traite cette requête à partir de
`lesson.html` ; toutes les autres requêtes réseau sont interrompues.

Pour uv, définissez `UV_PROJECT_ENVIRONMENT` sur le chemin dédié court
`$env:TEMP\mcp10-browser-uv` avant la synchronisation. Exécutez ces commandes :

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Consultez les
[notes d’installation et de plateforme du module](../../README.md#install-and-test-the-complete-module).

## Utiliser Streamable HTTP

Dans un terminal, revenez au répertoire de cet exemple et définissez `$python` sur l’interpréteur
de l’environnement créé. Pour pip :

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Pour uv, définissez l’environnement du projet sur le même chemin que celui utilisé pour `uv sync` :

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Démarrez le serveur :

```powershell
& $python .\browser_server.py http
```

Dans un deuxième terminal, revenez au répertoire de cet exemple et définissez `$python` sur
l’interpréteur de l’environnement créé. Pour pip :

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Pour uv, définissez l’environnement du projet sur le même chemin que celui utilisé pour `uv sync` :

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Démarrez ensuite le client avec l’un ou l’autre environnement :

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` modifie à la fois l’écouteur et la liste d’autorisation Host/Origin. Mettez également à jour l’URL du client.
Le serveur se lie uniquement à l’interface de bouclage ; n’exposez pas publiquement ce
serveur pédagogique sans authentification. Arrêtez-le avec Ctrl+C lorsque vous avez terminé.

## Inférence Microsoft Foundry facultative

Utilisez un déploiement existant prenant en charge les outils. Le point de terminaison doit être l’URL de base HTTPS
de la ressource, et non une URL de projet ni une URL se terminant déjà par `/openai/v1/`.
Définissez les informations d’identification dans votre terminal ou dans un gestionnaire de secrets approuvé, jamais dans le système de gestion
du code source. Par exemple :

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Cette option active une inférence payante. Le client appelle l’
[API v1 de complétion de conversation](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
avec le nom de votre déploiement, des appels asynchrones, sans nouvelles tentatives automatiques d’inférence,
et une boucle d’outils limitée. Il n’utilise ni MCP Sampling ni un point de terminaison GitHub Models obsolète.
Signalez les erreurs du fournisseur au lieu de remplacer des informations d’identification manquantes
ou des déploiements indisponibles par un modèle codé en dur.

## Inspecter, déboguer et tester

Suivez les [instructions partagées d’Inspector](../../inspector/README.md) avec
`browser_server.py stdio` ou le point de terminaison HTTP. Appelez `inspect_lesson_page`
avec `{}`. Si Chromium est absent, l’outil renvoie une erreur : exécutez la commande d’installation du navigateur
au lieu de supposer qu’un navigateur système est compatible.

Pour les points d’arrêt Python, sélectionnez cet environnement virtuel dans VS Code et
lancez le script avec Python Debugger, ou exécutez :

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Connectez le débogueur au port 5678 et connectez le client séparément.
Aucun profil de débogage Toolkit préconfiguré n’est inclus.

Pour tous les tests, créez l’[environnement de validation à la racine du module](../../README.md#install-and-test-the-complete-module),
puis exécutez les commandes depuis le répertoire du module :

```powershell
& $python -m pytest -q tests
```

Cela couvre l’exécution réelle du navigateur, la découverte moderne via stdio/HTTP et les métadonnées
de protocole, les messages d’outils typés du fournisseur et les appels de fournisseur non valides. L’inférence
Foundry en direct et les hôtes visuels nécessitent une validation interactive distincte.

## Dépannage

- Si l’outil de navigateur indique que Chromium est manquant, exécutez
  `& $python -m playwright install chromium` dans le même environnement.
- Si la connexion HTTP échoue, démarrez d’abord le serveur, vérifiez l’URL et le port,
  puis arrêtez tout autre serveur utilisant ce port.
- Si `server/discover` expire, vérifiez la version de Python sélectionnée et
  l’environnement, et recherchez les erreurs du serveur. Un délai d’attente signifie que la découverte n’est pas
  terminée ; ne la considérez pas comme une exécution réussie et n’utilisez pas silencieusement un protocole
  plus ancien. Si stdio reste indisponible, essayez plutôt les
  [étapes Streamable HTTP locales](#use-streamable-http).
- Si `--model` signale des variables d’environnement manquantes, définissez les trois
  valeurs `AZURE_OPENAI_...` décrites ci-dessus. Vérifiez l’accès au déploiement et
  les détails des erreurs du fournisseur au lieu de placer des informations d’identification dans les fichiers source.

Retournez au [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->