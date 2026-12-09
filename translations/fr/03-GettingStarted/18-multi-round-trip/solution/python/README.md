# Entrée à plusieurs allers-retours en Python

Cette leçon cible [la spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Apprenez à renvoyer `input_required`, à protéger l’état, à obtenir une décision de l’utilisateur et à
réessayer avec un écho exact de l’état. Lisez les
[limites d’identité et de rejeu de la leçon](../../README.md#protect-continuation-state).

## Prérequis et configuration

Utilisez Python 3.13.17. Dans ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sur macOS/Linux, activez plutôt avec `source .venv/bin/activate`.
Les versions épinglées sont MCP SDK 2.3.0, Uvicorn 0.54.0 et httpx2 2.17.0.
La version minimale prise en charge du SDK est 2.0.0 ; cet exemple utilise la cible plus récente du dépôt.

## Exécution

```powershell
python -W error client.py
```

Attendez-vous à `input_required: original request has ended`. Saisissez `brief` lorsque
le système vous y invite, puis attendez-vous à `complete: brief note about MCP`. Recommencez avec `decline`
ou `cancel` ; aucune note ne devrait apparaître. Le client ne fournit jamais automatiquement le consentement.

Pour HTTP, laissez ce serveur en cours d’exécution :

```powershell
python -W error server.py --http
```

Dans un autre terminal avec le même environnement :

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

L’interaction est la même. Arrêtez le serveur avec Ctrl+C.

## Exécuter le labo en mode URL

`url_server.py` expose `demo_forecast`, qui collecte une clé API fictive sur
sa propre page loopback. `url_client.py` affiche l’URL exacte, demande avant
d’ouvrir un navigateur, ne récupère jamais l’URL lui-même et réessaie l’appel d’origine
pour obtenir le résultat. Lisez d’abord le
[guide pas à pas de la leçon](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Saisissez `open`, connectez-vous à la page en tant que `local-process`, saisissez une clé telle que
`demo-key-12345`, puis appuyez sur Entrée dans le terminal. Attendez-vous à
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Saisissez plutôt `decline` pour voir
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Ajoutez `--no-browser` pour afficher l’URL au lieu d’ouvrir un navigateur.

Pour HTTP, laissez `python -W error url_server.py --http` en cours d’exécution, puis lancez :

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Connectez-vous à la page en tant que `local-alice`, l’identité envoyée par ce client.

Les deux clients rejettent un `resultType` qu’ils ne reconnaissent pas au lieu de le traiter
comme terminé ; voir
[Vérifiez resultType avant d’agir](../../README.md#check-resulttype-before-you-act).

## Vérification

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Attendez-vous à cinq tests de protocole réussis, `Ran 27 tests` avec `OK` pour les tests du mode URL
et `resultType`, ainsi que l’outil `preview_note`. Les tests lancent et arrêtent
leurs propres serveurs et attendent que chaque serveur HTTP réponde avant de démarrer.
Inspector vérifie la découverte ; les tests du client SDK exercent le cycle complet.
Voir [Sources de l’API et éléments probants](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->