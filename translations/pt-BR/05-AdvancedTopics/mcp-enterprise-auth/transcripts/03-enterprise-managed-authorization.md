# Autorização gerenciada pela empresa: troca de ID-JAG

> Esta lição aborda [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Um agente de IA age em nome de Alice sem redirecionamento pelo navegador. O IdP empresarial
troca o token de ID de Alice por um ID-JAG cuja audiência é o servidor de autorização MCP
Esse servidor o verifica e emite um token de acesso cuja audiência é o
servidor MCP. Três tokens, três audiências.

Esta transcrição foi gerada por `solution/python/demo.py --write-transcripts`
a partir das fixtures didáticas locais. Não a edite manualmente: um teste a regenera
e a compara.

- As quebras de linha nos destinos das solicitações e nos corpos das requisições são apenas para exibição. Os valores
  são exibidos decodificados; na transmissão, são codificados com percent-encoding.
- `{{name_n}}` os marcadores substituem os JWTs e os valores aleatórios. Os tokens decodificados
  estão listados no final.
- `{{basic:client_id}}` representa o par codificado em Base64 `client_id:client_secret`
  em um cabeçalho HTTP Basic `Authorization` de autenticação.
- `X-Fixture-User` representa a sessão do navegador do usuário na fixture do
  servidor de autorização.

Voltar à [lição](../README.md).

## 1. Chamar `list_my_notes` sem um token

```http
POST /notes HTTP/1.1
Host: mcp.example.com
Content-Type: application/json
Accept: application/json, text/event-stream
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: list_my_notes

{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "list_my_notes",
    "arguments": {},
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "enterprise-auth-lab",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {
        "extensions": {
          "io.modelcontextprotocol/enterprise-managed-authorization": {}
        }
      }
    }
  }
}
```

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer scope="notes:read", resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource/notes"
```

## 2. Buscar os metadados do recurso protegido (RFC 9728)

```http
GET /.well-known/oauth-protected-resource/notes HTTP/1.1
Host: mcp.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "resource": "https://mcp.example.com/notes",
  "authorization_servers": [
    "https://auth.example.com/tenant1"
  ],
  "scopes_supported": [
    "notes:read",
    "notes:write"
  ],
  "bearer_methods_supported": [
    "header"
  ]
}
```

## 3. Buscar os metadados do servidor de autorização (ordem do SEP-2351)

```http
GET /.well-known/oauth-authorization-server/tenant1 HTTP/1.1
Host: auth.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "issuer": "https://auth.example.com/tenant1",
  "authorization_endpoint": "https://auth.example.com/tenant1/authorize",
  "token_endpoint": "https://auth.example.com/tenant1/token",
  "response_types_supported": [
    "code"
  ],
  "grant_types_supported": [
    "authorization_code",
    "refresh_token",
    "client_credentials",
    "urn:ietf:params:oauth:grant-type:jwt-bearer"
  ],
  "token_endpoint_auth_methods_supported": [
    "none",
    "client_secret_basic",
    "client_secret_post",
    "private_key_jwt"
  ],
  "token_endpoint_auth_signing_alg_values_supported": [
    "ES256"
  ],
  "code_challenge_methods_supported": [
    "S256"
  ],
  "scopes_supported": [
    "notes:read",
    "notes:write",
    "reports:read",
    "offline_access"
  ],
  "authorization_response_iss_parameter_supported": true,
  "authorization_grant_profiles_supported": [
    "urn:ietf:params:oauth:grant-profile:id-jag"
  ]
}
```

## 4. Buscar os metadados do IdP empresarial

```http
GET /.well-known/oauth-authorization-server HTTP/1.1
Host: idp.example.com
```

```http
HTTP/1.1 404 Not Found
Content-Type: application/json

{
  "error": "not_found"
}
```

## 5. Buscar os metadados do IdP empresarial

```http
GET /.well-known/openid-configuration HTTP/1.1
Host: idp.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "issuer": "https://idp.example.com",
  "authorization_endpoint": "https://idp.example.com/authorize",
  "token_endpoint": "https://idp.example.com/token",
  "grant_types_supported": [
    "authorization_code",
    "urn:ietf:params:oauth:grant-type:token-exchange"
  ],
  "token_endpoint_auth_methods_supported": [
    "client_secret_basic",
    "client_secret_post"
  ],
  "identity_chaining_requested_token_types_supported": [
    "urn:ietf:params:oauth:token-type:id-jag"
  ]
}
```

## 6. Trocar o token de ID por um ID-JAG no IdP empresarial (RFC 8693)

```http
POST /token HTTP/1.1
Host: idp.example.com
Content-Type: application/x-www-form-urlencoded
Authorization: Basic {{basic:notes-agent-sso}}

