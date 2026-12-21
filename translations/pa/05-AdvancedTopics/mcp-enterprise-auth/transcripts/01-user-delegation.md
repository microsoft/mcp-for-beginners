# ਯੂਜ਼ਰ ਵੱਲੋਂ ਅਧਿਕਾਰ ਸੌਂਪਣਾ: PKCE ਨਾਲ authorization code

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਐਲਿਸ ਇੱਕ ਡੈਸਕਟਾਪ ਐਪ ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰਦੀ ਹੈ, ਜੋ ਉਸ ਦੀ ਥਾਂ notes MCP ਸਰਵਰ ਨੂੰ ਕਾਲ ਕਰਦੀ ਹੈ।
ਐਪ MCP ਦਾ ਮੁੱਖ ਪ੍ਰਵਾਹ ਵਰਤਦੀ ਹੈ: ਸੁਰੱਖਿਅਤ ਸਰੋਤ ਮੈਟਾਡਾਟਾ, authorization server
ਮੈਟਾਡਾਟਾ, PKCE ਨਾਲ authorization code, ਅਤੇ ਇੱਕ `resource` ਸੰਕੇਤਕ ਦੋਹਾਂ ਵਿੱਚ
authorization ਬੇਨਤੀ ਅਤੇ token ਬੇਨਤੀ।

ਇਹ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਇਸ ਨਾਲ ਤਿਆਰ ਕੀਤੀ ਗਈ ਸੀ `solution/python/demo.py --write-transcripts`
ਸਥਾਨਕ teaching fixtures ਤੋਂ। ਇਸ ਨੂੰ ਹੱਥ ਨਾਲ ਨਾ ਸੋਧੋ: ਇੱਕ ਟੈਸਟ ਇਸਨੂੰ ਮੁੜ ਤਿਆਰ ਕਰਦਾ ਹੈ
ਅਤੇ ਤੁਲਨਾ ਕਰਦਾ ਹੈ।

- ਬੇਨਤੀ ਦੇ ਟੀਚਿਆਂ ਅਤੇ form ਬਾਡੀਆਂ ਵਿੱਚ ਲਾਈਨ ਬ੍ਰੇਕ ਸਿਰਫ਼ ਦਿਖਾਉਣ ਲਈ ਹਨ। ਮੁੱਲ
  ਡੀਕੋਡ ਕੀਤੇ ਰੂਪ ਵਿੱਚ ਦਿਖਾਏ ਗਏ ਹਨ; ਵਾਇਰ ਉੱਤੇ ਉਹ percent-encoded ਹੁੰਦੇ ਹਨ।
- `{{name_n}}` ਪਲੇਸਹੋਲਡਰ JWTs ਅਤੇ ਬੇਤਰਤੀਬ ਮੁੱਲਾਂ ਦੀ ਥਾਂ ਵਰਤੇ ਗਏ ਹਨ। ਡੀਕੋਡ ਕੀਤੇ tokens
  ਅੰਤ ਵਿੱਚ ਦਿੱਤੇ ਗਏ ਹਨ।
- `{{basic:client_id}}` ਦਾ ਅਰਥ ਹੈ Base64-encoded `client_id:client_secret`
  HTTP Basic ਵਿੱਚ ਜੋੜਾ `Authorization` ਹੈਡਰ।
- `X-Fixture-User` ਫਿਕਸਚਰ ਵਿੱਚ ਯੂਜ਼ਰ ਦੇ ਬ੍ਰਾਊਜ਼ਰ ਸੈਸ਼ਨ ਦੀ ਥਾਂ ਵਰਤਿਆ ਗਿਆ ਹੈ
  authorization server।

ਵਾਪਸ ਜਾਓ [ਪਾਠ ਵੱਲ](../README.md).

## 1. ਕਾਲ ਕਰੋ `list_my_notes` token ਤੋਂ ਬਿਨਾਂ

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
      "io.modelcontextprotocol/clientCapabilities": {}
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

## 4. authorization ਬੇਨਤੀ (ਯੂਜ਼ਰ ਸਾਈਨ ਇਨ ਕਰਦਾ ਹੈ ਅਤੇ ਸਹਿਮਤੀ ਦਿੰਦਾ ਹੈ)

```http
GET /tenant1/authorize?response_type=code
    &client_id=notes-desktop
    &redirect_uri=https://client.example.com/callback
    &scope=notes:read
    &state={{state_1}}
    &code_challenge={{code_challenge_1}}
    &code_challenge_method=S256
    &resource=https://mcp.example.com/notes HTTP/1.1
Host: auth.example.com
X-Fixture-User: alice
```

```http
HTTP/1.1 302 Found
Location: https://client.example.com/callback?code=code-1&state={{state_1}}&iss=https://auth.example.com/tenant1
```

## 5. authorization code ਨੂੰ ਰੀਡੀਮ ਕਰੋ

