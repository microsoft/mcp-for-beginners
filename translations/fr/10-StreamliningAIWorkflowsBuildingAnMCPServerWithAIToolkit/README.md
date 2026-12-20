# Créer des workflows MCP avec Microsoft Foundry Toolkit

Leçon précédente du parcours : [Module 07 : enseignements des premières adoptions](../07-LessonsfromEarlyAdoption/README.md).
Appliquez ses concepts MCP à un agent de navigateur, un serveur météo et un
workflow Git/éditeur autorisé.
Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Il s'agit d'une extension de niveau **intermédiaire** du parcours débutant. Suivez d'abord les
leçons précédentes sur les clients, serveurs et outils MCP. Chaque atelier prend
**45 à 90 minutes**, hors installation des logiciels, téléchargements et éventuel
approvisionnement cloud. Les ateliers s'appuient les uns sur les autres ; la page Inspector est une
référence facultative utilisée par les ateliers 2 à 4.

Un **agent** est une application qui utilise un modèle et des outils pour accomplir une
tâche. L'**hôte** exécute l'agent, un **client** MCP le connecte à un
**serveur**, et le serveur expose des fonctionnalités telles que des outils. Un outil effectue
une opération ; une ressource fournit des données ; un prompt fournit un modèle de message
réutilisable. Un **déploiement** est l'instance nommée d'un modèle chez votre fournisseur.
Par exemple, l'agent Python de l'atelier sur le navigateur est l'hôte, `mcp.Client` est le
client et l'adaptateur de navigateur est le serveur.
**stdio** connecte un client et un serveur locaux par l'entrée et la sortie standard.
Streamable HTTP utilise des requêtes HTTP à la place ; `127.0.0.1` est l'adresse de bouclage de
l'ordinateur actuel, et non une adresse réseau publique.

## Parcours d'apprentissage

| Atelier | Ce que vous apprendrez | Exemple exécutable |
| --- | --- | --- |
| [1 : Explorer les modèles et les agents](lab1/README.md) | Comparer les déploiements, concevoir des prompts et identifier la séparation entre l'hôte, le client et le serveur | Aucun serveur MCP dans cet exercice limité à l'interface |
| [2 : Connecter un agent de navigateur](lab2/README.md) | Découvrir les outils, automatiser Chromium et traduire les appels d'outils pour un fournisseur de modèles | [Adaptateur de navigateur et agent](lab2/code/README.md) |
| [3 : Créer un serveur météo](lab3/README.md) | Publier des outils, ressources et prompts typés ; déboguer stdio et HTTP | [Exemple météo](lab3/code/weather_mcp/README.md) |
| [4 : Automatiser un workflow de développement](lab4/README.md) | Autoriser le clonage GitHub et le lancement d'éditeurs ; tester sans écritures externes | [Exemple Git/éditeur](lab4/code/github_mcp_server/README.md) |

