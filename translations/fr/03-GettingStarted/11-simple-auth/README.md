# Authentification simple

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Intermédiaire. **Durée estimée :** 60 à 120 minutes, hors installation.
**Prérequis :** [Sécurité MCP](../../02-Security/README.md) et un serveur MCP
local fonctionnel.

**Parcours :** [Précédent : Sécurité MCP](../../02-Security/README.md) |
[Suivant : OAuth pour MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Cette leçon présente les identifiants et la validation des jetons avant la leçon
sur OAuth. Un serveur d'autorisation émet des jetons d'accès ; le serveur MCP est un
serveur de ressources qui les valide avant d'accorder l'accès. L'exemple Python
nécessite un émetteur externe. Les exemples TypeScript utilisent des identifiants
pédagogiques locaux et ne constituent pas une implémentation OAuth complète.

## Authentification et autorisation : de quoi parle-t-on ?

L'authentification et l'autorisation désignent deux opérations distinctes :

- **L'authentification** établit l'identité d'un appelant.
- **L'autorisation** consiste à déterminer si un utilisateur doit avoir accès aux ressources précises qu'il demande, par exemple ces commandes ou ces produits, ou encore s'il est autorisé à lire le contenu sans pouvoir le supprimer.

## Identifiants : comment indiquer au système qui nous sommes

Un client présente un identifiant à un serveur. Il peut s'agir d'un mot de passe, d'une
clé API ou d'un jeton d'accès. Une clé API ou un jeton au porteur n'identifie pas nécessairement
une personne en particulier.

Cela consiste à l'envoyer dans un en-tête nommé "Authorization", comme suit :

```http
Authorization: Bearer secret123
```

Ceci présente un identifiant au porteur dans un exemple simplifié, et non une authentification HTTP Basic. Basic utilise une autre forme d'en-tête, `Authorization: Basic <base64(username:password)>`. Ne codez jamais en dur l'un ou l'autre type de secret dans une application réelle. Le déroulement général est le suivant :

L'utilisateur demande des données au client. Le client envoie la requête et son
identifiant au serveur. Le serveur renvoie les données ou répond par
401 lorsque l'identifiant n'est pas valide.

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

Une couche d'authentification vérifie les identifiants avant l'exécution du gestionnaire MCP.
L'[exercice Python](#-2--implement-a-middleware-for-the-server) configure
le SDK pour valider les jetons fournis par l'émetteur et exiger la portée `Admin.Write`.
Il vérifie également qu'une requête sans identifiants reçoit un défi d'authentification 401.
L'[exercice client TypeScript](#-3--send-web-request-with-credential-via-header)
envoie un jeton au porteur au serveur pédagogique local.

L'exemple de base Python exige quant à lui `mcp:read` ; demandez un jeton avec la
portée requise par le serveur que vous exécutez.

Le serveur rejette les identifiants manquants ou non valides avec un code 401. Un identifiant valide
dépourvu des permissions nécessaires peut recevoir un code 403.

## Exercice : Implémenter l'authentification

Mettons nos connaissances en pratique en essayant de l'implémenter. Voici le plan :

Serveur

- Créer un serveur web et une instance MCP.
- Implémenter un middleware pour le serveur.

Client 

- Envoyer une requête web avec un identifiant dans un en-tête.

### -1- Créer un serveur web et une instance MCP

> [!NOTE]
> Les exemples TypeScript utilisent le SDK modulaire 2.4.0 avec des requêtes
> `2026-07-28` authentifiées et autonomes. Il n'y a ni échange d'initialisation
> ni identifiant de session de protocole. Voir
> [Ce qui a changé dans MCP : la spécification 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

Dans un premier temps, nous devons créer l'instance du serveur web et le serveur MCP.

**Python**

Créez un serveur MCP avec les interfaces d'authentification du SDK Python 2.3.0
et exécutez son application HTTP sans état. Suivez les instructions de
[configuration de l'exemple de base](./code/basic/python/README.md) ou de
[configuration de la solution](./solution/python/README.md) dans un environnement séparé.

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

Dans ce code, nous :

- Configurons le vérificateur, la portée requise et les métadonnées de la ressource protégée.
- Enregistrons un outil d'horloge et exécutons le serveur sur l'interface de bouclage avec des vérifications de Host et Origin.

**TypeScript**

Ici, nous créons une instance de serveur MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Utilisez `createMcpHandler` pour créer un nouveau serveur pour chaque requête. Authentifiez la requête avant de la transmettre à `toNodeHandler` ; ne stockez pas les transports de session :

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

Le gestionnaire traite les requêtes HTTP modernes individuellement. Il n'initialise pas de sessions et n'ouvre pas de flux GET autonomes.

Ensuite, validez l'identifiant reçu avant de traiter les requêtes MCP.

### -2- Implémenter un middleware pour le serveur

La couche d'authentification vérifie l'en-tête `Authorization` avant qu'une requête
puisse lister les outils, lire une ressource ou appeler une autre fonctionnalité MCP. Le SDK Python
fournit cette couche ; l'exemple TypeScript effectue sa propre vérification locale du jeton.

**Python**

Le SDK fournit la couche d'authentification. Une fois le serveur en cours d'exécution, testez une
requête qui omet l'en-tête `Authorization` :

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

Ici, nous envoyons un message 401 non autorisé, car l'authentification du client échoue.

Un identifiant non valide devrait également entraîner une réponse 401 Unauthorized. Un identifiant valide
sans permission peut recevoir une réponse 403 Forbidden. Configurez le vérificateur du SDK :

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

L'implémentation `JWTVerifier` de la solution valide l'émetteur,
l'audience, la signature, l'expiration et les revendications requises à l'aide du JWKS de l'émetteur
(JSON Web Key Set) :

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

Ne placez pas les identifiants dans le code source et configurez l'émetteur de confiance et
ses clés au moyen d'une configuration de déploiement fiable.

**TypeScript**

Le serveur HTTP Node ci-dessus vérifie les identifiants avant de transmettre les requêtes.

Nous devons :

- Accéder à la variable de requête pour vérifier l'identifiant transmis dans la propriété `Authorization`.
- Valider l'identifiant et, s'il est valide, laisser la requête se poursuivre afin que la requête MCP du client puisse effectuer l'opération demandée (par exemple lister les outils, lire une ressource ou toute autre opération liée à MCP).

Tout d'abord, exigez un jeton pédagogique côté serveur au démarrage :

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Ensuite, comparez l'identifiant de la requête et rejetez-le s'il est absent ou non valide :

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Un identifiant non valide entraîne une réponse 401. Un identifiant valide disposant de permissions insuffisantes pour une opération entraîne une réponse 403.

Une requête acceptée est transmise au gestionnaire MCP :

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Nous avons configuré le serveur web pour accepter un middleware qui vérifie l'identifiant que le client est censé nous envoyer. Qu'en est-il du client lui-même ?

### -3- Envoyer une requête web avec un identifiant dans un en-tête

Nous devons nous assurer que le client transmet l'identifiant dans l'en-tête. Comme nous allons utiliser un client MCP pour cela, nous devons déterminer comment procéder.

**Python**

Pour le client, nous devons transmettre un en-tête contenant notre identifiant, comme suit :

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

Notez comment nous renseignons la propriété `headers` du client HTTP, comme suit : `headers={"Authorization": f"Bearer {token}"}`. Dans le SDK Python 2.x, les en-têtes, les délais d'attente et l'authentification sont configurés sur le `httpx2.AsyncClient` que vous transmettez à `streamable_http_client`.

**TypeScript**

Nous pouvons procéder en deux étapes :

1. Renseigner un objet de configuration avec notre identifiant.
2. Transmettre l'objet de configuration au transport.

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

Vous voyez ci-dessus comment nous avons dû créer un objet `options` et placer nos en-têtes dans la propriété `requestInit`.

IMPORTANT : Comment améliorer cette solution ? L'implémentation actuelle présente quelques problèmes. Tout d'abord, transmettre un identifiant de cette façon est assez risqué si vous n'utilisez pas au minimum HTTPS. Même dans ce cas, l'identifiant peut être volé ; il vous faut donc un système permettant de révoquer facilement le jeton et d'ajouter des vérifications, comme son origine géographique ou la fréquence excessive des requêtes (comportement de type bot). Bref, de nombreux points sont à prendre en compte. 

Cet exemple local est un point de départ pour l'apprentissage, et non une conception
d'authentification destinée à la production. Découvrez ensuite le format JSON Web Token (JWT) et les
vérifications supplémentaires nécessaires à une conception fondée sur des jetons.

## JSON Web Tokens, JWT

Un JWT contient des revendications et est souvent signé afin que son destinataire puisse vérifier son
intégrité. Un JWT seul n'authentifie pas un appelant et ne garantit pas une
autorisation sécurisée :

- **Valider avant utilisation.** Vérifiez la signature, l'algorithme autorisé, l'émetteur,
  l'audience, l'expiration et toute autre revendication requise par votre politique. Décoder un jeton
  ne constitue pas une validation.
- **Limiter l'accès.** Vérifiez les portées ou les rôles pour chaque opération. Les revendications
  n'appliquent pas automatiquement les permissions et une charge utile signée n'est pas nécessairement
  chiffrée.
- **Protéger les identifiants.** Utilisez HTTPS en dehors de l'interface de bouclage locale, évitez de partager
  les jetons et utilisez des durées de validité courtes adaptées à l'application.
- **Prévoir la révocation.** Un jeton autonome ne fournit pas automatiquement de
  mécanisme de révocation ou d'introspection. Ceux-ci nécessitent la prise en charge par le système d'identité
  et le serveur de ressources.

Les fournisseurs d'identité peuvent émettre des jetons dans le cadre des flux OAuth et OpenID Connect.
Cet exercice local illustre le fonctionnement des jetons, et non un flux OAuth complet.

## Découverte de la validation JWT

Dans les grandes lignes, les changements à apporter sont les suivants :

- **Apprendre à construire un jeton JWT** et le préparer à être envoyé du client au serveur.
- **Valider un jeton JWT** et, s'il est valide, laisser le client accéder à nos ressources.
- **Sécuriser le stockage du jeton**. Déterminer comment stocker ce jeton.
- **Protéger les routes**. Nous devons protéger les routes et, dans notre cas, certaines fonctionnalités MCP.
- **Envisager le renouvellement des jetons**. Un système d'identité en production peut émettre et renouveler
  des jetons d'actualisation ; cet exercice local n'implémente pas ce flux.

### -1- Construire un jeton JWT

Tout d'abord, un jeton JWT comporte les parties suivantes :

- **en-tête**, algorithme utilisé et type de jeton.
- **charge utile**, revendications, comme sub (l'utilisateur ou l'entité représenté par le jeton. Dans un contexte d'authentification, il s'agit généralement de l'identifiant utilisateur), exp (sa date d'expiration) role (le rôle)
- **signature**, signée avec un secret ou une clé privée.

Pour cela, nous devrons construire l'en-tête, la charge utile et le jeton encodé.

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

Dans le code ci-dessus, nous avons :

- Signé un jeton à l'aide de RS256 et d'une clé privée RSA générée.
- Ajouté les revendications d'émetteur, d'audience, de sujet, d'identifiant client, de portée, de date d'émission et d'expiration,
  puis vérifié le jeton avec la clé publique correspondante.

**TypeScript**

Ici, nous aurons besoin de quelques dépendances pour nous aider à construire le jeton JWT.
Suivez le [guide de la solution TypeScript](./solution/typescript/README.md) pour
la configuration. Son générateur remplace `.env.token` sans afficher le jeton ni
modifier `.env`. Ne partagez pas le jeton et ne commitez pas le fichier.
Sur les systèmes POSIX, le générateur limite l'accès aux fichiers de jetons nouveaux et existants
à leur propriétaire avant l'écriture. Sous Windows, restreignez vous-même l'ACL du fichier ;
les bits de mode POSIX ne fournissent pas de protection par ACL Windows.

Dépendances

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Maintenant que tout est en place, créons l'en-tête et la charge utile, puis le jeton encodé à partir de ceux-ci.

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

Ce jeton est :

Signé avec HS256
Valide pendant 1 heure
Contient des revendications comme sub, name, admin, iat et exp.

### -2- Valider un jeton

Nous devrons également valider un jeton côté serveur pour nous assurer que ce que le client nous envoie est bien valide. De nombreuses vérifications sont nécessaires, de sa structure à sa validité. Nous vous encourageons également à ajouter d'autres vérifications, notamment pour déterminer si l'utilisateur se trouve dans votre système.

Pour valider un jeton, nous devons le décoder afin de pouvoir le lire, puis commencer à vérifier sa validité :

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

La fonction `demonstrate` vérifie la signature avec la clé publique et
contrôle les revendications configurées. Les échecs de validation déclenchent une exception.

**TypeScript**

Ici, nous devons appeler `jwt.verify` pour obtenir une version décodée du jeton que nous pourrons analyser plus en détail. Si cet appel échoue, cela signifie que la structure du jeton est incorrecte ou qu'il n'est plus valide. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

REMARQUE : comme indiqué précédemment, nous devons effectuer des vérifications supplémentaires pour nous assurer que ce jeton désigne un utilisateur de notre système et que celui-ci dispose des droits qu'il prétend avoir.

Examinons maintenant le contrôle d'accès basé sur les rôles, également appelé RBAC.

## Ajouter un contrôle d'accès basé sur les rôles

L'idée est d'exprimer que différents rôles disposent de permissions différentes. Par exemple, nous supposons qu'un administrateur peut tout faire, qu'un utilisateur normal peut lire et écrire et qu'un invité peut uniquement lire. Voici donc quelques niveaux de permission possibles :

- Admin.Write 
- User.Read
- Guest.Read

Les rôles et les portées OAuth ne sont pas identiques : un système d'identité peut associer des rôles à des
portées, mais les exemples suivants vérifient les portées plutôt que d'implémenter cette
association. Une vérification portant sur l'ensemble du point de terminaison s'applique à chaque requête ; une autorisation
plus granulaire doit également être appliquée à chaque opération.

**Python**

La [configuration précédente du vérificateur](#-2--implement-a-middleware-for-the-server)
utilise `required_scopes=["Admin.Write"]` pour l'ensemble du point de terminaison. Modifiez ce
paramètre pour exiger une autre portée. Il ne s'agit pas d'une vérification des permissions par outil.

Exécutez le serveur localement avec la validation de Host et Origin :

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

Ce gestionnaire HTTP Node vérifie le jeton avant de transmettre chaque requête.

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

Le gestionnaire utilise `verifyToken`, puis vérifie une petite liste codée en dur d’utilisateurs
de démonstration et la portée `User.Read`. Une véritable application a besoin de données d’identité
fiables et de règles d’autorisation adaptées à chaque opération.

Le client envoie son JWT généré au gestionnaire local :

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

Ensuite, vérifiez l’autorisation pour un outil MCP précis.

### -3- Ajouter le RBAC à MCP

L’autorisation peut également devoir varier selon l’outil, la ressource ou l’invite. Cet
exemple vérifie la portée d’un jeton, et non directement un rôle. Un système fondé sur les rôles
nécessiterait également une correspondance fiable entre les rôles et les permissions. Le SDK Python rend
le jeton d’accès vérifié disponible dans un gestionnaire d’outil :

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

Le gestionnaire TypeScript ci-dessus vérifie `User.Read` pour l’ensemble du point de terminaison ; il
n’implémente pas d’autorisation par outil. Ajoutez une vérification propre à la requête avant
d’effectuer toute opération privilégiée, plutôt que de vous fier uniquement à cette vérification
du point de terminaison.

### Pour résumer

Essayez d’appliquer les vérifications d’authentification et de portée dans les exercices ci-dessous.

## Exercice 1 : Créer un serveur et un client MCP utilisant un identifiant porteur

Vous allez ici mettre en pratique ce que vous avez appris sur l’envoi d’identifiants dans les en-têtes.

## Solution 1

[Solution 1](./code/README.md)

## Exercice 2 : Mettre à niveau la solution de l’exercice 1 pour utiliser un JWT

Reprenez la première solution, mais cette fois, améliorons-la. 

Remplacez l’identifiant porteur local fixe par l’exercice sur les JWT.

## Solution 2

[Solution 2](./solution/README.md)

## Défi

Ajoutez des vérifications de portée par outil, comme dans « Ajouter le RBAC à MCP ». Pour le contrôle d’accès
fondé sur les rôles, définissez et appliquez également une correspondance fiable entre les rôles et les permissions.

## Résumé

Cette leçon présente l’authentification, l’autorisation, les jetons Web JSON (JWT)
et le contrôle d’accès fondé sur les rôles (RBAC). Les exemples locaux sont des outils pédagogiques,
et non des substituts aux contrôles d’identité et d’autorisation d’un environnement de production.

Nous avons établi de solides bases avec des JWT personnalisés, mais à mesure que nous passons à l’échelle, nous nous orientons vers un modèle d’identité fondé sur des normes. Adopter un fournisseur d’identité comme Entra ou Keycloak nous permet de confier l’émission, la validation et la gestion du cycle de vie des jetons à une plateforme fiable — et de nous concentrer ainsi sur la logique de l’application et l’expérience utilisateur.

Pour cela, nous proposons un [chapitre plus avancé sur Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Vérifiez votre compréhension

1. Quelle est la différence entre l’authentification et l’autorisation ?
2. Le fait de posséder un jeton signifie-t-il qu’un appelant peut invoquer tous les outils ?

L’authentification établit l’identité de l’appelant. L’autorisation détermine ce que
cet appelant peut faire. Vérifiez l’autorisation pour chaque outil ; un jeton seul ne
donne pas accès à toutes les opérations.

## Et ensuite

- Ensuite : [OAuth pour MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  suivi de [la sécurité Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Facultatif : [Configurer d’autres hôtes MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->