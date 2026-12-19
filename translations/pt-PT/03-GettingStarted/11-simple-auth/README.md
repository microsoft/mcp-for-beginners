# Autenticação simples

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Estimativa de duração:** 60–120 minutos, sem contar com a configuração.
**Pré-requisito:** [Segurança do MCP](../../02-Security/README.md) e um
servidor MCP local funcional.

**Percurso:** [Anterior: Segurança do MCP](../../02-Security/README.md) |
[Seguinte: OAuth para MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Esta lição apresenta as credenciais e a validação de tokens antes da lição sobre OAuth. Um
servidor de autorização emite tokens de acesso; o servidor MCP é um
servidor de recursos que os valida antes de conceder acesso. O exemplo em Python
requer um emissor externo. Os exemplos em TypeScript usam credenciais locais de
demonstração e não constituem uma implementação completa de OAuth.

## O que queremos dizer com autenticação?

Autenticação é a abreviatura de autenticação e autorização. A ideia é que temos de fazer duas coisas:

- **Autenticação** estabelece a identidade de quem faz o pedido.
- **Autorização**, é o processo de determinar se um utilizador deve ter acesso a estes recursos específicos que solicita, por exemplo, estas encomendas ou estes produtos, ou se tem autorização para ler o conteúdo, mas não para o eliminar.

## Credenciais: como indicamos ao sistema quem somos

Um cliente apresenta uma credencial a um servidor. Alguns exemplos são uma palavra-passe, uma chave de
API ou um token de acesso. Uma chave de API ou um token bearer não identifica necessariamente
uma pessoa específica.

Isto implica enviá-la através de um cabeçalho chamado "Authorization", assim:

```http
Authorization: Bearer secret123
```

Isto mostra uma credencial bearer num exemplo fictício, não a autenticação HTTP Basic. O Basic usa um formato de cabeçalho diferente, `Authorization: Basic <base64(username:password)>`. Nunca inclua nenhum dos tipos de segredo diretamente no código de uma aplicação real. O fluxo geral funciona da seguinte forma:

O utilizador pede dados ao cliente. O cliente envia o pedido e a respetiva
credencial ao servidor. O servidor devolve dados ou responde com
401 quando a credencial não é válida.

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

Uma camada de autenticação verifica as credenciais antes de o processador MCP ser executado.
O [exercício de Python](#-2--implement-a-middleware-for-the-server) configura
o SDK para validar tokens fornecidos pelo emissor e exigir o `Admin.Write` âmbito.
Também verifica se um pedido sem credenciais recebe um desafio 401.
O [exercício do cliente TypeScript](#-3--send-web-request-with-credential-via-header)
envia um token bearer para o servidor local de demonstração.

O exemplo básico em Python requer `mcp:read` em vez disso; peça um token com o
âmbito exigido pelo servidor que está a executar.

O servidor rejeita credenciais em falta ou inválidas com 401. Uma credencial válida
sem as permissões necessárias pode receber 403.

## Exercício: implementar a autenticação

Vamos aplicar o que aprendemos e tentar implementar isto. Eis o plano:

Servidor

- Criar um servidor Web e uma instância MCP.
- Implementar um middleware para o servidor.

Cliente 

- Enviar um pedido Web com uma credencial no cabeçalho.

### -1- Criar um servidor Web e uma instância MCP

> [!NOTE]
> Os exemplos em TypeScript usam o SDK modular 2.4.0 com pedidos
> autenticados e `2026-07-28` autónomos. Não existe handshake de inicialização
> nem ID de sessão do protocolo. Consulte
> [O que mudou no MCP: especificação de 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

No primeiro passo, temos de criar a instância do servidor Web e o servidor MCP.

**Python**

Criar um servidor MCP com as interfaces de autenticação do SDK Python 2.3.0
e executar a respetiva aplicação HTTP sem estado. Siga a
[configuração do exemplo básico](./code/basic/python/README.md) ou a
[configuração da solução](./solution/python/README.md) num ambiente separado.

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

Neste código:

- Configuramos o verificador, o âmbito obrigatório e os metadados do recurso protegido.
- Registamos uma ferramenta de relógio e executamos o servidor em loopback com verificações de Host e Origin.

**TypeScript**

Aqui criamos uma instância do servidor MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Use `createMcpHandler` para criar um servidor novo para cada pedido. Autentique antes de encaminhar para `toNodeHandler`; não armazene transportes de sessão:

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

O processador serve HTTP moderno por pedido. Não inicializa sessões nem abre fluxos GET autónomos.

Em seguida, valide a credencial recebida antes de processar pedidos MCP.

### -2- Implementar um middleware para o servidor

A camada de autenticação verifica o cabeçalho `Authorization` antes de um pedido
poder listar ferramentas, ler um recurso ou invocar outra funcionalidade MCP. O SDK Python
fornece esta camada; o exemplo em TypeScript efetua a sua própria verificação local do token.

**Python**

O SDK fornece a camada de autenticação. Com o servidor em execução, verifique um
pedido sem o cabeçalho `Authorization` :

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

Aqui enviamos uma mensagem 401 Unauthorized, uma vez que a autenticação do cliente falha.

Uma credencial inválida também deve devolver 401 Unauthorized. Uma credencial válida
sem as permissões necessárias pode receber 403 Forbidden. Configure o verificador do SDK:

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

A `JWTVerifier` implementação da solução valida o emissor,
o destinatário, a assinatura, a validade e as declarações obrigatórias através do JWKS do emissor
((conjunto de chaves Web JSON)):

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

Não inclua credenciais no código-fonte e configure o emissor fidedigno e
as respetivas chaves através de uma configuração de implementação fidedigna.

**TypeScript**

O servidor HTTP Node acima verifica as credenciais antes de encaminhar os pedidos.

Temos de:

- Interagir com a variável do pedido para verificar a credencial recebida na `Authorization` propriedade.
- Validar a credencial e, se for válida, deixar o pedido prosseguir para que o pedido MCP do cliente execute a ação prevista (por exemplo, listar ferramentas, ler um recurso ou qualquer outra operação MCP).

Primeiro, exija um token de demonstração do lado do servidor no arranque:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Em seguida, compare a credencial do pedido e rejeite-a se estiver em falta ou for inválida:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Uma credencial inválida devolve 401. Uma credencial válida sem permissões suficientes para uma operação devolve 403.

Um pedido aceite prossegue para o processador MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Configurámos o servidor Web para aceitar um middleware que verifica a credencial que esperamos que o cliente nos envie. E o próprio cliente?

### -3- Enviar um pedido Web com uma credencial no cabeçalho

Temos de garantir que o cliente envia a credencial no cabeçalho. Como vamos usar um cliente MCP para o fazer, temos de perceber como.

**Python**

No cliente, temos de enviar um cabeçalho com a nossa credencial, assim:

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

Repare como preenchemos a `headers` propriedade do cliente HTTP, assim `headers={"Authorization": f"Bearer {token}"}`. No SDK Python 2.x, os cabeçalhos, os tempos limite e a autenticação são configurados no `httpx2.AsyncClient` que é passado a `streamable_http_client`.

**TypeScript**

Podemos fazê-lo em dois passos:

1. Preencher um objeto de configuração com a nossa credencial.
2. Passar o objeto de configuração ao transporte.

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

Aqui pode ver acima que tivemos de criar um objeto `options` e colocar os nossos cabeçalhos na propriedade `requestInit` .

IMPORTANTE: Como podemos melhorar isto? Bem, a implementação atual tem alguns problemas. Para começar, passar uma credencial desta forma é bastante arriscado, a menos que use, no mínimo, HTTPS. Mesmo assim, a credencial pode ser roubada, por isso é necessário um sistema que permita revogar facilmente o token e acrescentar verificações adicionais, como a localização geográfica de origem e se os pedidos são demasiado frequentes (comportamento semelhante ao de um bot). Em suma, há muitas questões a considerar. 

Este exemplo local é um ponto de partida para aprendizagem, não um desenho de
autenticação para produção. Em seguida, explore o formato JSON Web Token ((JWT)) e as
verificações adicionais de que um desenho baseado em tokens necessita.

## JSON Web Tokens (JWT)

Um JWT contém declarações e é frequentemente assinado para que o destinatário possa verificar a sua
integridade. Por si só, um JWT não autentica quem faz o pedido nem garante uma
autorização segura:

- **Validar antes de usar.** Verifique a assinatura, o algoritmo permitido, o emissor,
  o destinatário, a validade e quaisquer outras declarações exigidas pela sua política. Descodificar um token
  não é o mesmo que validá-lo.
- **Limitar o acesso.** Verifique os âmbitos ou as funções em cada operação. As declarações não
  impõem automaticamente permissões, e um payload assinado não é necessariamente
  cifrado.
- **Proteger as credenciais.** Use HTTPS fora do loopback local, evite partilhar
  tokens e defina períodos de validade curtos e adequados à aplicação.
- **Planear a revogação.** Um token autónomo não fornece automaticamente
  revogação nem introspeção. Estas funcionalidades requerem suporte do sistema de identidade
  e do servidor de recursos.

Os fornecedores de identidade podem emitir tokens como parte dos fluxos OAuth e OpenID Connect.
Este exercício local demonstra o funcionamento dos tokens, não um fluxo OAuth completo.

## Explorar a validação de JWT

Assim, as alterações que temos de fazer, em termos gerais, são:

- **Aprender a construir um token JWT** e prepará-lo para ser enviado do cliente para o servidor.
- **Validar um token JWT**, e, se for válido, permitir que o cliente aceda aos nossos recursos.
- **Armazenar os tokens de forma segura**. Como armazenamos este token.
- **Proteger as rotas**. Temos de proteger as rotas; neste caso, temos de proteger as rotas e funcionalidades MCP específicas.
- **Considerar a renovação do token**. Um sistema de identidade de produção pode emitir e renovar
  tokens de atualização; este exercício local não implementa esse fluxo.

### -1- Construir um token JWT

Para começar, um token JWT tem as seguintes partes:

- **cabeçalho**, algoritmo utilizado e tipo de token.
- **payload**, declarações, como sub (o utilizador ou entidade que o token representa. Num cenário de autenticação, é normalmente o ID do utilizador), exp (quando expira) role (a função)
- **assinatura**, assinada com um segredo ou uma chave privada.

Para isso, teremos de construir o cabeçalho e o payload e, com eles, criar o token codificado.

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

No código acima:

- Assinámos um token com RS256 e uma chave privada RSA gerada.
- Adicionámos as declarações de emissor, destinatário, assunto, ID do cliente, âmbito, hora de emissão e validade
  e, em seguida, verificámos o token com a chave pública correspondente.

**TypeScript**

Aqui precisamos de algumas dependências que nos ajudem a construir o token JWT.
Siga o [guia da solução em TypeScript](./solution/typescript/README.md) para a
configuração. O gerador substitui `.env.token` sem imprimir o token nem
alterar `.env`. Não partilhe o token nem submeta o ficheiro ao controlo de versões.
Em sistemas POSIX, o gerador restringe o acesso aos ficheiros de tokens novos e existentes
ao respetivo proprietário antes de escrever. No Windows, restrinja por si próprio a ACL do ficheiro;
os bits de modo POSIX não protegem as ACL do Windows.

Dependências

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Agora que temos isso preparado, vamos criar o cabeçalho e o payload e, a partir deles, criar o token codificado.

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

Este token:

É assinado com HS256
É válido durante 1 hora
Inclui declarações como sub, name, admin, iat e exp.

### -2- Validar um token

Também precisamos de validar um token. Isto deve ser feito no servidor, para garantir que o que o cliente nos envia é realmente válido. Há muitas verificações a fazer, desde validar a estrutura até confirmar a validade. Também se recomenda acrescentar outras verificações para confirmar se o utilizador existe no sistema, entre outras.

Para validar um token, temos de o descodificar para o podermos ler e, em seguida, começar a verificar a sua validade:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

A função `demonstrate` verifica a assinatura com a chave pública e
verifica as declarações configuradas. As falhas de validação geram uma exceção.

**TypeScript**

Aqui temos de chamar `jwt.verify` para obter uma versão descodificada do token que possamos analisar. Se esta chamada falhar, significa que a estrutura do token está incorreta ou que já não é válido. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

NOTA: como referido anteriormente, devemos efetuar verificações adicionais para garantir que este token corresponde a um utilizador do nosso sistema e que o utilizador tem as permissões que o token declara.

Em seguida, vamos analisar o controlo de acesso baseado em funções, também conhecido como RBAC.

## Adicionar controlo de acesso baseado em funções

A ideia é expressar que funções diferentes têm permissões diferentes. Por exemplo, partimos do princípio de que um administrador pode fazer tudo, que um utilizador normal pode ler/e escrever e que um convidado só pode ler. Assim, eis alguns níveis de permissões possíveis:

- Admin.Write 
- User.Read
- Guest.Read

As funções e os âmbitos OAuth não são a mesma coisa: um sistema de identidade pode mapear funções para
âmbitos, mas os exemplos seguintes verificam âmbitos em vez de implementarem esse
mapeamento. Uma verificação ao nível do endpoint aplica-se a todos os pedidos; a autorização mais específica
também tem de ser aplicada a cada operação.

**Python**

A [configuração de verificação anterior](#-2--implement-a-middleware-for-the-server)
usa `required_scopes=["Admin.Write"]` para todo o endpoint. Altere esta
definição para exigir um âmbito diferente. Isto não é uma verificação de permissões por ferramenta.

Execute o servidor localmente com validação de Host e Origin:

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

Este processador HTTP Node verifica o token antes de encaminhar cada pedido.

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

O handler utiliza `verifyToken`, e depois verifica uma pequena lista codificada de utilizadores de demonstração
e o `User.Read` âmbito. Uma aplicação real precisa de dados de identidade fidedignos
e de regras de autorização adequadas a cada operação.

O cliente envia o JWT gerado para o handler local:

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

Em seguida, verifique a autorização para uma ferramenta MCP específica.

### -3- Adicionar RBAC ao MCP

A autorização também pode ter de variar consoante a ferramenta, o recurso ou o prompt. Este
exemplo verifica o âmbito de um token, não diretamente uma função. Um sistema baseado em funções
também precisaria de um mapeamento fidedigno entre funções e permissões. O SDK de Python disponibiliza
o token de acesso verificado num handler de ferramenta:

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

O handler TypeScript acima verifica `User.Read` para todo o endpoint; não
implementa autorização por ferramenta. Adicione uma verificação específica do pedido antes de
executar qualquer operação privilegiada, em vez de confiar apenas nessa
verificação do endpoint.

### Em resumo

Experimente aplicar as verificações de autenticação e de âmbito nos exercícios abaixo.

## Exercício 1: Criar um servidor e um cliente MCP com uma credencial bearer

Aqui, irá aplicar o que aprendeu sobre o envio de credenciais através de cabeçalhos.

## Solução 1

[Solução 1](./code/README.md)

## Exercício 2: Atualizar a solução do Exercício 1 para utilizar JWT

Parta da primeira solução, mas, desta vez, vamos melhorá-la. 

Substitua a credencial bearer local fixa pelo exercício com JWT.

## Solução 2

[Solução 2](./solution/README.md)

## Desafio

Adicione verificações de âmbito por ferramenta, como as de «Adicionar RBAC ao MCP». Para o controlo de acesso
baseado em funções, defina e aplique também um mapeamento fidedigno entre funções e permissões.

## Resumo

Esta lição apresenta a autenticação, a autorização, os tokens Web JSON ((JWTs)),
e o controlo de acesso baseado em funções ((RBAC)). Os exemplos locais são ferramentas didáticas,
não substituem os controlos de identidade e autorização de produção.

Criámos uma base sólida com JWTs personalizados, mas, à medida que crescemos, estamos a avançar para um modelo de identidade baseado em normas. A adoção de um IdP como o Entra ou o Keycloak permite-nos delegar a emissão, a validação e a gestão do ciclo de vida dos tokens numa plataforma fidedigna — libertando-nos para nos concentrarmos na lógica da aplicação e na experiência do utilizador.

Para isso, temos um capítulo mais [avançado sobre o Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Verifique a sua compreensão

1. Qual é a diferença entre autenticação e autorização?
2. Ter um token significa que um chamador pode invocar todas as ferramentas?

A autenticação estabelece quem é o chamador. A autorização determina o que
esse chamador pode fazer. Verifique a autorização para cada ferramenta; um token, por si só, não
concede acesso a todas as operações.

## O que se segue

- A seguir: [OAuth para MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  seguido de [segurança do Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Opcional: [Configurar outros anfitriões MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->