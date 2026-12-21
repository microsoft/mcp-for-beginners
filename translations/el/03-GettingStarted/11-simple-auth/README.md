# Απλή αυθεντικοποίηση

Αυτό το μάθημα βασίζεται στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Επίπεδο:** Μεσαίο. **Εκτιμώμενος χρόνος:** 60–120 λεπτά, χωρίς τον χρόνο εγκατάστασης.
**Προαπαιτούμενο:** [Ασφάλεια MCP](../../02-Security/README.md) και έναν λειτουργικό
τοπικό διακομιστή MCP.

**Διαδρομή:** [Προηγούμενο: Ασφάλεια MCP](../../02-Security/README.md) |
[Επόμενο: OAuth για MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Αυτό το μάθημα παρουσιάζει τα διαπιστευτήρια και την επικύρωση διακριτικών πριν από το μάθημα
για το OAuth. Ένας διακομιστής εξουσιοδότησης εκδίδει διακριτικά πρόσβασης· ο διακομιστής MCP είναι ένας
διακομιστής πόρων που τα επικυρώνει πριν παραχωρήσει πρόσβαση. Το παράδειγμα Python
απαιτεί έναν εξωτερικό εκδότη. Τα παραδείγματα TypeScript χρησιμοποιούν τοπικά εκπαιδευτικά
διαπιστευτήρια και δεν αποτελούν πλήρη υλοποίηση OAuth.

## Τι εννοούμε με τον όρο αυθεντικοποίηση;

Η αυθεντικοποίηση (auth) είναι συντομογραφία για την εξακρίβωση ταυτότητας και την εξουσιοδότηση. Η ιδέα είναι ότι πρέπει να κάνουμε δύο πράγματα:

- **Εξακρίβωση ταυτότητας** προσδιορίζει την ταυτότητα του καλούντος.
- **Εξουσιοδότηση**, είναι η διαδικασία με την οποία διαπιστώνουμε αν ένας χρήστης πρέπει να έχει πρόσβαση στους συγκεκριμένους πόρους που ζητά, για παράδειγμα σε αυτές τις παραγγελίες ή σε αυτά τα προϊόντα, ή αν επιτρέπεται να διαβάσει το περιεχόμενο αλλά όχι να το διαγράψει.

## Διαπιστευτήρια: πώς γνωστοποιούμε στο σύστημα ποιοι είμαστε

Ένας πελάτης παρουσιάζει ένα διαπιστευτήριο σε έναν διακομιστή. Παραδείγματα είναι ένας κωδικός πρόσβασης, ένα κλειδί
API ή ένα διακριτικό πρόσβασης. Ένα κλειδί API ή ένα διακριτικό bearer δεν ταυτοποιεί απαραίτητα
ένα συγκεκριμένο άτομο.

Αυτό περιλαμβάνει την αποστολή του μέσω μιας κεφαλίδας που ονομάζεται "Authorization", ως εξής:

```http
Authorization: Bearer secret123
```

Αυτό παρουσιάζει ένα διαπιστευτήριο bearer σε ένα απλό παράδειγμα, όχι HTTP Basic authentication. Το Basic χρησιμοποιεί διαφορετική μορφή κεφαλίδας, `Authorization: Basic <base64(username:password)>`. Ποτέ μην ενσωματώνετε μόνιμα κανένα από αυτά τα μυστικά σε μια πραγματική εφαρμογή. Η συνολική ροή λειτουργεί ως εξής:

Ο χρήστης ζητά δεδομένα από τον πελάτη. Ο πελάτης στέλνει το αίτημα και το
διαπιστευτήριό του στον διακομιστή. Ο διακομιστής είτε επιστρέφει δεδομένα είτε απαντά με
401 όταν το διαπιστευτήριο δεν είναι έγκυρο.

```mermaid
sequenceDiagram
   participant User
   participant Client
   participant Server

   User->>Client: show me data
   Client->>Server: show me data, here's my credential
   Server-->>Client: 1a, I know you, here's your data
   Server-->>Client: 1b, I don't know you, 401 
```

Ένα επίπεδο αυθεντικοποίησης ελέγχει τα διαπιστευτήρια πριν εκτελεστεί ο χειριστής MCP.
Η [άσκηση Python](#-2--implement-a-middleware-for-the-server) ρυθμίζει
το SDK ώστε να επικυρώνει διακριτικά που παρέχονται από τον εκδότη και να απαιτεί το πεδίο `Admin.Write` scope.
Ελέγχει επίσης ότι ένα αίτημα χωρίς διαπιστευτήρια λαμβάνει πρόκληση 401.
Η [άσκηση πελάτη TypeScript](#-3--send-web-request-with-credential-via-header)
στέλνει ένα διακριτικό bearer στον τοπικό εκπαιδευτικό διακομιστή.

Το βασικό δείγμα Python απαιτεί `mcp:read` αντί γι’ αυτό· ζητήστε ένα διακριτικό με το
scope που απαιτεί ο διακομιστής που εκτελείτε.

Ο διακομιστής απορρίπτει διαπιστευτήρια που λείπουν ή δεν είναι έγκυρα με 401. Ένα έγκυρο διαπιστευτήριο
χωρίς τα απαιτούμενα δικαιώματα μπορεί να λάβει 403.

## Άσκηση: Υλοποίηση αυθεντικοποίησης

Ας αξιοποιήσουμε όσα γνωρίζουμε και ας προσπαθήσουμε να την υλοποιήσουμε. Ακολουθεί το σχέδιο:

Διακομιστής

- Δημιουργήστε έναν διακομιστή ιστού και μια παρουσία MCP.
- Υλοποιήστε ένα middleware για τον διακομιστή.

Πελάτης 

- Στείλτε αίτημα ιστού με διαπιστευτήριο μέσω κεφαλίδας.

### -1- Δημιουργία διακομιστή ιστού και παρουσίας MCP

> [!NOTE]
> Τα παραδείγματα TypeScript χρησιμοποιούν το αρθρωτό SDK 2.4.0 με αυθεντικοποιημένα,
> αυτοτελή `2026-07-28` αιτήματα. Δεν υπάρχει χειραψία αρχικοποίησης
> ούτε αναγνωριστικό περιόδου λειτουργίας πρωτοκόλλου. Δείτε
> [Τι άλλαξε στο MCP: Η προδιαγραφή 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

Στο πρώτο βήμα, πρέπει να δημιουργήσουμε την παρουσία του διακομιστή ιστού και τον διακομιστή MCP.

**Python**

Δημιουργήστε έναν διακομιστή MCP με τις διεπαφές αυθεντικοποίησης του Python SDK 2.3.0
και εκτελέστε τη στατιστική εφαρμογή HTTP. Ακολουθήστε τη
[ρύθμιση του βασικού δείγματος](./code/basic/python/README.md) ή τη
[ρύθμιση της λύσης](./solution/python/README.md) σε ξεχωριστό περιβάλλον.

```python
"""An OAuth protected MCP resource server; tokens come from an external issuer."""

from datetime import datetime, timezone
import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic import AnyHttpUrl
from mcp.server import MCPServer
from mcp.server.auth.settings import AuthSettings
from mcp.server.transport_security import TransportSecuritySettings

from util import JWTVerifier


def create_server(issuer: str, resource: str, jwks_url: str) -> MCPServer:
    """Configure the verifier and RFC 9728 metadata together."""
    server = MCPServer(
        "Protected clock",
        token_verifier=JWTVerifier(issuer, resource, jwks_url),
        auth=AuthSettings(
            issuer_url=AnyHttpUrl(issuer),
            resource_server_url=AnyHttpUrl(resource),
            required_scopes=["Admin.Write"],
            validate_token_resource=True,
        ),
    )

    @server.tool()
    def get_time() -> dict[str, str | float]:
        """Return the current UTC time to authorized callers."""
        now = datetime.now(timezone.utc)
        return {"current_time": now.isoformat(), "timezone": "UTC", "timestamp": now.timestamp()}

    return server


security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


if __name__ == "__main__":
    load_dotenv(Path(__file__).with_name(".env"))
    mcp = create_server(os.environ["OAUTH_ISSUER"], os.environ["MCP_RESOURCE"], os.environ["OAUTH_JWKS_URL"])
    mcp.run(
        transport="streamable-http", host="127.0.0.1", port=8000,
        stateless_http=True, transport_security=security,
    )
```

Σε αυτόν τον κώδικα:

- Ρυθμίζουμε τον επαληθευτή, το απαιτούμενο scope και τα μεταδεδομένα του προστατευμένου πόρου.
- Καταχωρίζουμε ένα εργαλείο ρολογιού και εκτελούμε τον διακομιστή σε loopback με ελέγχους Host και Origin.

**TypeScript**

Εδώ δημιουργούμε μια παρουσία διακομιστή MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Χρησιμοποιήστε `createMcpHandler` για να δημιουργείτε έναν νέο διακομιστή για κάθε αίτημα. Εκτελέστε την αυθεντικοποίηση πριν προωθήσετε στο `toNodeHandler`· μην αποθηκεύετε μεταφορές περιόδων λειτουργίας:

```typescript
import { createServer } from "node:http";
import { timingSafeEqual } from "node:crypto";
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { localhostHostValidation, toNodeHandler } from "@modelcontextprotocol/node";

const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN to a random local teaching token");
const expected = Buffer.from(`Bearer ${token}`);
const port = Number(process.env.PORT ?? 8000);
const allowedOrigins = new Set([`http://127.0.0.1:${port}`, `http://localhost:${port}`]);
const validHost = localhostHostValidation();
const handler = toNodeHandler(createMcpHandler(() => {
  const server = new McpServer({ name: "example-server", version: "1.0.0" });
  server.registerTool("get-current-time", { description: "Get the current UTC time" }, async () => ({
    content: [{ type: "text", text: new Date().toISOString() }],
  }));
  return server;
}, { legacy: "reject" }), { onerror: console.error });

createServer(async (req, res) => {
  if (!validHost(req, res)) return;
  if (req.headers.origin && !allowedOrigins.has(req.headers.origin)) {
    res.writeHead(403).end("Forbidden origin");
    return;
  }
  const supplied = Buffer.from(req.headers.authorization ?? "");
  if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
    res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
    return;
  }
  if (req.url !== "/mcp") { res.writeHead(404).end("Not found"); return; }
  await handler(req, res);
}).listen(port, "127.0.0.1", () => console.error(`MCP listening on http://127.0.0.1:${port}/mcp`));
```

Ο χειριστής εξυπηρετεί σύγχρονο HTTP ανά αίτημα. Δεν αρχικοποιεί περιόδους λειτουργίας ούτε ανοίγει αυτόνομες ροές GET.

Στη συνέχεια, επικυρώστε το εισερχόμενο διαπιστευτήριο πριν από τον χειρισμό αιτημάτων MCP.

### -2- Υλοποίηση middleware για τον διακομιστή

Το επίπεδο αυθεντικοποίησης ελέγχει την κεφαλίδα `Authorization` πριν ένα αίτημα
μπορέσει να απαριθμήσει εργαλεία, να διαβάσει έναν πόρο ή να καλέσει κάποια άλλη λειτουργία MCP. Το Python SDK
παρέχει αυτό το επίπεδο· το παράδειγμα TypeScript εκτελεί τον δικό του τοπικό έλεγχο διακριτικού.

**Python**

Το SDK παρέχει το επίπεδο αυθεντικοποίησης. Με τον διακομιστή σε λειτουργία, ελέγξτε ένα
αίτημα που παραλείπει την κεφαλίδα `Authorization` :

```python
import httpx2

response = httpx2.post(
    "http://127.0.0.1:8000/mcp",
    headers={
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": "2026-07-28",
        "Mcp-Method": "server/discover",
    },
    json={
        "jsonrpc": "2.0", "id": 1, "method": "server/discover",
        "params": {"_meta": {
            "io.modelcontextprotocol/protocolVersion": "2026-07-28",
            "io.modelcontextprotocol/clientCapabilities": {},
        }},
    },
)
assert response.status_code == 401
assert "resource_metadata=" in response.headers["WWW-Authenticate"]
```

Εδώ στέλνουμε μήνυμα 401 Unauthorized, καθώς ο πελάτης αποτυγχάνει στην αυθεντικοποίηση.

Ένα μη έγκυρο διαπιστευτήριο πρέπει επίσης να επιστρέφει 401 Unauthorized. Ένα έγκυρο διαπιστευτήριο
χωρίς τα απαιτούμενα δικαιώματα μπορεί να λάβει 403 Forbidden. Ρυθμίστε τον επαληθευτή του SDK:

```python
import os
from pydantic import AnyHttpUrl
from mcp.server import MCPServer
from mcp.server.auth.settings import AuthSettings
# Use the verifier in solution/python/util.py, not a fixed-token lookup.
from util import JWTVerifier

issuer = os.environ["OAUTH_ISSUER"]
resource = os.environ["MCP_RESOURCE"]
server = MCPServer(
    "Protected clock",
    token_verifier=JWTVerifier(issuer, resource, os.environ["OAUTH_JWKS_URL"]),
    auth=AuthSettings(
        issuer_url=AnyHttpUrl(issuer), resource_server_url=AnyHttpUrl(resource),
        required_scopes=["Admin.Write"], validate_token_resource=True,
    ),
)
```

Η `JWTVerifier` υλοποίηση στη λύση επικυρώνει τον εκδότη,
το κοινό, την υπογραφή, τη λήξη και τις απαιτούμενες αξιώσεις χρησιμοποιώντας το JWKS του εκδότη
(JSON Web Key Set):

```python
"""Verify access tokens with the configured authorization server's JWKS."""

import asyncio
import logging
from urllib.parse import urlparse

import jwt
from jwt import PyJWKClient
from jwt.exceptions import InvalidTokenError, PyJWKClientError
from mcp.server.auth.provider import AccessToken, TokenVerifier

logger = logging.getLogger(__name__)


class JWTVerifier(TokenVerifier):
    """An SDK TokenVerifier using RS256, issuer, audience, expiry and scopes."""

    def __init__(self, issuer: str, resource: str, jwks_url: str) -> None:
        parsed = urlparse(jwks_url)
        if parsed.scheme != "https" and not (
            parsed.scheme == "http" and parsed.hostname in {"127.0.0.1", "localhost"}
        ):
            raise ValueError("JWKS requires HTTPS (HTTP is allowed only on loopback)")
        self.issuer = issuer
        self.resource = resource
        self.keys = PyJWKClient(jwks_url, timeout=10)

    async def verify_token(self, token: str) -> AccessToken | None:
        try:
            key = await asyncio.to_thread(self.keys.get_signing_key_from_jwt, token)
            claims = jwt.decode(
                token, key.key, algorithms=["RS256"],
                issuer=self.issuer, audience=self.resource,
                options={"require": ["iss", "aud", "exp", "iat", "sub", "client_id", "scope"]},
            )
            if not all(isinstance(claims[name], str) and claims[name] for name in (
                "iss", "sub", "client_id",
            )) or not isinstance(claims["scope"], str):
                raise jwt.InvalidTokenError("Invalid identity or scope claims")
            return AccessToken(
                token=token, client_id=claims["client_id"], subject=claims["sub"],
                scopes=claims["scope"].split(), expires_at=int(claims["exp"]),
                resource=self.resource, claims=claims,
            )
        except (InvalidTokenError, PyJWKClientError, ValueError, TypeError):
            logger.warning("Access token verification failed")
            return None
```

Μην αποθηκεύετε διαπιστευτήρια στον πηγαίο κώδικα και ρυθμίστε τον έμπιστο εκδότη και
τα κλειδιά του μέσω μιας έμπιστης ρύθμισης ανάπτυξης.

**TypeScript**

Ο διακομιστής HTTP Node παραπάνω ελέγχει τα διαπιστευτήρια πριν προωθήσει τα αιτήματα.

Πρέπει να:

- Αλληλεπιδράσουμε με τη μεταβλητή request για να ελέγξουμε το διαπιστευτήριο που δόθηκε στην `Authorization` ιδιότητα.
- Επικυρώσουμε το διαπιστευτήριο και, αν είναι έγκυρο, να αφήσουμε το αίτημα να συνεχίσει ώστε το αίτημα MCP του πελάτη να εκτελέσει την προβλεπόμενη ενέργεια (π.χ. να απαριθμήσει εργαλεία, να διαβάσει έναν πόρο ή οτιδήποτε άλλο σχετικό με το MCP).

Αρχικά, απαιτήστε ένα εκπαιδευτικό διακριτικό από την πλευρά του διακομιστή κατά την εκκίνηση:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Στη συνέχεια, συγκρίνετε το διαπιστευτήριο του αιτήματος και απορρίψτε όσα λείπουν ή δεν είναι έγκυρα:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Ένα μη έγκυρο διαπιστευτήριο επιστρέφει 401. Ένα έγκυρο διαπιστευτήριο με ανεπαρκή δικαιώματα για μια λειτουργία επιστρέφει 403.

Ένα αποδεκτό αίτημα συνεχίζει προς τον χειριστή MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Έχουμε ρυθμίσει τον διακομιστή ιστού ώστε να δέχεται ένα middleware που ελέγχει το διαπιστευτήριο που ελπίζουμε ότι μας στέλνει ο πελάτης. Τι γίνεται όμως με τον ίδιο τον πελάτη;

### -3- Αποστολή αιτήματος ιστού με διαπιστευτήριο μέσω κεφαλίδας

Πρέπει να βεβαιωθούμε ότι ο πελάτης περνά το διαπιστευτήριο μέσω της κεφαλίδας. Εφόσον θα χρησιμοποιήσουμε έναν πελάτη MCP για να το κάνουμε, πρέπει να βρούμε πώς γίνεται.

**Python**

Για τον πελάτη, πρέπει να περάσουμε μια κεφαλίδα με το διαπιστευτήριό μας, ως εξής:

```python
"""Use an issuer-provided token bound to this MCP resource (RFC 8707)."""

import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client
from mcp.types import DiscoverResult


async def main(env_file: Path | None = None) -> None:
    load_dotenv(env_file or Path(__file__).with_name(".env"))
    async with httpx2.AsyncClient(
        headers={"Authorization": f"Bearer {os.environ['MCP_ACCESS_TOKEN']}"},
        timeout=httpx2.Timeout(30, read=300),
    ) as http:
        transport = streamable_http_client(os.environ["MCP_RESOURCE"], http_client=http)
        async with Client(transport, mode="2026-07-28") as client:
            discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
            client.session.adopt(discovery)
            result = await client.call_tool("get_time", {})
            if result.is_error:
                raise RuntimeError(str(result.content))
            print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Παρατηρήστε πώς συμπληρώνουμε την `headers` ιδιότητα του HTTP client ως εξής `headers={"Authorization": f"Bearer {token}"}`. Στο Python SDK 2.x, οι κεφαλίδες, τα χρονικά όρια και ο έλεγχος ταυτότητας ρυθμίζονται στο `httpx2.AsyncClient` που περνάτε στο `streamable_http_client`.

**TypeScript**

Μπορούμε να το λύσουμε σε δύο βήματα:

1. Συμπληρώστε ένα αντικείμενο ρυθμίσεων με το διαπιστευτήριό μας.
2. Περάστε το αντικείμενο ρυθμίσεων στη μεταφορά.

```typescript
import { Client, StreamableHTTPClientTransport } from "@modelcontextprotocol/client";

const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN to the same local teaching token as the server");
const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
try {
  await client.connect(new StreamableHTTPClientTransport(new URL("http://127.0.0.1:8000/mcp"), {
    requestInit: { headers: { Authorization: `Bearer ${token}` } },
  }));
  console.log("Available tools:", (await client.listTools()).tools.map(tool => tool.name));
  console.log("Tool result:", await client.callTool({ name: "get-current-time", arguments: {} }));
} finally {
  await client.close();
}
```

Εδώ βλέπετε παραπάνω πώς χρειάστηκε να δημιουργήσουμε ένα αντικείμενο `options` και να τοποθετήσουμε τις κεφαλίδες μας κάτω από την `requestInit` ιδιότητα.

ΣΗΜΑΝΤΙΚΟ: Πώς μπορούμε να το βελτιώσουμε από εδώ και πέρα; Η τρέχουσα υλοποίηση έχει ορισμένα προβλήματα. Καταρχάς, η μετάδοση ενός διαπιστευτηρίου με αυτόν τον τρόπο είναι αρκετά επικίνδυνη, εκτός αν χρησιμοποιείτε τουλάχιστον HTTPS. Ακόμη κι έτσι, το διαπιστευτήριο μπορεί να κλαπεί, επομένως χρειάζεστε ένα σύστημα που σας επιτρέπει εύκολα να ανακαλέσετε το διακριτικό και να προσθέσετε επιπλέον ελέγχους, όπως από ποιο σημείο του κόσμου προέρχεται και αν το αίτημα γίνεται υπερβολικά συχνά (συμπεριφορά τύπου bot), εν ολίγοις, υπάρχουν πολλά ζητήματα που πρέπει να ληφθούν υπόψη. 

Αυτό το τοπικό παράδειγμα αποτελεί αφετηρία για μάθηση, όχι σχεδιασμό
αυθεντικοποίησης παραγωγικού περιβάλλοντος. Στη συνέχεια, εξερευνήστε τη μορφή (JWT) JSON Web Token
και τους πρόσθετους ελέγχους που απαιτεί ένας σχεδιασμός βασισμένος σε διακριτικά.

## JSON Web Tokens (JWT)

Ένα JWT περιέχει αξιώσεις και συχνά υπογράφεται, ώστε ο παραλήπτης να μπορεί να ελέγξει την
ακεραιότητά του. Ένα JWT από μόνο του δεν αυθεντικοποιεί τον καλούντα ούτε εγγυάται ασφαλή
εξουσιοδότηση:

- **Επικύρωση πριν από τη χρήση.** Ελέγξτε την υπογραφή, τον επιτρεπόμενο αλγόριθμο, τον εκδότη,
  το κοινό, τη λήξη και κάθε άλλη αξίωση που απαιτεί η πολιτική σας. Η αποκωδικοποίηση ενός διακριτικού
  δεν ισοδυναμεί με επικύρωση.
- **Περιορισμός πρόσβασης.** Ελέγξτε τα scopes ή τους ρόλους για κάθε λειτουργία. Οι αξιώσεις δεν
  επιβάλλουν αυτόματα δικαιώματα και ένα υπογεγραμμένο φορτίο δεδομένων δεν είναι απαραίτητα
  κρυπτογραφημένο.
- **Προστασία διαπιστευτηρίων.** Χρησιμοποιήστε HTTPS εκτός του τοπικού loopback, μην κοινοποιείτε
  διακριτικά και χρησιμοποιείτε σύντομες διάρκειες ισχύος, κατάλληλες για την εφαρμογή.
- **Σχεδιασμός ανάκλησης.** Ένα αυτοτελές διακριτικό δεν παρέχει αυτόματα
  ανάκληση ή ενδοσκόπηση. Αυτές απαιτούν υποστήριξη από το σύστημα ταυτότητας
  και τον διακομιστή πόρων.

Οι πάροχοι ταυτότητας μπορούν να εκδίδουν διακριτικά στο πλαίσιο ροών OAuth και OpenID Connect.
Αυτή η τοπική άσκηση παρουσιάζει τη λειτουργία των διακριτικών, όχι μια πλήρη ροή OAuth.

## Εξερεύνηση της επικύρωσης JWT

Σε γενικές γραμμές, οι αλλαγές που πρέπει να κάνουμε είναι οι εξής:

- **Μάθετε να δημιουργείτε ένα διακριτικό JWT** και να το προετοιμάζετε για αποστολή από τον πελάτη στον διακομιστή.
- **Επικυρώστε ένα διακριτικό JWT**, και, αν είναι έγκυρο, επιτρέψτε στον πελάτη να έχει πρόσβαση στους πόρους μας.
- **Ασφαλής αποθήκευση διακριτικών**. Πώς αποθηκεύουμε αυτό το διακριτικό.
- **Προστασία διαδρομών**. Πρέπει να προστατεύσουμε τις διαδρομές· στην περίπτωσή μας, πρέπει να προστατεύσουμε διαδρομές και συγκεκριμένες λειτουργίες MCP.
- **Εξέταση ανανέωσης διακριτικών**. Ένα σύστημα ταυτότητας παραγωγικού περιβάλλοντος μπορεί να εκδίδει και να ανανεώνει
  διακριτικά ανανέωσης· αυτή η τοπική άσκηση δεν υλοποιεί αυτή τη ροή.

### -1- Δημιουργία διακριτικού JWT

Καταρχάς, ένα διακριτικό JWT αποτελείται από τα εξής μέρη:

- **κεφαλίδα**, αλγόριθμος που χρησιμοποιείται και τύπος διακριτικού.
- **φορτίο δεδομένων**, αξιώσεις, όπως το sub (ο χρήστης ή η οντότητα που αντιπροσωπεύει το διακριτικό. Σε ένα σενάριο αυθεντικοποίησης, αυτό είναι συνήθως το αναγνωριστικό χρήστη), exp (πότε λήγει) role (ο ρόλος)
- **υπογραφή**, υπογεγραμμένη με μυστικό ή ιδιωτικό κλειδί.

Για αυτό, θα χρειαστεί να δημιουργήσουμε την κεφαλίδα, το φορτίο δεδομένων και το κωδικοποιημένο διακριτικό.

**Python**

```python
"""JWT mechanics only: a generated RSA key is not an OAuth authorization server."""

from datetime import datetime, timedelta, timezone

from cryptography.hazmat.primitives.asymmetric import rsa
import jwt

ISSUER = "https://issuer.example/"
RESOURCE = "http://127.0.0.1:8000/mcp"


def demonstrate() -> dict[str, object]:
    """Sign and verify a short-lived, resource-bound RS256 token locally."""
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    now = datetime.now(timezone.utc)
    token = jwt.encode(
        {
            "iss": ISSUER, "aud": RESOURCE, "sub": "learner", "client_id": "jwt-lab",
            "scope": "mcp:read", "iat": now, "exp": now + timedelta(minutes=5),
        },
        private_key, algorithm="RS256", headers={"kid": "ephemeral-lab-key"},
    )
    return jwt.decode(
        token, private_key.public_key(), algorithms=["RS256"],
        issuer=ISSUER, audience=RESOURCE,
        options={"require": ["iss", "aud", "sub", "iat", "exp", "client_id", "scope"]},
    )


if __name__ == "__main__":
    print(demonstrate())
```

Στον παραπάνω κώδικα:

- Υπογράψαμε ένα διακριτικό χρησιμοποιώντας RS256 και ένα παραγόμενο ιδιωτικό κλειδί RSA.
- Προσθέσαμε αξιώσεις εκδότη, κοινού, υποκειμένου, αναγνωριστικού πελάτη, scope, χρόνου έκδοσης και λήξης
  και, στη συνέχεια, επαληθεύσαμε το διακριτικό με το αντίστοιχο δημόσιο κλειδί.

**TypeScript**

Εδώ θα χρειαστούμε ορισμένες εξαρτήσεις που θα μας βοηθήσουν να δημιουργήσουμε το διακριτικό JWT.
Ακολουθήστε τον [οδηγό λύσης TypeScript](./solution/typescript/README.md) για τη
ρύθμιση. Η γεννήτριά του αντικαθιστά το `.env.token` χωρίς να εκτυπώνει το διακριτικό ή να
τροποποιεί το `.env`. Μην κοινοποιείτε το διακριτικό και μην υποβάλετε το αρχείο στο αποθετήριο.
Σε συστήματα POSIX, η γεννήτρια περιορίζει την πρόσβαση σε νέα και υπάρχοντα αρχεία διακριτικών
μόνο στον κάτοχο, πριν από την εγγραφή. Στα Windows, περιορίστε εσείς τη λίστα ελέγχου πρόσβασης (ACL) του αρχείου·
τα bit δικαιωμάτων POSIX δεν παρέχουν προστασία ACL στα Windows.

Εξαρτήσεις

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Τώρα που έχουμε όλα όσα χρειαζόμαστε, ας δημιουργήσουμε την κεφαλίδα και το φορτίο δεδομένων και, μέσω αυτών, το κωδικοποιημένο διακριτικό.

```typescript
import jwt from 'jsonwebtoken';
import fs from 'fs';
import path from 'path';
import { pathToFileURL } from "node:url";
import { config } from "dotenv";

config();
const secretKey = process.env.JWT_SECRET;
if (!secretKey || Buffer.byteLength(secretKey) < 32) {
    throw new Error("Set JWT_SECRET to at least 32 random bytes for this local lesson");
}

export function createToken() {
    // Define the payload
    const payload = {
        sub: '1234567890',
        name: 'User usersson',
        admin: true,
        iat: Math.floor(Date.now() / 1000), // Issued at
        exp: Math.floor(Date.now() / 1000) + 60 * 60, // Expires in 1 hour
        scopes: ["Admin.Write", "User.Read"]
    };

    // Define the header (optional, jsonwebtoken sets defaults)
    const header = {
        alg: 'HS256',
        typ: 'JWT'
    };

    // Create the token
    const token = jwt.sign(payload, secretKey, {
        algorithm: 'HS256',
        header: header,
        issuer: "local-mcp-lesson",
        audience: "http://127.0.0.1:8000/mcp"
    });

    const fd = fs.openSync(path.join(process.cwd(), '.env.token'), 'w', 0o600);
    try {
        if (process.platform !== "win32") fs.fchmodSync(fd, 0o600);
        fs.writeFileSync(fd, `token=${token}\n`);
    } finally {
        fs.closeSync(fd);
    }
    console.log('Token stored in .env.token; keep this file private.');
}

export function verifyToken(token: string): { name: string; scopes: string[] } | null {
    try {
        const decoded = jwt.verify(token, secretKey, {
            algorithms: ["HS256"],
            issuer: "local-mcp-lesson",
            audience: "http://127.0.0.1:8000/mcp",
        });
        if (typeof decoded === "string" || typeof decoded.name !== "string"
            || !Array.isArray(decoded.scopes) || !decoded.scopes.every(scope => typeof scope === "string")) {
            console.error("Token has invalid name or scopes");
            return null;
        }
        return { name: decoded.name, scopes: decoded.scopes };
    } catch (err) {
        console.error('Token verification failed:', err);
        return null;
    }
}

// if run as script, create a token
if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
    createToken();
}
```

Αυτό το διακριτικό είναι:

Υπογεγραμμένο με HS256
Έγκυρο για 1 ώρα
Περιλαμβάνει αξιώσεις όπως sub, name, admin, iat και exp.

### -2- Επικύρωση διακριτικού

Θα χρειαστεί επίσης να επικυρώσουμε ένα διακριτικό. Αυτό πρέπει να γίνεται στον διακομιστή, ώστε να διασφαλίζουμε ότι όσα μας στέλνει ο πελάτης είναι πράγματι έγκυρα. Υπάρχουν πολλοί έλεγχοι που πρέπει να κάνουμε, από την επικύρωση της δομής του μέχρι τον έλεγχο της εγκυρότητάς του. Σας προτείνουμε επίσης να προσθέσετε άλλους ελέγχους, ώστε να διαπιστώνετε αν ο χρήστης υπάρχει στο σύστημά σας και άλλα.

Για να επικυρώσουμε ένα διακριτικό, πρέπει να το αποκωδικοποιήσουμε ώστε να μπορούμε να το διαβάσουμε και έπειτα να αρχίσουμε να ελέγχουμε την εγκυρότητά του:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Η `demonstrate` συνάρτηση επαληθεύει την υπογραφή με το δημόσιο κλειδί και
ελέγχει τις ρυθμισμένες αξιώσεις. Οι αποτυχίες επικύρωσης προκαλούν εξαίρεση.

**TypeScript**

Εδώ πρέπει να καλέσουμε την `jwt.verify` για να λάβουμε μια αποκωδικοποιημένη έκδοση του διακριτικού που μπορούμε να αναλύσουμε περαιτέρω. Αν αυτή η κλήση αποτύχει, σημαίνει ότι η δομή του διακριτικού είναι εσφαλμένη ή ότι δεν είναι πλέον έγκυρο. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ΣΗΜΕΙΩΣΗ: όπως αναφέρθηκε προηγουμένως, πρέπει να εκτελούμε πρόσθετους ελέγχους, ώστε να διασφαλίζουμε ότι αυτό το διακριτικό αντιστοιχεί σε χρήστη του συστήματός μας και ότι ο χρήστης έχει τα δικαιώματα που ισχυρίζεται ότι έχει.

Στη συνέχεια, ας εξετάσουμε τον έλεγχο πρόσβασης βάσει ρόλων, γνωστό και ως RBAC.

## Προσθήκη ελέγχου πρόσβασης βάσει ρόλων

Η ιδέα είναι να εκφράσουμε ότι διαφορετικοί ρόλοι έχουν διαφορετικά δικαιώματα. Για παράδειγμα, θεωρούμε ότι ένας διαχειριστής μπορεί να κάνει τα πάντα, ένας κανονικός χρήστης μπορεί να διαβάζει/και να γράφει, ενώ ένας επισκέπτης μπορεί μόνο να διαβάζει. Επομένως, ακολουθούν ορισμένα πιθανά επίπεδα δικαιωμάτων:

- Admin.Write 
- User.Read
- Guest.Read

Οι ρόλοι και τα scopes OAuth δεν είναι το ίδιο: ένα σύστημα ταυτότητας μπορεί να αντιστοιχίζει ρόλους σε
scopes, αλλά τα παρακάτω παραδείγματα ελέγχουν scopes αντί να υλοποιούν αυτήν την
αντιστοίχιση. Ένας έλεγχος σε επίπεδο τελικού σημείου εφαρμόζεται σε κάθε αίτημα· η λεπτομερέστερη
εξουσιοδότηση πρέπει επίσης να επιβάλλεται για μεμονωμένες λειτουργίες.

**Python**

Η [παραπάνω ρύθμιση επαληθευτή](#-2--implement-a-middleware-for-the-server)
χρησιμοποιεί το `required_scopes=["Admin.Write"]` για ολόκληρο το τελικό σημείο. Αλλάξτε αυτήν τη
ρύθμιση για να απαιτείται διαφορετικό scope. Αυτός δεν είναι έλεγχος δικαιωμάτων ανά εργαλείο.

Εκτελέστε τον διακομιστή τοπικά με επικύρωση Host και Origin:

```python
from mcp.server.transport_security import TransportSecuritySettings

security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)
server.run(
    transport="streamable-http", host="127.0.0.1", port=8000,
    stateless_http=True, transport_security=security,
)
```

**TypeScript**

Αυτός ο χειριστής HTTP Node ελέγχει το διακριτικό πριν προωθήσει κάθε αίτημα.

```typescript
import { createServer } from "node:http";
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { localhostHostValidation, toNodeHandler } from "@modelcontextprotocol/node";
import { config } from "dotenv";
import { z } from "zod";
import { verifyToken } from "./util.js";

config();
const port = Number(process.env.PORT ?? 8000);
const allowedOrigins = new Set([`http://127.0.0.1:${port}`, `http://localhost:${port}`]);
const validHost = localhostHostValidation();
const handler = toNodeHandler(createMcpHandler(() => {
  const server = new McpServer({ name: "authorized-files", version: "1.0.0" });
  server.registerTool("process-files", {
    description: "Process the explicitly supplied filenames for this request",
    inputSchema: z.object({ files: z.array(z.enum(["sales1.csv", "sales2.csv", "sales3.csv"])) }),
  }, async ({ files }) => ({
    content: [{ type: "text", text: `Files processed: ${new Set(files).size}` }],
  }));
  return server;
}, { legacy: "reject" }), { onerror: console.error });

createServer(async (req, res) => {
  if (!validHost(req, res)) return;
  if (req.headers.origin && !allowedOrigins.has(req.headers.origin)) {
    res.writeHead(403).end("Forbidden origin"); return;
  }
  const authorization = req.headers.authorization;
  const claims = authorization?.startsWith("Bearer ") ? verifyToken(authorization.slice(7)) : null;
  if (!claims) {
    res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-jwt-lesson"' }).end("Unauthorized"); return;
  }
  if (!["user1", "User usersson"].includes(claims.name) || !claims.scopes.includes("User.Read")) {
    res.writeHead(403).end("Forbidden: unknown user or insufficient scopes"); return;
  }
  if (req.url !== "/mcp") { res.writeHead(404).end("Not found"); return; }
  await handler(req, res);
}).listen(port, "127.0.0.1", () => console.error(`MCP listening on http://127.0.0.1:${port}/mcp`));
```

Ο χειριστής χρησιμοποιεί `verifyToken`και στη συνέχεια ελέγχει μια μικρή, σταθερά κωδικοποιημένη
λίστα χρηστών για εκπαιδευτικούς σκοπούς και το `User.Read` πεδίο scope. Μια πραγματική εφαρμογή χρειάζεται αξιόπιστα δεδομένα ταυτότητας
και κανόνες εξουσιοδότησης κατάλληλους για κάθε λειτουργία.

Ο client στέλνει το JWT που δημιούργησε στον τοπικό χειριστή:

```typescript
import { Client, StreamableHTTPClientTransport } from "@modelcontextprotocol/client";
import { readGeneratedToken } from "./token-file.js";

const token = readGeneratedToken();
const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
try {
  await client.connect(new StreamableHTTPClientTransport(new URL("http://127.0.0.1:8000/mcp"), {
    requestInit: { headers: { Authorization: `Bearer ${token}` } },
  }));
  console.log("Available tools:", await client.listTools());
  console.log("Result:", await client.callTool({
    name: "process-files", arguments: { files: ["sales1.csv", "sales2.csv", "sales3.csv"] },
  }));
} finally {
  await client.close();
}
```

Στη συνέχεια, ελέγξτε την εξουσιοδότηση για ένα συγκεκριμένο εργαλείο MCP.

### -3- Προσθήκη RBAC στο MCP

Η εξουσιοδότηση μπορεί επίσης να χρειάζεται να διαφέρει ανά εργαλείο, πόρο ή prompt. Αυτό το
παράδειγμα ελέγχει το scope ενός token και όχι απευθείας έναν ρόλο. Ένα σύστημα βασισμένο σε ρόλους θα
χρειαζόταν επίσης μια αξιόπιστη αντιστοίχιση ρόλων σε δικαιώματα. Το Python SDK καθιστά
το επαληθευμένο διακριτικό πρόσβασης διαθέσιμο σε έναν χειριστή εργαλείου:

```python
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.mcpserver.exceptions import ToolError

def require_scope(required: str) -> None:
    token = get_access_token()
    if token is None or required not in token.scopes:
        raise ToolError("Insufficient permission")

@server.tool()
def admin_status() -> str:
    require_scope("Admin.Write")
    return "The authenticated caller has Admin.Write."
```

Ο παραπάνω χειριστής TypeScript ελέγχει `User.Read` το scope για ολόκληρο το endpoint· δεν
υλοποιεί εξουσιοδότηση ανά εργαλείο. Προσθέστε έναν έλεγχο ειδικό για το αίτημα πριν
εκτελέσετε οποιαδήποτε προνομιούχα λειτουργία, αντί να βασίζεστε μόνο σε εκείνον τον
έλεγχο του endpoint.

### Συνοψίζοντας

Δοκιμάστε να εφαρμόσετε τους ελέγχους ταυτοποίησης και scope στις παρακάτω εργασίες.

## Εργασία 1: Δημιουργήστε έναν διακομιστή και έναν client MCP χρησιμοποιώντας ένα διαπιστευτήριο bearer

Εδώ θα αξιοποιήσετε όσα μάθατε σχετικά με την αποστολή διαπιστευτηρίων μέσω κεφαλίδων.

## Λύση 1

[Λύση 1](./code/README.md)

## Εργασία 2: Αναβαθμίστε τη λύση της Εργασίας 1 ώστε να χρησιμοποιεί JWT

Πάρτε την πρώτη λύση, αλλά αυτή τη φορά ας τη βελτιώσουμε. 

Αντικαταστήστε το τοπικό, σταθερό διαπιστευτήριο bearer με την άσκηση JWT.

## Λύση 2

[Λύση 2](./solution/README.md)

## Πρόκληση

Προσθέστε ελέγχους scope ανά εργαλείο, όπως αυτούς στην ενότητα «Προσθήκη RBAC στο MCP». Για έλεγχο πρόσβασης βασισμένο σε
ρόλους, ορίστε και επιβάλετε επίσης μια αξιόπιστη αντιστοίχιση ρόλων σε δικαιώματα.

## Σύνοψη

Αυτό το μάθημα παρουσιάζει την ταυτοποίηση, την εξουσιοδότηση, τα JSON Web Tokens ((JWT),),
καθώς και τον έλεγχο πρόσβασης βάσει ρόλων ((RBAC)). Τα τοπικά παραδείγματα είναι εκπαιδευτικά εργαλεία,
όχι υποκατάστατο των ελέγχων ταυτότητας και εξουσιοδότησης για παραγωγική χρήση.

Δημιουργήσαμε μια στέρεη βάση με προσαρμοσμένα JWT, αλλά καθώς κλιμακώνουμε, περνάμε σε ένα μοντέλο ταυτότητας που βασίζεται σε πρότυπα. Η υιοθέτηση ενός IdP όπως το Entra ή το Keycloak μάς επιτρέπει να αναθέσουμε την έκδοση, την επικύρωση και τη διαχείριση του κύκλου ζωής των token σε μια αξιόπιστη πλατφόρμα — ώστε να επικεντρωθούμε στη λογική της εφαρμογής και στην εμπειρία χρήστη.

Για αυτό, έχουμε ένα πιο [προχωρημένο κεφάλαιο για το Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Ελέγξτε την κατανόησή σας

1. Ποια είναι η διαφορά μεταξύ ταυτοποίησης και εξουσιοδότησης;
2. Σημαίνει η κατοχή ενός token ότι ο καλών μπορεί να χρησιμοποιήσει κάθε εργαλείο;

Η ταυτοποίηση καθορίζει ποιος είναι ο καλών. Η εξουσιοδότηση καθορίζει τι
μπορεί να κάνει αυτός ο καλών. Ελέγχετε την εξουσιοδότηση για κάθε εργαλείο· ένα token από μόνο του δεν
παρέχει πρόσβαση σε κάθε λειτουργία.

## Τι ακολουθεί

- Επόμενο: [OAuth για MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  και στη συνέχεια [Ασφάλεια Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Προαιρετικά: [Ρύθμιση άλλων κεντρικών υπολογιστών MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->