grant_type=urn:ietf:params:oauth:grant-type:token-exchange
&requested_token_type=urn:ietf:params:oauth:token-type:id-jag
&audience=https://auth.example.com/tenant1
&resource=https://mcp.example.com/notes
&scope=notes:read
&subject_token={{id_token_1}}
&subject_token_type=urn:ietf:params:oauth:token-type:id_token
```

```http
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: no-store

{
  "issued_token_type": "urn:ietf:params:oauth:token-type:id-jag",
  "access_token": "{{id_jag_1}}",
  "token_type": "N_A",
  "scope": "notes:read",
  "expires_in": 300
}
```

## 7. Resgatar o ID-JAG no servidor de autorização MCP (RFC 7523)

```http
POST /tenant1/token HTTP/1.1
Host: auth.example.com
Content-Type: application/x-www-form-urlencoded
Authorization: Basic {{basic:notes-agent}}

grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer
&assertion={{id_jag_1}}
&resource=https://mcp.example.com/notes
&scope=notes:read
```

```http
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: no-store

{
  "access_token": "{{access_token_1}}",
  "token_type": "Bearer",
  "expires_in": 600,
  "scope": "notes:read"
}
```

## 8. Chamar `list_my_notes` com um token de acesso

```http
POST /notes HTTP/1.1
Host: mcp.example.com
Content-Type: application/json
Accept: application/json, text/event-stream
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: list_my_notes
Authorization: Bearer {{access_token_1}}

{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "list_my_notes",
    "arguments": {},
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "enterprise-auth-lab",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {
        "extensions": {
          "io.modelcontextprotocol/enterprise-managed-authorization": {}
        }
      }
    }
  }
}
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "list_my_notes ran for 00u-alice via notes-agent"
      }
    ],
    "structuredContent": {
      "tool": "list_my_notes",
      "acting_for": "00u-alice",
      "via_client": "notes-agent",
      "audience": "https://mcp.example.com/notes"
    }
  }
}
```

Para provar que o servidor MCP nunca aceita um ID-JAG, o agente apresenta o próprio ID-JAG
como um token bearer. O servidor espera um `at+jwt` token de acesso do seu
servidor de autorização e, por isso, rejeita a chamada.

## 9. Chamar `list_my_notes` com o ID-JAG como token bearer

```http
POST /notes HTTP/1.1
Host: mcp.example.com
Content-Type: application/json
Accept: application/json, text/event-stream
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: list_my_notes
Authorization: Bearer {{id_jag_1}}

{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "list_my_notes",
    "arguments": {},
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "enterprise-auth-lab",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {
        "extensions": {
          "io.modelcontextprotocol/enterprise-managed-authorization": {}
        }
      }
    }
  }
}
```

```http
HTTP/1.1 401 Unauthorized
Content-Type: application/json
WWW-Authenticate: Bearer error="invalid_token", resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource/notes"

{
  "error": "invalid_token"
}
```

## Tokens decodificados

Todos os tokens são assinados com uma chave descartável gerada quando a fixture é iniciada.

| Token | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{id_token_1}}` | `jwt` | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` |
| `{{id_jag_1}}` | `oauth-id-jag+jwt` | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{id_token_1}}`

Cabeçalho: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "jwt"}`

```json
{
  "iss": "https://idp.example.com",
  "sub": "00u-alice",
  "aud": "notes-agent-sso",
  "email": "alice@contoso.example",
  "iat": 1800000000,
  "exp": 1800003600,
  "jti": "idt-1"
}
```

### `{{id_jag_1}}`

Cabeçalho: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "oauth-id-jag+jwt"}`

```json
{
  "iss": "https://idp.example.com",
  "sub": "00u-alice",
  "aud": "https://auth.example.com/tenant1",
  "client_id": "notes-agent",
  "jti": "idjag-2",
  "iat": 1800000000,
  "exp": 1800000300,
  "scope": "notes:read",
  "email": "alice@contoso.example",
  "resource": "https://mcp.example.com/notes"
}
```

### `{{access_token_1}}`

Cabeçalho: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

```json
{
  "iss": "https://auth.example.com/tenant1",
  "sub": "00u-alice",
  "aud": "https://mcp.example.com/notes",
  "client_id": "notes-agent",
  "scope": "notes:read",
  "iat": 1800000000,
  "exp": 1800000600,
  "jti": "at-1"
}
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->