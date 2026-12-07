# Serveur et client pratiques en Python

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython `3.13.17`, le SDK officiel `mcp` `2.3.0`, et pytest `9.2.0`.
C’est une option dans la [leçon d’implémentation pratique](../../README.md) :
prévoyez 60–120 minutes pour la leçon, hors installation et téléchargements. Vous
devriez être à l’aise avec Python et comprendre les outils et ressources.
Vous exécuterez le client, tracerez un appel d’outil, et distinguerez une invite d’une
réponse de modèle.
Un SDK est une bibliothèque pour construire une application MCP. Un modèle de ressource
décrit une famille d’adresses de ressources, comme `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) expose ces fonctionnalités :

| Type | Nom ou URI | But |
| --- | --- | --- |
| Outil | `completion` | Retourne une réponse simulée de `demo-model` |
| Outil | `add` | Additionner deux entiers |
| Ressource | `models://` | Décrire le modèle de démonstration local |
| Modèle de ressource | `greeting://{name}` | Retourner un salut personnalisé |
| Invite | `review_code` | Construire une invite de revue de code |

Aucun fournisseur de modèle n’est contacté. Les paramètres température et tokens sont
des entrées illustratives, non la preuve d’une génération ou utilisation réelle du modèle.
Les tokens sont des morceaux de texte utilisés par un modèle ; la température influence normalement
la diversité des réponses du modèle. Aucun réglage ne modifie cette simulation.

## Installer et exécuter

Depuis ce répertoire, en utilisant l’interpréteur Python ciblé :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) lance et ferme son propre processus serveur secondaire avec le
même interpréteur Python. Ne lancez pas un autre serveur dans un terminal séparé.
Il affiche du JSON contenant la version découverte, les noms des outils, la somme `12`,
la complétion simulée, la description du modèle, le salut et l’invite de revue.
Par exemple, trouvez `"sum": "12"` et `"greeting": "Hello, MCP Explorer!"`.

Si l’activation est bloquée, exécutez
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
puis `.\.venv\Scripts\python.exe client.py` sans activer. Utilisez ce
même interpréteur pour les tests ci-dessous. En cas d’échec d’importation, vérifiez que
l’installation a réussi pour l’interpréteur exécutant le client.

**Limite Windows :** La découverte a expiré pendant les tests avec Python
`3.13.14` et `mcp` `2.3.0`. Le réglage ci-dessus désactive le buffering du client, mais le
SDK ne transmet pas `PYTHONUNBUFFERED` au processus serveur secondaire. Pour désactiver
le buffering de ce processus, configurez explicitement `env={"PYTHONUNBUFFERED": "1"}` dans
`StdioServerParameters` ou ajoutez `-u` avant le script serveur dans ses arguments Python.
Aucun de ces changements n’est une solution vérifiée des timeouts de pagination.

Pour permettre à un autre client stdio de lancer le serveur, configurez `python server.py`.
Lancer directement cette commande attend des messages MCP sur l’entrée/sortie standard
(stdio). Les journaux serveur vont vers l’erreur standard (stderr), jamais
la sortie standard (stdout), qui transporte les messages de protocole. Il n’y a pas de
écouteur distant ni d’OAuth dans cet exemple. OAuth est un cadre d’autorisation d’accès aux
services.

## Comprendre la découverte du protocole courant

La découverte permet au client de savoir ce que le serveur supporte. Le client choisit
`mode="2026-07-28"` pour ne pas utiliser silencieusement une version plus ancienne.
Dans le SDK `2.3.0`, choisir une version pré-remplit aussi un résultat local de découverte.
Appeler `session.discover()` seul peut retourner ce résultat sauvegardé
sans interroger le serveur. Pour vérifier le vrai serveur, le client envoie
`session.send_discover`, valide la réponse, vérifie la version proposée,
puis utilise cette réponse.

Les requêtes suivantes transportent leur version de protocole et les métadonnées client,
informations identifiant le client. Il n’y a pas d’échange `initialize` /
`notifications/initialized` dans ce flux moderne.

## Lancer les tests

```powershell
python -m pytest -q tests
```

Les cinq vérifications lancent de vrais serveurs SDK, testent toutes les fonctionnalités, rejettent
les modèles non supportés et arguments mal formés, exécutent les deux clients documentés,
et vérifient les métadonnées brutes stdio et les erreurs de version non supportée.
La suite couvre aussi le
[serveur et client de pagination](../../pagination/README.md), incluant toutes
les pages, les curseurs périmés et invalides, et les ressources manquantes.

## Inspecter le serveur

Suivez la [configuration CLI Inspector](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Gardez l’environnement virtuel actif pour que Inspector lance le même interpréteur
et SDK installé.

## Vérifier et continuer

Trouvez `add` dans [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) et son appel dans [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Pourquoi `review_code` n’est-elle pas elle-même une revue de code ? Elle retourne une invite, elle n’
appelle pas un modèle.

Le client découvre le serveur et utilise ses outils, ressources et invite.
La réponse de complétion est simulée, pas générée par un modèle. Retournez à
la [leçon exercice](../../README.md#exercise) ou essayez
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->