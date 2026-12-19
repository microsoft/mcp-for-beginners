# Autenticação simples

Esta lição tem como alvo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Estimativa de planejamento:** 60–120 minutos, sem incluir a configuração.
**Pré-requisito:** [Segurança do MCP](../../02-Security/README.md) e um
servidor MCP local funcional.

**Jornada:** [Anterior: Segurança do MCP](../../02-Security/README.md) |
[Próxima: OAuth para MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Esta lição apresenta credenciais e validação de tokens antes da lição sobre OAuth
Uma autoridade de autorização emite tokens de acesso; o servidor MCP é um
servidor de recursos que os valida antes de conceder acesso. O exemplo em Python
exige um emissor externo. Os exemplos em TypeScript usam credenciais locais de ensino
e não são uma implementação completa de OAuth.

## Autenticação: o que queremos dizer?

Autenticação é uma forma abreviada de dizer identificação e autorização. A ideia é que precisamos fazer duas coisas:

- **Autenticação** estabelece a identidade de quem faz a chamada.
- **Autorização**, é o processo de descobrir se um usuário deve ter acesso aos recursos específicos que está solicitando, por exemplo, estes pedidos ou estes produtos, ou se tem permissão para ler o conteúdo, mas não para excluí-lo.

## Credenciais: como informamos ao sistema quem somos

Um cliente apresenta uma credencial a um servidor. Alguns exemplos são uma senha, uma chave de
API ou um token de acesso. Uma chave de API ou um token bearer não necessariamente identifica
uma pessoa específica.

Isso envolve enviá-la por meio de um cabeçalho chamado Authorization, assim:

```http
Authorization: Bearer secret123
```

Isto mostra uma credencial bearer em um exemplo fictício, não a autenticação HTTP Basic. O Basic usa um formato de cabeçalho diferente, `Authorization: Basic <base64(username:password)>`. Nunca inclua nenhum dos tipos de segredo diretamente no código de um aplicativo real. O fluxo geral funciona da seguinte maneira:

O usuário solicita dados ao cliente. O cliente envia a solicitação e sua
credencial ao servidor. O servidor retorna os dados ou responde com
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

Uma camada de autenticação verifica as credenciais antes da execução do manipulador MCP.
O [exercício de Python](#-2--implement-a-middleware-for-the-server) configura
o SDK para validar tokens fornecidos pelo emissor e exigir o `Admin.Write` escopo.
Ele também verifica se uma solicitação sem credenciais recebe um desafio 401.
O [exercício do cliente em TypeScript](#-3--send-web-request-with-credential-via-header)
envia um token bearer ao servidor local de ensino.

O exemplo básico em Python exige `mcp:read` em vez disso; solicite um token com o
escopo exigido pelo servidor que você está executando.

O servidor rejeita credenciais ausentes ou inválidas com 401. Uma credencial válida
sem as permissões necessárias pode receber 403.

## Exercício: implementar a autenticação

Vamos aproveitar o que aprendemos e tentar implementar isso. Este é o plano:

Servidor

- Crie um servidor web e uma instância MCP.
- Implemente um middleware para o servidor.

Cliente 

- Envie uma solicitação web com uma credencial no cabeçalho.

### -1- Criar um servidor web e uma instância MCP

> [!NOTE]
> Os exemplos em TypeScript usam o SDK modular 2.4.0 com solicitações autenticadas,
> autocontidas. `2026-07-28` Não há handshake de inicialização
> nem ID de sessão do protocolo. Consulte
> [O que mudou no MCP: a especificação de 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

Na primeira etapa, precisamos criar a instância do servidor web e o servidor MCP.

**Python**

Crie um servidor MCP com as interfaces de autenticação do SDK Python 2.3.0
e execute seu aplicativo HTTP sem estado. Siga a
[configuração do exemplo básico](./code/basic/python/README.md) ou a
[configuração da solução](./solution/python/README.md) em um ambiente separado.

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

Neste código, nós:

- Configuramos o verificador, o escopo obrigatório e os metadados do recurso protegido.
- Registramos uma ferramenta de relógio e executamos o servidor em loopback com verificações de Host e Origin.

**TypeScript**

Aqui criamos uma instância do servidor MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Use `createMcpHandler` para criar um servidor novo para cada solicitação. Faça a autenticação antes de encaminhar para `toNodeHandler`; não armazene transportes de sessão:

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

O manipulador atende HTTP moderno por solicitação. Ele não inicializa sessões nem abre fluxos GET independentes.

Em seguida, valide a credencial recebida antes de processar solicitações MCP.

### -2- Implementar um middleware para o servidor

A camada de autenticação verifica o `Authorization` cabeçalho antes que uma solicitação
possa listar ferramentas, ler um recurso ou chamar outro recurso do MCP. O SDK do Python
fornece essa camada; o exemplo em TypeScript faz sua própria verificação local do token.

**Python**

O SDK fornece a camada de autenticação. Com o servidor em execução, verifique uma
solicitação sem o `Authorization` cabeçalho:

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

Aqui enviamos uma mensagem 401 Unauthorized porque o cliente não conseguiu se autenticar.

Uma credencial inválida também deve retornar 401 Unauthorized. Uma credencial válida
sem permissão pode receber 403 Forbidden. Configure o verificador do SDK:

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
o público-alvo, a assinatura, a expiração e as declarações obrigatórias usando o JWKS do emissor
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

Mantenha as credenciais fora do código-fonte e configure o emissor confiável e
suas chaves por meio de uma configuração de implantação confiável.

**TypeScript**

O servidor HTTP Node acima verifica as credenciais antes de encaminhar as solicitações.

Precisamos:

- Interagir com a variável de solicitação para verificar a credencial fornecida na `Authorization` propriedade.
- Validar a credencial e, se for válida, permitir que a solicitação prossiga e que a solicitação MCP do cliente faça o que deve fazer (por exemplo, listar ferramentas, ler um recurso ou qualquer outra coisa relacionada ao MCP).

Primeiro, exija um token de ensino no lado do servidor na inicialização:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Em seguida, compare a credencial da solicitação e rejeite as ausentes ou inválidas:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Uma credencial inválida retorna 401. Uma credencial válida sem permissão suficiente para uma operação retorna 403.

Uma solicitação aceita segue para o manipulador MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Configuramos o servidor web para aceitar um middleware que verifica a credencial que esperamos que o cliente nos envie. E quanto ao próprio cliente?

### -3- Enviar uma solicitação web com uma credencial no cabeçalho

Precisamos garantir que o cliente esteja enviando a credencial no cabeçalho. Como vamos usar um cliente MCP para isso, precisamos descobrir como fazê-lo.

**Python**

No cliente, precisamos enviar um cabeçalho com nossa credencial, assim:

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

Observe como preenchemos a `headers` propriedade do cliente HTTP, assim `headers={"Authorization": f"Bearer {token}"}`. No SDK Python 2.x, os cabeçalhos, os tempos limite e a autenticação são configurados no `httpx2.AsyncClient` que você passa para `streamable_http_client`.

**TypeScript**

Podemos resolver isso em duas etapas:

1. Preencher um objeto de configuração com nossa credencial.
2. Passar o objeto de configuração para o transporte.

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

Aqui você vê acima como tivemos que criar um objeto `options` e colocar nossos cabeçalhos na `requestInit` propriedade.

IMPORTANTE: Mas como podemos melhorar isso? Bem, a implementação atual tem alguns problemas. Primeiro, passar uma credencial dessa forma é bastante arriscado, a menos que você tenha pelo menos HTTPS. Mesmo assim, a credencial pode ser roubada, então você precisa de um sistema que permita revogar facilmente o token e adicionar verificações adicionais, como de onde no mundo a solicitação está vindo e se ela acontece com frequência excessiva (comportamento semelhante ao de um bot), resumindo, há muitas preocupações. 

Este exemplo local é um ponto de partida para aprendizado, não um projeto de
autenticação para produção. Em seguida, explore o formato JSON Web Token (JWT) e as
verificações adicionais necessárias em um projeto baseado em tokens.

## JSON Web Tokens (JWT)

Um JWT contém declarações e geralmente é assinado para que o destinatário possa verificar sua
integridade. Um JWT, por si só, não autentica quem faz a chamada nem garante uma
autorização segura:

- **Valide antes de usar.** Verifique a assinatura, o algoritmo permitido, o emissor,
  o público-alvo, a expiração e quaisquer outras declarações exigidas pela sua política. Decodificar um token
  não é o mesmo que validá-lo.
- **Limite o acesso.** Verifique os escopos ou as funções para cada operação. As declarações não
  aplicam permissões automaticamente, e um conteúdo assinado não é necessariamente
  criptografado.
- **Proteja as credenciais.** Use HTTPS fora do loopback local, evite compartilhar
  tokens e use períodos de validade curtos, adequados ao aplicativo.
- **Planeje a revogação.** Um token autocontido não fornece automaticamente
  revogação nem introspecção. Isso exige suporte do sistema de identidade
  e do servidor de recursos.

Os provedores de identidade podem emitir tokens como parte dos fluxos OAuth e OpenID Connect.
Este exercício local demonstra a mecânica dos tokens, não um fluxo OAuth completo.

## Explorando a validação de JWT

Em linhas gerais, as mudanças que precisamos fazer são:

- **Aprender a criar um token JWT** e prepará-lo para ser enviado do cliente ao servidor.
- **Validar um token JWT**, e, se for válido, permitir que o cliente acesse nossos recursos.
- **Armazenamento seguro de tokens**. Como armazenamos esse token.
- **Proteger as rotas**. Precisamos proteger as rotas; neste caso, precisamos proteger rotas e recursos específicos do MCP.
- **Considerar a renovação de tokens**. Um sistema de identidade de produção pode emitir e alternar
  tokens de atualização; este exercício local não implementa esse fluxo.

### -1- Criar um token JWT

Para começar, um token JWT tem as seguintes partes:

- **cabeçalho**, algoritmo usado e tipo de token.
- **carga útil**, declarações, como sub (o usuário ou a entidade que o token representa. Em um cenário de autenticação, normalmente é o ID do usuário), exp (quando expira) role (a função)
- **assinatura**, assinada com um segredo ou uma chave privada.

Para isso, precisaremos criar o cabeçalho, a carga útil e, com eles, o token codificado.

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

No código acima, nós:

- Assinamos um token usando RS256 e uma chave privada RSA gerada.
- Adicionamos as declarações de emissor, público-alvo, assunto, ID do cliente, escopo, horário de emissão e expiração
  e, em seguida, verificamos o token com a chave pública correspondente.

**TypeScript**

Aqui precisaremos de algumas dependências que nos ajudarão a criar o token JWT.
Siga o [guia da solução em TypeScript](./solution/typescript/README.md) para a
configuração. O gerador substitui `.env.token` sem imprimir o token nem
modificar `.env`. Não compartilhe o token nem faça commit do arquivo.
Em sistemas POSIX, o gerador restringe os arquivos de token novos e existentes ao
acesso exclusivo do proprietário antes de gravar. No Windows, restrinja você mesmo a ACL do arquivo;
os bits de modo POSIX não oferecem proteção de ACL no Windows.

Dependências

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Agora que temos isso pronto, vamos criar o cabeçalho e a carga útil e, com eles, gerar o token codificado.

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

Este token é:

Assinado usando HS256
Válido por 1 hora
Inclui declarações como sub, name, admin, iat e exp.

### -2- Validar um token

Também precisaremos validar um token. Isso é algo que devemos fazer no servidor para garantir que o que o cliente nos envia é realmente válido. Há várias verificações que devemos fazer, desde validar a estrutura até confirmar a validade. Também recomendamos adicionar outras verificações para saber se o usuário está no seu sistema e muito mais.

Para validar um token, precisamos decodificá-lo para poder lê-lo e, em seguida, começar a verificar sua validade:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

A `demonstrate` função verifica a assinatura com a chave pública e
confere as declarações configuradas. Falhas na validação geram uma exceção.

**TypeScript**

Aqui precisamos chamar `jwt.verify` para obter uma versão decodificada do token que possamos analisar melhor. Se essa chamada falhar, significa que a estrutura do token está incorreta ou que ele não é mais válido. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

OBSERVAÇÃO: como mencionado anteriormente, devemos fazer verificações adicionais para garantir que esse token corresponda a um usuário do nosso sistema e que o usuário tenha as permissões que o token declara.

Em seguida, vamos conhecer o controle de acesso baseado em funções, também conhecido como RBAC.

## Adicionando controle de acesso baseado em funções

A ideia é expressar que funções diferentes têm permissões diferentes. Por exemplo, presumimos que um administrador pode fazer tudo e que um usuário comum pode ler/e escrever, enquanto um visitante só pode ler. Portanto, estes são alguns níveis de permissão possíveis:

- Admin.Write 
- User.Read
- Guest.Read

Funções e escopos OAuth não são a mesma coisa: um sistema de identidade pode mapear funções para
escopos, mas os exemplos a seguir verificam escopos em vez de implementar esse
mapeamento. Uma verificação aplicada a todo o endpoint vale para cada solicitação; uma autorização mais específica
também precisa ser aplicada a operações individuais.

**Python**

A [configuração anterior do verificador](#-2--implement-a-middleware-for-the-server)
usa `required_scopes=["Admin.Write"]` para todo o endpoint. Altere essa
configuração para exigir um escopo diferente. Isso não é uma verificação de permissão por ferramenta.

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

Este manipulador HTTP do Node verifica o token antes de encaminhar cada solicitação.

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

O manipulador usa `verifyToken`, depois verifica uma pequena lista de usuários de demonstração codificada diretamente
lista e o `User.Read` escopo. Um aplicativo real precisa de dados de identidade confiáveis
e regras de autorização adequadas a cada operação.

O cliente envia seu JWT gerado ao manipulador local:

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

A autorização também pode precisar variar conforme a ferramenta, o recurso ou o prompt. Este
exemplo verifica o escopo de um token, não uma função diretamente. Um sistema baseado em funções também
precisaria de um mapeamento confiável de funções para permissões. O SDK do Python disponibiliza
o token de acesso verificado em um manipulador de ferramenta:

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

O manipulador TypeScript acima verifica `User.Read` para todo o endpoint; ele
não implementa autorização por ferramenta. Adicione uma verificação específica para a solicitação antes de
realizar qualquer operação privilegiada, em vez de confiar apenas nessa verificação
do endpoint.

### Em resumo

Experimente aplicar as verificações de autenticação e escopo nas atividades abaixo.

## Atividade 1: crie um servidor e um cliente MCP usando uma credencial bearer

Aqui você vai colocar em prática o que aprendeu sobre o envio de credenciais por meio de cabeçalhos.

## Solução 1

[Solução 1](./code/README.md)

## Atividade 2: atualize a solução da Atividade 1 para usar JWT

Use a primeira solução, mas desta vez vamos aprimorá-la. 

Substitua a credencial bearer fixa local pelo exercício com JWT.

## Solução 2

[Solução 2](./solution/README.md)

## Desafio

Adicione verificações de escopo por ferramenta, como as de "Adicionar RBAC ao MCP". Para o controle de acesso
baseado em funções, defina e aplique também um mapeamento confiável de funções para permissões.

## Resumo

Esta lição apresenta autenticação, autorização, JSON Web Tokens ((JWTs)),
e controle de acesso baseado em funções ((RBAC)). Os exemplos locais são ferramentas didáticas,
não substituem os controles de identidade e autorização de produção.

Criamos uma base sólida com JWTs personalizados, mas, à medida que escalamos, estamos migrando para um modelo de identidade baseado em padrões. Adotar um IdP como Entra ou Keycloak nos permite delegar a emissão, a validação e o gerenciamento do ciclo de vida dos tokens a uma plataforma confiável — liberando nosso foco para a lógica do aplicativo e a experiência do usuário.

Para isso, temos um capítulo mais [avançado sobre o Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Teste sua compreensão

1. Qual é a diferença entre autenticação e autorização?
2. Ter um token significa que um chamador pode invocar todas as ferramentas?

A autenticação estabelece quem é o chamador. A autorização determina o que
esse chamador pode fazer. Verifique a autorização para cada ferramenta; um token, por si só, não
concede acesso a todas as operações.

## O que vem a seguir

- A seguir: [OAuth para MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  seguido de [Segurança do Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Opcional: [Configurar outros hosts MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->