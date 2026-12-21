# ਐਂਟਰਪ੍ਰਾਈਜ਼-ਪ੍ਰਬੰਧਿਤ ਅਧਿਕਾਰਕਰਨ: ID-JAG ਐਕਸਚੇਂਜ

> ਇਹ ਪਾਠ ਇਸਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇੱਕ AI ਏਜੰਟ ਬ੍ਰਾਊਜ਼ਰ ਰੀਡਾਇਰੈਕਟ ਤੋਂ ਬਿਨਾਂ ਐਲਿਸ ਵੱਲੋਂ ਕਾਰਵਾਈ ਕਰਦਾ ਹੈ। ਐਂਟਰਪ੍ਰਾਈਜ਼ IdP
ਐਲਿਸ ਦੇ ID ਟੋਕਨ ਨੂੰ ਇੱਕ ID-JAG ਵਿੱਚ ਬਦਲਦਾ ਹੈ ਜਿਸਦਾ audience MCP authorization
server ਹੈ। ਉਹ ਸਰਵਰ ਇਸਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ ਅਤੇ ਇੱਕ ਐਕਸੈੱਸ ਟੋਕਨ ਜਾਰੀ ਕਰਦਾ ਹੈ ਜਿਸਦਾ audience
MCP server ਹੈ। ਤਿੰਨ ਟੋਕਨ, ਤਿੰਨ audiences।

ਇਹ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਇਸ ਰਾਹੀਂ ਤਿਆਰ ਕੀਤਾ ਗਿਆ ਸੀ `solution/python/demo.py --write-transcripts`
ਸਥਾਨਕ ਅਧਿਆਪਨ ਫਿਕਸਚਰਾਂ ਤੋਂ। ਇਸਨੂੰ ਹੱਥੀਂ ਨਾ ਸੋਧੋ: ਇੱਕ ਟੈਸਟ ਇਸਨੂੰ ਮੁੜ ਤਿਆਰ ਕਰਦਾ ਹੈ
ਅਤੇ ਤੁਲਨਾ ਕਰਦਾ ਹੈ।

- ਬੇਨਤੀ ਦੇ ਟੀਚਿਆਂ ਅਤੇ ਫਾਰਮ ਬਾਡੀਆਂ ਵਿੱਚ ਲਾਈਨ ਬ੍ਰੇਕ ਸਿਰਫ਼ ਦਿਖਾਉਣ ਲਈ ਹਨ। ਮੁੱਲ
  ਡੀਕੋਡ ਕੀਤੇ ਰੂਪ ਵਿੱਚ ਦਿਖਾਏ ਗਏ ਹਨ; ਨੈੱਟਵਰਕ ਉੱਤੇ ਇਹ percent-encoded ਹੁੰਦੇ ਹਨ।
- `{{name_n}}` ਪਲੇਸਹੋਲਡਰ JWTs ਅਤੇ ਬੇਤਰਤੀਬ ਮੁੱਲਾਂ ਦੀ ਥਾਂ ਵਰਤੇ ਗਏ ਹਨ। ਡੀਕੋਡ ਕੀਤੇ ਟੋਕਨ
  ਅੰਤ ਵਿੱਚ ਸੂਚੀਬੱਧ ਹਨ।
- `{{basic:client_id}}` ਇਹ Base64-encoded `client_id:client_secret`
  ਜੋੜੇ ਨੂੰ HTTP Basic `Authorization` ਹੈਡਰ ਵਿੱਚ ਦਰਸਾਉਂਦਾ ਹੈ।
- `X-Fixture-User` ਇਹ ਫਿਕਸਚਰ ਦੇ authorization
  ਸਰਵਰ ਉੱਤੇ ਵਰਤੋਂਕਾਰ ਦੇ ਬ੍ਰਾਊਜ਼ਰ ਸੈਸ਼ਨ ਦੀ ਥਾਂ ਵਰਤਿਆ ਗਿਆ ਹੈ।

ਵਾਪਸ ਜਾਓ [ਪਾਠ 'ਤੇ](../README.md).

## 1. ਕਾਲ ਕਰੋ `list_my_notes` ਟੋਕਨ ਤੋਂ ਬਿਨਾਂ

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

## 2. ਸੁਰੱਖਿਅਤ ਸਰੋਤ ਦਾ ਮੈਟਾਡਾਟਾ ਪ੍ਰਾਪਤ ਕਰੋ (RFC 9728)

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

## 3. authorization server ਦਾ ਮੈਟਾਡਾਟਾ ਲੱਭੋ (SEP-2351 ਦਾ ਕ੍ਰਮ)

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

## 4. ਐਂਟਰਪ੍ਰਾਈਜ਼ IdP ਦਾ ਮੈਟਾਡਾਟਾ ਲੱਭੋ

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

## 5. ਐਂਟਰਪ੍ਰਾਈਜ਼ IdP ਦਾ ਮੈਟਾਡਾਟਾ ਲੱਭੋ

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

## 6. ਐਂਟਰਪ੍ਰਾਈਜ਼ IdP ਉੱਤੇ ID ਟੋਕਨ ਨੂੰ ID-JAG ਵਿੱਚ ਬਦਲੋ (RFC 8693)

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

## 7. MCP authorization server ਉੱਤੇ ID-JAG ਰੀਡੀਮ ਕਰੋ (RFC 7523)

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

## 8. ਕਾਲ ਕਰੋ `list_my_notes` ਐਕਸੈੱਸ ਟੋਕਨ ਨਾਲ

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

ਇਹ ਸਾਬਤ ਕਰਨ ਲਈ ਕਿ MCP server ਕਦੇ ਵੀ ID-JAG ਸਵੀਕਾਰ ਨਹੀਂ ਕਰਦਾ, ਏਜੰਟ ID-JAG ਨੂੰ
ਖੁਦ ਬੇਅਰਰ ਟੋਕਨ ਵਜੋਂ ਪੇਸ਼ ਕਰਦਾ ਹੈ। ਸਰਵਰ ਨੂੰ ਆਪਣੇ `at+jwt` authorization server ਤੋਂ ਐਕਸੈੱਸ ਟੋਕਨ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ,
ਇਸ ਲਈ ਇਹ ਕਾਲ ਨੂੰ ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ।

## 9. ਕਾਲ ਕਰੋ `list_my_notes` ID-JAG ਨੂੰ ਬੇਅਰਰ ਟੋਕਨ ਵਜੋਂ ਵਰਤ ਕੇ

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

## ਡੀਕੋਡ ਕੀਤੇ ਟੋਕਨ

ਹਰ ਟੋਕਨ ਉੱਤੇ ਫਿਕਸਚਰ ਸ਼ੁਰੂ ਹੋਣ ਵੇਲੇ ਬਣਾਈ ਗਈ ਇੱਕ ਅਸਥਾਈ ਕੁੰਜੀ ਨਾਲ ਦਸਤਖ਼ਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।

| ਟੋਕਨ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{id_token_1}}` | `jwt` | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` |
| `{{id_jag_1}}` | `oauth-id-jag+jwt` | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{id_token_1}}`

ਹੈਡਰ: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "jwt"}`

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

ਹੈਡਰ: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "oauth-id-jag+jwt"}`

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

ਹੈਡਰ: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->