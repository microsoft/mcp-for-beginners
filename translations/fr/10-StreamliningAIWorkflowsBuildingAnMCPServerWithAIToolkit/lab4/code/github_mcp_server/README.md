# Serveur MCP de flux de travail GitHub

Découvrez l'autorisation explicite pour le clonage Git et le lancement d'éditeurs.
Cette leçon cible [la spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez CPython **3.13.17**, le SDK MCP **2.3.0**, debugpy **1.8.22** en option,
et Inspector **2.17.0** en option. Ces outils pédagogiques locaux ne constituent pas un
service de production authentifié.

Ce document accompagne l'exécution de [Lab 4](../../README.md). Le serveur expose
deux outils, mais l'opérateur doit explicitement autoriser leurs effets secondaires.
Une liste d'autorisation est l'ensemble des URL de dépôts que l'opérateur autorise.

## Installer et exécuter

Depuis ce répertoire dans PowerShell :

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Le point de terminaison est `http://127.0.0.1:3001/mcp`. Pour les clients stdio, utilisez le même
interpréteur avec `src\__init__.py stdio`. Les deux outils sont répertoriés immédiatement,
mais leurs effets secondaires sont refusés tant que l'opérateur n'a pas configuré les autorisations.
Arrêtez le serveur HTTP avec Ctrl+C lorsque vous avez terminé.

Pour uv, définissez `UV_PROJECT_ENVIRONMENT` sur un chemin dédié court, tel que
`$env:TEMP\mcp10-github-uv`. Pour la résolution transitive enregistrée dans le dépôt, exécutez
`uv sync --frozen --extra dev
--python 3.13.17`, puis `uv run --frozen python src/__init__.py http`.
Consultez les [notes de configuration et de plateforme du module](../../../README.md#install-and-test-the-complete-module).

## Autoriser un flux de travail spécifique

Arrêtez le serveur avant de modifier son environnement. Dans votre propre terminal,
sélectionnez un espace de travail dédié existant qui n'est pas la copie de travail du programme.
Utilisez un dépôt GitHub HTTPS que vous êtes autorisé à lire :

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Créez vous-même `C:\mcp-workshop` au préalable ; le serveur ne choisira pas d'espace de travail
à votre place. Sur macOS/Linux, utilisez le chemin absolu natif de l'exécutable VS Code, et non
un wrapper shell. Insiders utilise `MCP_VSCODE_INSIDERS_EXE` et l'argument d'outil
`use_insiders: true`.

| Outil | Arguments | Résultat structuré en cas de réussite |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Dossier et URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Dossier et éditeur |

Utilisez une URL exacte figurant dans la liste d'autorisation et un nouveau dossier cible relatif pour le clonage.
Le lancement de l'éditeur prend un dossier relatif existant et `use_insiders` en option.
Plusieurs URL de dépôts approuvées peuvent être séparées par des virgules. Les jokers,
les identifiants dans les URL, les URL Git locales et les hôtes arbitraires ne sont pas acceptés.
Les sous-modules ne sont pas clonés récursivement. Les arguments de dossier doivent se résoudre strictement
à l'intérieur de l'espace de travail. N'accordez pas aux utilisateurs locaux non fiables un accès en écriture à cet
espace de travail : les vérifications de chemin ne constituent pas un bac à sable contre les modifications simultanées du système de fichiers.

Testez d'abord la découverte et le comportement de refus avec les
[instructions partagées d'Inspector](../../../inspector/README.md). Un véritable clonage
nécessite l'approbation de l'opérateur et un accès réseau. Un résultat d'outil confirmant le
lancement de l'éditeur ne prouve pas que son interface graphique s'est affichée ni que le projet est digne de confiance.
Examinez le code cloné et utilisez Workspace Trust de VS Code avant d'activer les extensions,
les tâches ou les scripts du projet.

## Déboguer et tester

Arrêtez le serveur et démarrez-le sous debugpy :

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Dans VS Code, sélectionnez l'environnement et connectez Python Debugger au port 5678.
Connectez le client MCP séparément ; aucun profil de lancement Toolkit automatique n'existe.

Pour tester les outils sans actions externes sur GitHub ou le bureau, utilisez l'
[environnement de validation à la racine du module](../../../README.md#install-and-test-the-complete-module).
Depuis le répertoire du module :

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Les tests utilisent un dépôt Git temporaire, un processus d'éditeur capturé et une véritable
invocation d'outil MCP. Ils ne clonent rien depuis GitHub, ne modifient pas la copie de travail du programme,
et ne lancent pas réellement d'éditeur.

## Limites du déploiement

HTTP est lié à l'interface de bouclage avec une liste d'autorisation Host/Origin exacte. Définissez `PORT` pour la modifier
et mettez à jour toutes les URL des clients. Ne publiez pas le serveur sans authentification.
Préférez stdio pour les applications de bureau. Une utilisation en production nécessite les
[contrôles d'autorisation et d'isolation](../../../README.md#connect-and-deploy-safely)
décrits dans la présentation du module.

## Dépannage

- Si le clonage est refusé, vérifiez que l'URL correspond exactement à une entrée de
  `MCP_ALLOWED_REPOSITORIES` et que `MCP_WORKSPACE` existe. Redémarrez le
  serveur après avoir modifié les variables d'environnement.
- Si la cible existe déjà, choisissez un autre dossier relatif. Après un
  délai d'attente, examinez toute cible partielle avant de réessayer.
- Si le lancement de l'éditeur est refusé, confirmez votre approbation, `MCP_ALLOW_EDITOR`,
  le chemin de l'exécutable natif et l'existence du dossier. Une tentative de lancement
  ne prouve pas qu'une fenêtre d'éditeur s'est ouverte.
- Si le port 3001 est occupé, arrêtez l'autre serveur ou définissez `PORT` et mettez à jour l'
  URL du client.

Retournez à [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->