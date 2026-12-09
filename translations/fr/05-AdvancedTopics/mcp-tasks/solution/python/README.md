# Tâches en Python

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Activez l’extension `io.modelcontextprotocol/tasks`, enregistrez un identifiant de tâche,
redémarrez, puis interrogez le même identifiant pour obtenir son résultat. Consultez d’abord
[l’aperçu de la leçon](../../README.md).

## Prérequis et configuration

Utilisez Python 3.13.17. Dans ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sous macOS/Linux, activez l’environnement avec `source .venv/bin/activate` à la place.
La seule version épinglée est MCP SDK 2.3.0. SQLite est fourni avec Python.

## Fichiers

| Fichier | Fonction |
| --- | --- |
| `server.py` | Le serveur de rapports. `TasksExtension` fournit le contrat Tasks sur le fil et stocke les tâches dans SQLite. |
| `client.py` | Les modèles Tasks, `TaskClient`, `TasksClientExtension` et une démo stdio qui redémarre en cours de tâche. |
| `wire_trace.py` | Exécute le serveur sur HTTP Streamable en mémoire avec deux appelants de démonstration et enregistre les échanges sur le fil. |
| `fixtures/wire-trace-2026-07-28.json` | La trace des échanges sur le fil enregistrée dans le dépôt. |
| `test_tasks.py` | 21 tests, un par comportement de la [leçon](../../README.md#verify-the-behavior). |

## Exécution

```powershell
python -W error client.py
```

Le client démarre `server.py` trois fois via stdio. Chaque processus serveur
partage un même fichier SQLite, de sorte que le troisième processus peut reprendre une tâche créée
par le deuxième. Le client affiche un rapport JSON. Comparez-le à la
[sortie attendue](../../README.md#run-the-lab).

Le client supprime son répertoire d’état (`.task-state`) à sa fermeture. Pour conserver
`tasks.db` et `handle.json` afin de pouvoir les examiner, exécutez
`python -W error client.py --keep-state`.

## Vérifier la trace des échanges

```powershell
python -W error wire_trace.py --check
```

Attendez-vous à une ligne qui commence par `Checked 8 exchanges` et se termine par
`every request sent 2026-07-28.` La vérification confirme aussi que chaque requête
`tasks/*` transmettait son identifiant de tâche dans l’en-tête `Mcp-Name`.

Le fichier de données de test enregistre le nom et la version propres au client du SDK. Après la mise à niveau
du SDK, régénérez-le avec `python -W error wire_trace.py` et examinez le
diff avant de le valider.

## Vérification

```powershell
python -W error -m unittest -v test_tasks
```

Attendez-vous à 21 tests réussis. La plupart s’exécutent sur un serveur HTTP Streamable en mémoire
avec une horloge simulée : rien ne se met en veille et aucun port n’est à l’écoute. Le
test de redémarrage ferme un serveur et un client, puis ouvre un nouveau serveur et un nouveau client
sur le même fichier SQLite. Le test du client documenté exécute `client.py` comme
sous-processus.

Vous pouvez aussi exécuter les mêmes tests avec pytest :

```powershell
python -m pytest -q -p no:cacheprovider
```

Attendez-vous à `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->