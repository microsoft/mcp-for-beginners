# Fiche de migration Python

> Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez cette fiche pour faire passer un serveur et un client MCP Python du SDK 1.x
(2025-11-25 et antérieur) au SDK MCP Python 2.3.0 (2026-07-28). Python est la
piste exécutable du labo. Chaque extrait et chaque trace ici ont été exécutés avec `mcp==2.3.0`
sous Python 3.13. Le guide officiel est
[Migrer vers la v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Serveur : `FastMCP` devient `MCPServer`

La section du guide
[FastMCP renommé en MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
présente le changement de nom. Le package `mcp.server.fastmcp` n'existe plus en
2.3.0.

```python
# Before: SDK 1.x
from mcp.server.fastmcp import FastMCP

server = FastMCP("modern-weather")
```

```python
# After: SDK 2.3.0 (solution/python/modern_peer.py)
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Dans un outil, `ctx.fastmcp` est maintenant `ctx.mcp_server`. Vos fonctions `@server.tool()`
ne changent pas autrement. Sur stdio, `server.run()` répond à
`server/discover` et à `_meta` par requête pour le 2026-07-28, et accepte toujours
une négociation `initialize` venant d'un ancien client. C'est pourquoi un seul processus peut
produire les deux traces, avant et après, ci-dessous.

## Client : le découpage explicite devient `Client(target)`

En 1.x, vous construisiez vous-même trois couches : un transport, une session et une
négociation `initialize`. Ce découpage fonctionne toujours en 2.3.0 et parle toujours
le protocole 2025-11-25. C'est ainsi que le labo capture la trace avant (`capture_before` dans
`probe_client.py`).

```python
# Before: explicit transport, session, and handshake
from mcp import ClientSession, StdioServerParameters, stdio_client

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        init = await session.initialize()  # always 2025-11-25 here
        result = await session.call_tool("get_forecast", {"city": "Seattle"})
```

En 2.3.0, `Client` gère les trois couches et choisit le protocole avec `mode`
([Le client utilise par défaut le mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)) :

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Première donnée envoyée sur le réseau | Avec `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (par défaut) | `server/discover`. En cas de réponse héritée, bascule vers `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Rien. Le client adopte la version sans sonde. | `2026-07-28` |
| `"legacy"` | `initialize`, octet pour octet comme en 1.x. | `2025-11-25` |

La troisième colonne correspond au `client.protocol_version` affiché après l'exécution de
l'extrait avec chaque mode. Le champ `mode` et sa docstring se trouvent à
`mcp/client/client.py` L335-342, et `Client.__aenter__` (L452-475) fait un branchement
en fonction de ce champ : `"legacy"` appelle `initialize`, `"auto"` appelle `negotiate_auto` et une
version imposée appelle `adopt` sans sonde (L467).

### Deux valeurs par défaut à connaître avant de s'y fier

- **`mode="auto"` bascule en cas de presque n'importe quelle erreur.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) appelle `initialize()` pour chaque erreur JSON-RPC
  sauf une erreur -32022 sans version commune (L71-81). Sur HTTP, le
  transport transforme un 401 brut en erreur JSON-RPC ; un jeton manquant
  entraîne donc une rétrogradation de la connexion. Le test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` le consigne. Le
  `negotiate()` du labo est plus strict : une erreur d'autorisation ou un HTTP 401/403 ne sélectionne jamais
  une époque.
- **Une `mode` imposée n'envoie aucune sonde.** Avec un ancien serveur qui ne vérifie pas
  `initialize`, la première requête est votre véritable `tools/call`, et l'ancien
  serveur l'exécute. Le SDK rejette la réponse ensuite, car le résultat ne comporte pas de
  `resultType`. Le test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` montre
  que l'appel a été exécuté avant que le client ne s'en aperçoive. Si des effets secondaires sont en jeu, sondez d'abord
  avec `negotiate()` dans ce labo, ou utilisez `mode="auto"` avec votre propre gestion
  de l'authentification.

Le délai d'expiration de la sonde dans `mode="auto"` est `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Ce n'est pas un argument `Client` ; le
`negotiate()` du labo prend donc `probe_timeout` à la place, et les tests transmettent 0,5 seconde.

## La trace capturée

Voici le même appel `get_forecast` avec le même `modern_peer.py`, à partir
des traces validées. Les lignes sont tronquées avec `…`.

**Avant** (`traces/before-2025-11-25.jsonl`) : une négociation, puis des requêtes sans enveloppe.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Après** (`traces/after-2026-07-28.jsonl`) : une sonde, puis chaque requête
transporte son propre `_meta`, et chaque résultat contient un `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Les imports renommés ne montrent rien de tout cela. La trace, elle, le montre : pas de `initialize`, pas de
`notifications/initialized`, et une version dans chaque requête. `prove_revision()`
dans `probe_client.py` lit une trace et renvoie `legacy 2025-11-25` pour le
premier fichier et `modern 2026-07-28` pour le second.
`test_committed_traces_prove_old_and_new` le vérifie, et
`test_fresh_captures_match_the_committed_traces` échoue si une nouvelle capture
diffère des fichiers validés.

## Le SDK 2.3 vérifie `x-mcp-header` lors de l'enregistrement d'un outil

La page des outils du 2026-07-28 indique que `x-mcp-header` « MUST only be applied to
parameters with primitive types (integer, string, boolean). Parameters with
type number are not permitted »
([Définitions des outils](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
À partir de la version 2.3.0, le SDK applique cette règle lors de l'enregistrement de l'outil, et non lorsqu'un client
l'appelle. Les
[notes de version 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
indiquent que `@mcp.tool()`, `add_tool` et `Tool.from_function` déclenchent
`InvalidSignature` (PR #3620). Dans le SDK installé, l'exception est déclenchée à
`mcp/server/mcpserver/tools/base.py` L109, et les règles se trouvent dans
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` le prouve : le paramètre `float`
déclenche une exception au niveau du décorateur, tandis que la même annotation sur un paramètre `str`
s'enregistre. Si un serveur 1.x avait une annotation d'en-tête sur un paramètre `float`,
`str | None`, de type liste ou énumération, il échoue maintenant au moment de l'importation. Pour un en-tête
facultatif, les notes de version proposent
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Autres changements de nom que vous rencontrerez

D'après le [guide de migration](https://py.sdk.modelcontextprotocol.io/migration/) :

- `McpError` s'appelle désormais `MCPError`
  ([McpError renommé](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` a été supprimé. Utilisez `streamable_http_client`, ou transmettez une
  chaîne URL à `Client`
  ([streamablehttp_client supprimé](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` et `httpx-sse` sont remplacés par `httpx2`
  ([remplacement par httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Si votre flux de travail stdio dépend de l'échantillonnage, de la sollicitation ou des racines
  lancés par le serveur, le guide indique de transmettre `mode="legacy"`. Une connexion au 2026-07-28
  les refuse avec `NoBackChannelError`.

## Exécuter la transcription partagée

La [leçon sur le noyau sans état](../../17-stateless-core/README.md) contient une
[transcription sur le fil](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) que le serveur de chaque
langage doit rejouer. Depuis
`03-GettingStarted\17-stateless-core\solution\python` :

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Attendez-vous à `Ran 1 test` et `OK`. Ce résultat a été observé pour cette fiche.

Exécutez ensuite la suite de tests de ce labo depuis
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (voir son
[README](../solution/python/README.md)) :

```powershell
python -W error -m unittest -v test_migration
```

Attendez-vous à `Ran 20 tests` et `OK`.

Retournez à la [vue d'ensemble de la leçon](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->