La [vidéo de l'atelier](https://youtu.be/r34Csn3rkeQ) et les captures d'écran d'origine
sont antérieures à cette migration. Utilisez le code et les commandes enregistrés dans le dépôt plutôt que de
reconstituer les anciens fichiers de modèle Toolkit.

## Versions et prérequis

La base reproductible est CPython **3.13.17**, SDK Python MCP **2.3.0**,
SDK Python OpenAI **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, et Inspector en option **2.18.0** avec Node.js **26.14.0 LTS**.
Les versions épinglées du fournisseur de modèles et de la bibliothèque de navigateur sont des versions disponibles testées,
et ne prétendent pas être les versions les plus récentes publiées.

Installez d'abord Python et Git. Pour les exercices visuels, installez VS Code,
les extensions Python et Python Debugger, ainsi que
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot est facultatif. Aucune ressource ni aucun identifiant Azure n'est nécessaire pour les
workflows navigateur/météo par défaut ou les tests automatisés.

**Microsoft Foundry** est le nom actuel du produit. Les libellés de l'interface Toolkit et
la disponibilité des fournisseurs dépendent de la version de l'extension et du compte. Le nom d'un
déploiement de modèle appartient à votre ressource ; ne le remplacez pas par un nom de modèle provenant
d'une ancienne capture d'écran. L'agent facultatif utilise
[l'API v1 d'Azure OpenAI dans Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
à l'adresse `/openai/v1/`, et non l'ancien point de terminaison GitHub Models ou une API de préversion datée.

## Installer et tester le module complet

Exécutez ces commandes PowerShell depuis ce répertoire. Un chemin court pour l'environnement virtuel
évite la limite historique de longueur maximale des chemins Windows dans la dépendance `pywin32`.
Utilisez un nouvel environnement plutôt que de réutiliser l'interpréteur d'un autre projet.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Vous devriez obtenir un nombre de tests non nul et aucun échec. L'exécution par défaut de l'agent lance
Chromium, parcourt une page fournie et affiche `resultType: "complete"` avec
`structuredContent.title` égal à `MCP browser lesson`. Elle ne fait pas appel à un modèle.
Sur macOS/Linux, utilisez `python3`, un chemin court tel que `/tmp/mcp10-env`, et
`bin/python` de cet environnement ; les prérequis système Linux de Playwright peuvent nécessiter
`python -m playwright install --with-deps chromium`.

Les fichiers de verrouillage enregistrés dans le dépôt indiquent les versions et les empreintes exactes des dépendances. Comme
alternative à pip, installez uv **0.13.10** et exécutez :

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Ces leçons s'exécutent depuis les sources et ne sont pas des distributions Python installées. Si un
hôte de paquets est indisponible, utilisez un miroir approuvé ou résolvez le
problème TLS ; ne désactivez pas la vérification des certificats. Consultez
[Configuration d'Inspector](inspector/README.md) pour sa méthode facultative de compilation depuis les sources.

### Modification des dépendances

Maintenez `pyproject.toml`, `uv.lock`, et `requirements.lock` à jour. Après une
modification intentionnelle des dépendances, utilisez la version documentée d’uv pour régénérer
les deux fichiers de verrouillage depuis ce répertoire :

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Mettez à jour la version de référence ci-dessus si nécessaire. Le workflow de validation Sample
vérifie que le manifeste est conforme à `uv.lock` et que les exigences vérifiées par hachage
correspondent à un export figé. Il teste ensuite les deux méthodes d'installation documentées
dans des environnements propres distincts, y compris les tests du client HTTP local/serveur
et le flux par défaut de l'agent de navigateur pour les pages locales. Ces vérifications ne
vérifient pas l'accès facultatif à un modèle en direct, la connexion à Azure ni les écritures externes sur GitHub.

## Comprendre la connexion

Dans ces exemples, la découverte permet à un client d'obtenir l'identité du serveur,
les versions prises en charge et ses fonctionnalités. Le client utilise
`Client(..., mode="2026-07-28")` suivi de
`client.session.send_discover("2026-07-28")`, valide la réponse typée,
puis l'adopte. Cela contourne le cache de découverte synthétique rempli par
le mode à version explicite. Il vérifie la version annoncée et ne revient jamais
à `initialize`. Le SDK 2.3.0 gère la version par requête, les métadonnées de capacités et
d'identité du client, les en-têtes HTTP `Mcp-Method`/`Mcp-Name`, l'identité du serveur,
les indications de cache et `resultType`. Chaque requête HTTP est autonome ; les
exemples n'utilisent pas `Mcp-Session-Id`, les SSE avec reprise ni un état de connexion implicite.

Les tests exercent les routes du SDK pour les outils, les ressources et les prompts. Ils utilisent
des données météo synthétiques, un dépôt Git local temporaire, un
appel d'éditeur capturé et des réponses simulées du fournisseur. Ils ne créent pas de dépôts
GitHub, n'ouvrent pas d'éditeur, ne déploient rien sur Azure et n'engendrent pas de frais liés aux modèles.

## Se connecter et déployer en toute sécurité

Privilégiez stdio pour les outils de bureau. HTTP écoute uniquement sur `127.0.0.1` ; sa liste d'autorisation
Host/Origin est activée. Un agent hébergé dans le cloud ne peut pas atteindre votre adresse de bouclage
locale. Les serveurs HTTP des ateliers n'ont pas d'authentification et ne sont pas des services
de production. Ne les exposez pas par des tunnels publics et ne remplacez pas l'adresse d'écoute
par `0.0.0.0` pour aller plus vite.

En production, mettez en place TLS, une autorisation MCP avec des jetons liés à une audience,
des autorisations d'outils par utilisateur, une liste explicite d'origines autorisées, des quotas, des délais d'expiration
et des workers isolés. Ne transmettez pas les identifiants du fournisseur aux serveurs MCP et
ne considérez pas le texte d'un serveur ou d'une page comme une autorisation d'effectuer des modifications. Consultez les
[bonnes pratiques de sécurité MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
avant le déploiement.

## Dépannage

- Si `python --version` n'est pas 3.13.17, installez cette version et recréez
  l'environnement avant d'installer le fichier de verrouillage.
- Si Chromium n'est pas installé, relancez la commande `playwright install chromium`
  avec le même interpréteur `$python` que celui utilisé pour exécuter l'agent.
- Si le port 3001 est déjà utilisé, arrêtez l'autre serveur avant de démarrer le
  suivant, ou définissez `PORT` et mettez à jour l'URL du client.
- Si `server/discover` expire, vérifiez la version de Python, l'environnement et les
  erreurs du serveur. L'exécution n'a réussi que lorsque la découverte est terminée.
- Un test utilisant une fixture ne prouve pas qu'un fournisseur réel, un clonage GitHub
  ou un hôte de bureau fonctionne. Suivez séparément les étapes facultatives en conditions réelles de chaque atelier.

## Étapes suivantes

Commencez par [l'atelier 1](lab1/README.md). Après l'atelier 4, passez au
[Module 11 : ateliers pratiques sur les serveurs MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->