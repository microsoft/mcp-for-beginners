# Serveur MCP météo

Découvrez les outils typés, les ressources et les prompts.
Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez CPython **3.13.17**, le SDK MCP **2.3.0**, debugpy facultatif **1.8.22**,
et Inspector facultatif **2.18.0**. Les données météorologiques sont un jeu de données déterministe,
et non une prévision en temps réel ; aucun compte météo externe n’est nécessaire.

Ceci est le complément exécutable du [Lab 3](../../README.md). Un outil exécute
la recherche météo, une ressource explique le jeu de données, et un prompt fournit à un
modèle une requête réutilisable.

## Installer et exécuter

Depuis ce répertoire dans PowerShell :

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Laissez le serveur en cours d'exécution. Son point de terminaison est `http://127.0.0.1:3001/mcp`.
Pour utiliser stdio à la place, exécutez `& $python .\src\__init__.py stdio` via un client MCP ;
stdout est réservé aux messages du protocole. Arrêtez le serveur HTTP avec
Ctrl+C lorsque vous avez terminé.

Pour uv, définissez `UV_PROJECT_ENVIRONMENT` sur un chemin court dédié tel que
`$env:TEMP\mcp10-weather-uv`. Pour utiliser la résolution transitive validée dans le dépôt, exécutez
`uv sync --frozen --extra dev
--python 3.13.17`, puis `uv run --frozen python src/__init__.py http`.
Consultez les [notes d'installation et de plateforme du module](../../../README.md#install-and-test-the-complete-module).

## Exercer toutes les fonctionnalités

Suivez la [configuration Inspector commune](../../../inspector/README.md) au lieu
d'installer l'ancien ensemble de dépendances Inspector 2.0. Il est facultatif et ne fait pas
partie des dépendances d'exécution du serveur.

| Opération | Entrée | Résultat attendu |
| --- | --- | --- |
| `server/discover` | Aucun argument | Inclut `2026-07-28` et l'identité du serveur |
| `tools/list` | Aucun argument | `get_weather` avec les schémas d'entrée et de sortie |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny` et une source de données synthétiques |
| `resources/read` | `weather://guide` | Explique les données du jeu de données |
| `prompts/get` | `weather_report`, Seattle | Mise en garde concernant les données synthétiques |

Répertoriez les ressources et les prompts avant de les lire. Les emplacements vides produisent un
résultat d'outil avec `isError: true` ; les ressources manquantes utilisent l'erreur JSON-RPC
`-32602`. Le SDK fournit les `resultType` requis, les métadonnées d'identité et
les indications de cache sans sérialisation personnalisée du protocole.

Pour Agent Builder, ajoutez manuellement le point de terminaison HTTP Streamable local et
sélectionnez un déploiement disponible de votre choix. Aucune configuration `.aitk` ni connexion automatique
n'est fournie. Un agent hébergé dans le cloud ne peut pas accéder à votre serveur local.

## Déboguer et tester

Arrêtez le listener existant, sélectionnez cet environnement dans VS Code et démarrez :

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Attachez Python Debugger à `127.0.0.1:5678`, définissez un point d'arrêt dans `get_weather`,
et connectez Inspector séparément. Aucun profil de lancement composé n'est préconfiguré.
Pour une validation automatisée, installez l'
[environnement de test à la racine du module](../../../README.md#install-and-test-the-complete-module),
puis exécutez depuis le répertoire du module :

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Les tests couvrent l'outil météo, la ressource et le prompt avec le SDK réel.
Le débogage visuel et les connexions à Agent Builder nécessitent une vérification interactive.

## Configurer HTTP en toute sécurité

Définissez `PORT` avant le démarrage pour choisir un autre port, puis mettez à jour l'URL du client.
Le serveur n'accepte que le Host/Origin correspondant sur l'interface locale. Il n'a pas
d'authentification : ne le publiez pas via un tunnel et ne le liez pas à une adresse publique.
Pour l'autorisation en production, TLS, l'isolation et les autorisations par utilisateur, consultez
la [limite de déploiement](../../../README.md#connect-and-deploy-safely).

## Dépannage

- Si le listener ne peut pas démarrer parce que le port 3001 est occupé, arrêtez l'autre
  serveur ou définissez `PORT` et mettez à jour l'URL de votre client.
- Si Inspector ne peut pas se connecter, vérifiez que le serveur est en cours d'exécution et que vous
  avez sélectionné HTTP pour l'URL locale ou stdio pour la commande Python.
- Si un outil signale un emplacement non valide, fournissez une chaîne non vide d'au plus
  120 caractères. Une ressource manquante est une erreur de protocole, pas une donnée météo.

Retournez au [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->