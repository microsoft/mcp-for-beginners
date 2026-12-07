# Cœur sans état en Python

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Découvrez la découverte, les métadonnées par appel, les handles explicites et l’autorisation
entre réplicas. Lisez [la leçon et l’avertissement sur l’identité réservée à l’environnement local](../../README.md)
avant d’exécuter le mode HTTP.

## Prérequis et configuration

Utilisez Python 3.13.17. Dans ce répertoire, créez et activez un environnement virtuel,
puis installez les versions exactes :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sur macOS/Linux, activez-le avec `source .venv/bin/activate` à la place.
Les versions épinglées sont MCP SDK 2.3.0, Uvicorn 0.54.0 et httpx2 2.17.0.
La version minimale prise en charge par le SDK est 2.0.0 ; 2.3.0 est la version cible du dépôt.

## Exécution

```powershell
python -W error client.py
```

Attendez-vous à découvrir `2026-07-28`, au rejet de la version non prise en charge
délibérée (`-32022`), `Cache hints: ttlMs=0, cacheScope=private` et
`Documents: guide`. Les deux appels STDIO indiquent le réplica `stdio`.

Pour HTTP, laissez ce serveur en cours d’exécution :

```powershell
python -W error server.py --http
```

Dans un autre terminal utilisant le même environnement :

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Attendez-vous à obtenir des réplicas différents pour la création et la continuation, ainsi que `Documents: guide`.
Arrêtez le serveur avec Ctrl+C.

La passerelle transmet immédiatement les fragments de réponse, y compris les accusés de réception
des abonnements. Seul `subscriptions/listen` n’a pas de délai d’attente de lecture ; les appels ordinaires
conservent un délai d’attente de cinq secondes en amont. Elle ferme la réponse en amont
lorsque le flux en aval se termine. Consultez [la leçon 3.19](../../../19-subscriptions/README.md)
pour les événements de changement et la réécoute ; le catalogue de ce panier ne change pas.
La version explicite du serveur fournit les métadonnées d’identité de réponse recommandées.
Cette identité ne remplace jamais l’identifiant d’authentification pédagogique.

## Vérification

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Attendez-vous à cinq tests réussis et à deux outils listés. Les tests démarrent et arrêtent leurs
propres serveurs. Les informations sur la provenance de l’API et les limites des éléments probants figurent dans [la leçon](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->