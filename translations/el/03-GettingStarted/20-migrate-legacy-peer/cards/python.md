# Κάρτα μετάβασης Python

> Αυτό το μάθημα στοχεύει στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Χρησιμοποιήστε αυτήν την κάρτα για να μεταφέρετε έναν διακομιστή και πελάτη MCP σε Python από το SDK 1.x
(2025-11-25 και παλαιότερες εκδόσεις) στο MCP Python SDK 2.3.0 (2026-07-28). Η Python είναι η
εκτελέσιμη διαδρομή του εργαστηρίου. Κάθε απόσπασμα και ίχνος εδώ εκτελέστηκε με `mcp==2.3.0`
σε Python 3.13. Ο επίσημος οδηγός είναι ο
[Μετάβαση στο v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Διακομιστής: `FastMCP` γίνεται `MCPServer`

Ο
[FastMCP μετονομάστηκε σε MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
ενότητα του οδηγού περιγράφει τη μετονομασία. Το `mcp.server.fastmcp` πακέτο δεν υπάρχει πλέον στην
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

Μέσα σε ένα εργαλείο, το `ctx.fastmcp` είναι τώρα `ctx.mcp_server`. Κατά τα άλλα, οι `@server.tool()`
συναρτήσεις σας δεν αλλάζουν. Στο stdio, το `server.run()` απαντά
`server/discover` και ανά αίτημα `_meta` για το 2026-07-28 και εξακολουθεί να δέχεται
μια `initialize` χειραψία από έναν παλαιότερο πελάτη. Γι' αυτό μία διεργασία μπορεί να
παράγει και τα δύο παρακάτω ίχνη, πριν και μετά.

## Πελάτης: τα ρητά επίπεδα γίνονται `Client(target)`

Στην έκδοση 1.x, δημιουργούσατε μόνοι σας τρία επίπεδα: μια μεταφορά, μια συνεδρία και μια
`initialize` χειραψία. Αυτή η διαστρωμάτωση εξακολουθεί να λειτουργεί στην έκδοση 2.3.0 και εξακολουθεί να χρησιμοποιεί το
2025-11-25. Έτσι καταγράφει το εργαστήριο το ίχνος πριν από τη μετάβαση (`capture_before` στο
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

Στην έκδοση 2.3.0, το `Client` αναλαμβάνει και τα τρία επίπεδα και επιλέγει το πρωτόκολλο με βάση το `mode`
([Ο πελάτης χρησιμοποιεί από προεπιλογή τη λειτουργία mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Τι μεταδίδεται πρώτο στο δίκτυο | Σε επικοινωνία με `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (προεπιλογή) | `server/discover`. Σε μια παλαιού τύπου απάντηση, γίνεται επαναφορά σε `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Τίποτα. Ο πελάτης υιοθετεί την έκδοση χωρίς δοκιμαστικό αίτημα. | `2026-07-28` |
| `"legacy"` | `initialize`, ακριβώς byte προς byte όπως στην έκδοση 1.x. | `2025-11-25` |

Η τρίτη στήλη είναι το εκτυπωμένο `client.protocol_version` από την εκτέλεση του
αποσπάσματος με κάθε λειτουργία. Το πεδίο `mode` και το docstring του βρίσκονται στις γραμμές
`mcp/client/client.py` L335-342, ενώ οι `Client.__aenter__` (L452-475) κλάδοι βασίζονται σε αυτό:
καλεί το `"legacy"` καλεί το `initialize`, `"auto"` καλεί το `negotiate_auto`, ενώ η
καρφίτσωμα έκδοσης καλεί το `adopt` χωρίς δοκιμαστικό αίτημα (L467).

### Δύο προεπιλογές που πρέπει να γνωρίζετε πριν βασιστείτε σε αυτές

- **`mode="auto"` επιστρέφει σε εναλλακτική λύση σχεδόν σε κάθε σφάλμα.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) καλεί το `initialize()` για κάθε σφάλμα JSON-RPC
  εκτός από ένα -32022 χωρίς κοινή έκδοση (L71-81). Μέσω HTTP, η
  μεταφορά μετατρέπει ένα απλό 401 σε σφάλμα JSON-RPC, οπότε ένα διακριτικό που λείπει
  υποβαθμίζει τη σύνδεση. Η δοκιμή
  `test_sdk_auto_mode_downgrades_on_a_bare_401` το καταγράφει αυτό. Το
  `negotiate()` του εργαστηρίου είναι αυστηρότερο: ένα σφάλμα δικαιωμάτων ή HTTP 401/403 δεν επιλέγει ποτέ
  μια εποχή.
- **Μια καρφιτσωμένη έκδοση `mode` δεν στέλνει δοκιμαστικό αίτημα.** Σε έναν παλιό διακομιστή που δεν ελέγχει
  για `initialize`, το πρώτο αίτημα είναι η πραγματική σας `tools/call`, και ο παλιός
  διακομιστής το εκτελεί. Το SDK απορρίπτει την απάντηση αργότερα, επειδή το αποτέλεσμα δεν έχει
  ένα `resultType`. Η δοκιμή
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` δείχνει ότι η κλήση εκτελέστηκε πριν το αντιληφθεί ο πελάτης. Αν έχουν σημασία οι παρενέργειες, στείλτε πρώτα δοκιμαστικό αίτημα
  με
  σε αυτό το εργαστήριο ή χρησιμοποιήστε το `negotiate()` με τον δικό σας χειρισμό `mode="auto"` ταυτοποίησης.
  χειρισμό.

Το χρονικό όριο της δοκιμαστικής κλήσης στο `mode="auto"` είναι `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Δεν είναι `Client` όρισμα, επομένως το
`negotiate()` του εργαστηρίου παίρνει `probe_timeout` αντί γι' αυτό, και οι δοκιμές δίνουν 0,5 δευτερόλεπτα.

## Το καταγεγραμμένο ίχνος

Εδώ είναι η ίδια `get_forecast` κλήση προς τον ίδιο `modern_peer.py`, από
τα δεσμευμένα ίχνη. Οι γραμμές περικόπτονται με `…`.

**Πριν** (`traces/before-2025-11-25.jsonl`): μια χειραψία και έπειτα απλά αιτήματα.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Μετά** (`traces/after-2026-07-28.jsonl`): ένα δοκιμαστικό αίτημα και έπειτα κάθε αίτημα
περιλαμβάνει το δικό του `_meta`, και κάθε αποτέλεσμα έχει ένα `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Οι μετονομασμένες εισαγωγές δεν αποκαλύπτουν τίποτα από αυτά. Το ίχνος το αποκαλύπτει: χωρίς `initialize`, χωρίς
`notifications/initialized`, και με έκδοση σε κάθε αίτημα. `prove_revision()`
Το `probe_client.py` διαβάζει ένα ίχνος και επιστρέφει `legacy 2025-11-25` για το
πρώτο αρχείο και `modern 2026-07-28` για το δεύτερο.
`test_committed_traces_prove_old_and_new` το ελέγχει αυτό, ενώ το
`test_fresh_captures_match_the_committed_traces` αποτυγχάνει αν μια νέα καταγραφή
διαφέρει από τα δεσμευμένα αρχεία.

## Έλεγχοι SDK 2.3 `x-mcp-header` κατά την καταχώριση ενός εργαλείου

Η σελίδα εργαλείων 2026-07-28 αναφέρει `x-mcp-header` «ΠΡΕΠΕΙ να εφαρμόζεται μόνο σε
παραμέτρους με πρωτογενείς τύπους (ακέραιος, συμβολοσειρά, λογική τιμή). Παράμετροι με
τύπο number δεν επιτρέπονται»
([Ορισμοί εργαλείων](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Από την έκδοση 2.3.0, το SDK επιβάλλει αυτόν τον κανόνα κατά την καταχώριση του εργαλείου και όχι όταν ένας πελάτης
το καλεί. Οι
[σημειώσεις έκδοσης 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
αναφέρουν `@mcp.tool()`, `add_tool`, και `Tool.from_function` προκαλούν την εμφάνιση
`InvalidSignature` (PR #3620). Στο εγκατεστημένο SDK, η πρόκληση του σφάλματος βρίσκεται στη γραμμή
`mcp/server/mcpserver/tools/base.py` L109, και οι κανόνες βρίσκονται στις
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` το αποδεικνύει: η `float`
παράμετρος προκαλεί σφάλμα στον διακοσμητή, ενώ η ίδια annotation σε μια `str`
παράμετρο καταχωρίζεται. Αν ένας διακομιστής 1.x είχε annotation κεφαλίδας σε παράμετρο `float`,
`str | None`, λίστας ή enum, τώρα αποτυγχάνει κατά τον χρόνο εισαγωγής. Για μια
προαιρετική κεφαλίδα, οι σημειώσεις έκδοσης προτείνουν
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Άλλες μετονομασίες που θα συναντήσετε

Από τον [οδηγό μετάβασης](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` γίνεται πλέον `MCPError`
  ([Το McpError μετονομάστηκε](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` έχει αφαιρεθεί. Χρησιμοποιήστε το `streamable_http_client`, ή περάστε μια
  συμβολοσειρά URL στο `Client`
  ([streamablehttp_client έχει αφαιρεθεί](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` και τα `httpx-sse` αντικαθίστανται από το `httpx2`
  ([εναλλαγή σε httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Αν η ροή εργασίας σας με stdio βασίζεται σε δειγματοληψία, εκμαίευση ή
  ρίζες που ξεκινούν από τον διακομιστή, ο οδηγός λέει να περάσετε `mode="legacy"`. Μια σύνδεση 2026-07-28
  τις απορρίπτει με `NoBackChannelError`.

## Εκτελέστε την κοινόχρηστη απομαγνητοφώνηση

Το [μάθημα βασικού πυρήνα χωρίς κατάσταση](../../17-stateless-core/README.md) περιλαμβάνει μία
[απομαγνητοφώνηση στο δίκτυο](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) που κάθε
διακομιστής γλώσσας πρέπει να αναπαράγει. Από
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Αναμένετε `Ran 1 test` και `OK`. Αυτό το αποτέλεσμα παρατηρήθηκε για την παρούσα κάρτα.

Στη συνέχεια, εκτελέστε τη σουίτα του εργαστηρίου από το
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (για να δείτε το
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Αναμένετε `Ran 20 tests` και `OK`.

Επιστροφή στην [επισκόπηση μαθήματος](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->