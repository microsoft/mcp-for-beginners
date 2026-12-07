# Exemple de calculatrice MCP en Python

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez CPython **3.13.17** et **mcp==2.3.0**.

Cet exemple facultatif accompagne [votre premier serveur](../../01-first-server/README.md).
Il expose quatre outils arithmétiques sur une connexion stdio locale ; il ne
nécessite ni service d'IA ni clé API.

## Ce que vous allez apprendre

Exécuter une calculatrice locale et comprendre comment elle signale une division invalide.

## Prérequis

Consultez la leçon sur le premier serveur ci-dessus et utilisez CPython 3.13.17 avec
le SDK Python MCP.

## Configuration et exécution

Depuis ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

Sur macOS ou Linux, activez-le avec `source .venv/bin/activate`.
Le serveur attend des messages JSON-RPC sur stdin. Configurez un hôte MCP moderne avec
l'exécutable Python de cet environnement et le chemin absolu du script.
Il est normal que le processus attende un client au lieu d'afficher une page Web.
Appuyez sur Ctrl+C pour l'arrêter.

## Ce que vous apprenez et vérifiez

Le SDK génère des schémas pour `add`, `subtract`, `multiply` et `divide`.
Chaque schéma décrit les entrées attendues par l'outil. Stdio signifie que le client et
le serveur communiquent par l'entrée et la sortie standard.
Une division par zéro produit `isError: true` ; ce n'est pas une chaîne qui ressemble à une réussite.
L'exemple utilise la découverte et les métadonnées natives du SDK, et non des enveloppes de flux
personnalisées qui injectent des versions ou réécrivent les réponses d'erreur.

Depuis la racine du dépôt :

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Consultez la [matrice de tests partagée](../../tests/python/README.md) pour connaître la couverture
du protocole et les limites. `test_calculator.py` fonctionne aussi indépendamment avec pytest.

## Dépannage

Si Python ne parvient pas à importer `mcp`, activez l'environnement virtuel et installez
`requirements.txt` depuis le répertoire de cet exemple. Si `pytest` est manquant, installez
les exigences de test indiquées ci-dessus. Un hôte doit démarrer le serveur comme un sous-processus stdio
plutôt que de se connecter à un port HTTP.

Modèle source : [outils du SDK officiel](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Vérifiez votre compréhension

Que se passe-t-il lorsque le diviseur est zéro ? L'outil renvoie un résultat d'erreur.

## Résumé

Le serveur local expose quatre outils arithmétiques et rejette les divisions par zéro.

## Étape suivante

Continuez avec [votre premier client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->