# Serveur Python stdio de bas niveau

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Découvrez un serveur qui traite les requêtes d’outils MCP via l’entrée et la sortie standard.
L’hôte démarre le serveur en tant que sous-processus et échange des messages JSON-RPC
(requêtes et réponses structurées) via ces flux.

## Ce que vous allez apprendre

Utiliser des gestionnaires de bas niveau pour répertorier les outils et valider les appels.

## Prérequis

Utilisez CPython **3.13.17** et **mcp==2.3.0**.

## Configuration et exécution

Depuis ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Sur macOS ou Linux, activez-le avec `source .venv/bin/activate`.
Le serveur attend sur stdin. Connectez un hôte MCP récent à l’aide de l’exécutable Python de cet environnement
et du chemin absolu vers `server.py`.
Gardez les sorties de diagnostic sur stderr : stdout ne transporte que du JSON-RPC.
Le serveur consigne les noms et les nombres fournis sur stderr. Utilisez des
valeurs d’exemple non sensibles et examinez les journaux avant de les partager.

## Ce que vous apprendrez

Le `Server` de bas niveau reçoit les gestionnaires `on_list_tools` et `on_call_tool`,
et non les décorateurs hérités. Il expose `add`, `multiply`, `get_greeting` et
`get_server_info`. Contrairement à `MCPServer`, le gestionnaire de bas niveau doit valider
les arguments ; cet exemple valide chaque appel selon son schéma JSON annoncé.
Le schéma décrit les noms et les types d’arguments attendus.
Les arguments non valides et les outils inconnus produisent des résultats d’erreur explicites.
Par exemple, appeler `add` avec `{"a": 5, "b": 3}` renvoie le texte `8`.

Exécutez les [tests Python partagés](../../../tests/python/README.md) depuis la
racine du dépôt. Ils découvrent le véritable sous-processus, appellent chaque outil et
vérifient les métadonnées de résultat modernes et les erreurs de version non prise en charge.

Modèle source : [guide officiel du serveur de bas niveau](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Essayez le serveur

Après avoir installé les dépendances de test partagées, exécutez ceci depuis la racine du dépôt
dans le même environnement Python :

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Les tests sélectionnés devraient réussir. Ils démarrent leur propre sous-processus serveur, alors
arrêtez le serveur dans le premier terminal lorsque vous avez terminé.

## Dépannage

Si les imports échouent, activez l’environnement qui contient l’exemple et les dépendances
de test partagées. Si la découverte expire sous Windows, essayez de définir
`PYTHONUNBUFFERED=1` dans le terminal de test avant de relancer la commande.
Dans PowerShell, définissez-la avec `$env:PYTHONUNBUFFERED = "1"`.

## Vérifiez votre compréhension

Que doit faire ce gestionnaire de bas niveau avec les arguments des outils ? Les valider par rapport
au schéma annoncé avant d’exécuter l’outil.

## Résumé

Le serveur valide les entrées des outils et échange des messages MCP via stdio.

## Étape suivante

Continuez avec [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->