```http
POST /tenant1/token HTTP/1.1
Host: auth.example.com
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code
&code=code-1
&redirect_uri=https://client.example.com/callback
&code_verifier={{code_verifier_1}}
&client_id=notes-desktop
&resource=https://mcp.example.com/notes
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

## 6. ਕਾਲ ਕਰੋ `list_my_notes` access token ਨਾਲ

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
      "io.modelcontextprotocol/clientCapabilities": {}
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
        "text": "list_my_notes ran for 00u-alice via notes-desktop"
      }
    ],
    "structuredContent": {
      "tool": "list_my_notes",
      "acting_for": "00u-alice",
      "via_client": "notes-desktop",
      "audience": "https://mcp.example.com/notes"
    }
  }
}
```

ਯੂਜ਼ਰ ਹੁਣ ਮੰਗਦਾ ਹੈ `create_note`, ਜਿਸ ਲਈ ਲੋੜ ਹੈ `notes:write`. ਸਰਵਰ
403 ਨਾਲ ਜਵਾਬ ਦਿੰਦਾ ਹੈ `insufficient_scope`, ਅਤੇ ਕਲਾਇੰਟ ਦੋਹਾਂ ਦੇ ਜੋੜ ਵਾਲੇ scopes ਨਾਲ ਮੁੜ authorization ਕਰਦਾ ਹੈ
ਉਹਨਾਂ scopes ਦਾ ਜੋੜ ਜੋ ਇਸ ਨੇ ਪਹਿਲਾਂ ਮੰਗੇ ਸਨ ਅਤੇ ਚੁਣੌਤੀ ਦਿੱਤੇ scope ਦਾ (SEP-2350).

## 7. ਕਾਲ ਕਰੋ `create_note` access token ਨਾਲ

```http
POST /notes HTTP/1.1
Host: mcp.example.com
Content-Type: application/json
Accept: application/json, text/event-stream
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: create_note
Authorization: Bearer {{access_token_1}}

{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "create_note",
    "arguments": {},
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "enterprise-auth-lab",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {}
    }
  }
}
```

```http
HTTP/1.1 403 Forbidden
Content-Type: application/json
WWW-Authenticate: Bearer error="insufficient_scope", scope="notes:write", resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource/notes"

{
  "error": "insufficient_scope"
}
```

## 8. authorization ਬੇਨਤੀ (ਯੂਜ਼ਰ ਸਾਈਨ ਇਨ ਕਰਦਾ ਹੈ ਅਤੇ ਸਹਿਮਤੀ ਦਿੰਦਾ ਹੈ)

```http
GET /tenant1/authorize?response_type=code
    &client_id=notes-desktop
    &redirect_uri=https://client.example.com/callback
    &scope=notes:read notes:write
    &state={{state_2}}
    &code_challenge={{code_challenge_2}}
    &code_challenge_method=S256
    &resource=https://mcp.example.com/notes HTTP/1.1
Host: auth.example.com
X-Fixture-User: alice
```

```http
HTTP/1.1 302 Found
Location: https://client.example.com/callback?code=code-3&state={{state_2}}&iss=https://auth.example.com/tenant1
```

## 9. authorization code ਨੂੰ ਰੀਡੀਮ ਕਰੋ

```http
POST /tenant1/token HTTP/1.1
Host: auth.example.com
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code
&code=code-3
&redirect_uri=https://client.example.com/callback
&code_verifier={{code_verifier_2}}
&client_id=notes-desktop
&resource=https://mcp.example.com/notes
```

```http
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: no-store

{
  "access_token": "{{access_token_2}}",
  "token_type": "Bearer",
  "expires_in": 600,
  "scope": "notes:read notes:write"
}
```

## 10. ਕਾਲ ਕਰੋ `create_note` access token ਨਾਲ

```http
POST /notes HTTP/1.1
Host: mcp.example.com
Content-Type: application/json
Accept: application/json, text/event-stream
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: create_note
Authorization: Bearer {{access_token_2}}

{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "create_note",
    "arguments": {},
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "enterprise-auth-lab",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {}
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
        "text": "create_note ran for 00u-alice via notes-desktop"
      }
    ],
    "structuredContent": {
      "tool": "create_note",
      "acting_for": "00u-alice",
      "via_client": "notes-desktop",
      "audience": "https://mcp.example.com/notes"
    }
  }
}
```

## ਡੀਕੋਡ ਕੀਤੇ tokens

ਹਰ token ਉੱਤੇ ਫਿਕਸਚਰ ਸ਼ੁਰੂ ਹੋਣ ਵੇਲੇ ਬਣਾਈ ਗਈ ਇੱਕ ਅਸਥਾਈ ਕੁੰਜੀ ਨਾਲ ਦਸਤਖ਼ਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।

| Token | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

ਹੈਡਰ: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

```json
{
  "iss": "https://auth.example.com/tenant1",
  "sub": "00u-alice",
  "aud": "https://mcp.example.com/notes",
  "client_id": "notes-desktop",
  "scope": "notes:read",
  "iat": 1800000000,
  "exp": 1800000600,
  "jti": "at-2"
}
```

### `{{access_token_2}}`

ਹੈਡਰ: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

```json
{
  "iss": "https://auth.example.com/tenant1",
  "sub": "00u-alice",
  "aud": "https://mcp.example.com/notes",
  "client_id": "notes-desktop",
  "scope": "notes:read notes:write",
  "iat": 1800000000,
  "exp": 1800000600,
  "jti": "at-4"
}
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->