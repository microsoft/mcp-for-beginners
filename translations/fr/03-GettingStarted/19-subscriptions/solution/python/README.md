# Abonnements en Python

Cette leçon cible [la spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Écoutez les changements du tableau, récupérez ses données à chaque événement et
rétablissez la connexion après la fermeture du flux par le serveur. Lisez d’abord [la présentation de la leçon](../../README.md).

## Prérequis et configuration

Utilisez Python 3.13.17. Dans ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sur macOS/Linux, activez l’environnement avec `source .venv/bin/activate` à la place.
La seule dépendance épinglée est MCP SDK 2.3.0.

## Exécution

```powershell
python -W error client.py
```

Le client démarre `server.py` via stdio, parcourt un cycle de vie d’abonnement
et affiche un rapport JSON. Comparez-le à la
[sortie attendue](../../README.md#run-the-lab).

## Vérification

```powershell
python -W error -m unittest -v test_subscriptions
```

Attendez-vous à 14 tests réussis. La plupart se connectent directement à un serveur en mémoire.
Le test de perte de transport exécute plutôt le répartiteur JSON-RPC du SDK sur des flux
en mémoire, ferme la sortie du serveur sans résultat de complétion, puis ouvre une
nouvelle connexion. Il vérifie `SubscriptionLost`, la reprise de l’écoute, un nouvel instantané
après un changement manqué, l’absence de rejeu d’événements et la réception des nouveaux événements.
Les tests de nouvelle tentative acheminent le serveur via `recording_relay` depuis
`wire_recorder.py`, abandonnent la première réponse `add_task`, puis réessaient avec et sans
`operation_key`. Le test du client documenté exécute le client stdio comme sous-processus
avec `--record`, puis vérifie la trace enregistrée.

## Enregistrer une trace filaire

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Pour enregistrer un serveur stdio, quel que soit le langage, placez l’enregistreur devant sa
commande : `python wire_recorder.py --out trace.jsonl -- <server command>`.
Voir [Distinguer le flux d’écoute du flux d’appel](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->