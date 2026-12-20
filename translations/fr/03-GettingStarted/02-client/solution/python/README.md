# Client MCP en Python

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un client qui démarre et communique avec un serveur MCP local.

## Ce que vous apprendrez

Découvrez les capacités du serveur, lisez une ressource et appelez un outil.

## Prérequis

Utilisez CPython **3.13.17** et **mcp==2.3.0**.

## Configurer et exécuter

Depuis ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Sur macOS ou Linux, activez avec `source .venv/bin/activate`.
Le client lance `server.py` via stdio avec `sys.executable`, découvre
le serveur, répertorie les outils et les ressources, lit `greeting://World` et appelle
`add(1, 7)`. Le résultat de l'outil est `{"result": 8}`.
Stdio signifie que les processus échangent des messages via l'entrée et la sortie standard ;
`sys.executable` désigne l'interpréteur Python qui exécute le client.

## Ce que vous apprendrez

`Client(..., mode="2026-07-28")` empêche le repli automatique vers une ancienne
négociation de connexion (un échange initial de négociation de protocole). Le mode épinglé met en cache un
résultat de découverte synthétique : une valeur générée
localement plutôt que reçue du serveur. Par conséquent,
`session.discover()` peut renvoyer un résultat sans contacter le serveur. Le client
utilise explicitement `send_discover("2026-07-28")`, valide `DiscoverResult` et
adopte le résultat renvoyé pour les requêtes suivantes.
Les objets de résultat typés exposent `.tools`, `.resources` et `.resource_templates` ;
ce ne sont pas de simples listes.

Depuis la racine du dépôt, exécutez les
[tests Python partagés](../../../tests/python/README.md).
Ils exécutent également le client depuis un répertoire de travail différent.

Pour un exercice facultatif de recherche de code en local, consultez
[la recherche de code via stdio](./code-lookup/README.md). Il explore la différence
entre la sélection d’un dossier, les autorisations du processus et l’exposition des données du modèle.

Modèle source : [transports clients officiels du SDK](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Dépannage

Si le client ne peut pas importer `mcp`, activez l’environnement dans lequel vous avez installé
les dépendances. Si la découverte échoue, vérifiez la sortie d’erreur et assurez-vous que les
fichiers client et serveur sont présents dans ce répertoire de solution.

## Vérifiez votre compréhension

Pourquoi ce client envoie-t-il une requête explicite de découverte ? Le mode épinglé seul peut
renvoyer un résultat synthétique en cache au lieu de contacter le serveur.

## Résumé

Le client démarre un serveur, découvre ses capacités et appelle un outil.

## Et ensuite

Continuez avec la [leçon sur le client LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->