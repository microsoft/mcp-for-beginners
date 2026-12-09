# Premier serveur MCP en Python

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Créez un serveur local qui propose des outils arithmétiques et une ressource de salutation.
Le serveur utilise l'entrée et la sortie standard (stdio) pour échanger des
messages JSON-RPC structurés avec un client.

## Ce que vous apprendrez

Démarrez un serveur stdio et connectez un client à ses outils et à sa ressource.

## Prérequis

Utilisez CPython **3.13.17** et le SDK Python officiel **mcp==2.3.0**.

## Configuration et exécution

Depuis ce répertoire, créez et activez un environnement virtuel :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Sur macOS ou Linux, activez-le avec `source .venv/bin/activate` à la place.
Le serveur attend des messages JSON-RPC sur stdin ; un terminal inactif est normal.
Appuyez sur Ctrl+C pour l'arrêter. Pour essayer le client d'exemple, ouvrez un deuxième terminal,
activez le même environnement virtuel et exécutez la commande depuis ce répertoire :

```sh
python ../../../02-client/client_example_python.py
```

Le client démarre son propre serveur, le découvre, appelle `add` et `subtract`,
et lit `greeting://World`. Sa sortie inclut les résultats `8` et `6` ainsi que la
salutation `Hello, World!`. Il résout le chemin du serveur indépendamment de votre
répertoire courant. Arrêtez séparément le premier serveur lorsque vous avez terminé.

## Ce que vous allez apprendre

`MCPServer` déduit les schémas des outils à partir des annotations de type et enregistre un
modèle de ressource dynamique. Un schéma décrit les entrées attendues d'un outil ; un modèle de ressource
comprend une variable, telle que `{name}` dans `greeting://{name}`. Une annotation de
type, telle que `a: int`, déclare le type de valeur Python attendu. Le SDK gère
la découverte, les métadonnées de requête (les informations qui accompagnent une requête) et les erreurs.
Aucun adaptateur de flux de protocole personnalisé ni aucune négociation d'initialisation ne sont nécessaires.

Depuis la racine du dépôt, suivez les
[instructions de test Python communes](../../../tests/python/README.md).
Elles testent le serveur stdio réel, les deux outils, le modèle de ressource,
les arguments non valides, les listes déterministes, les indications de cache et les versions non prises en charge.

Modèle de référence : [premières étapes du SDK officiel](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Dépannage

Si le client ne parvient pas à importer `mcp`, activez l'environnement dans lequel vous avez installé
les dépendances. Si le serveur semble inactif, c'est normal jusqu'à ce qu'un client
envoie une requête via stdio.

## Vérifiez votre compréhension

Le client d'exemple a-t-il besoin du serveur que vous avez démarré dans le premier terminal ?
Non. Il démarre son propre processus serveur.

## Résumé

Le serveur fournit des outils arithmétiques et une ressource de salutation via stdio.

## Et ensuite

Continuez avec [votre premier client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->