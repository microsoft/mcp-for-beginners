# MCP ਸਰਵਰ ਬਦਲਣ ਤੋਂ ਬਾਅਦ ਕਲਾਇੰਟ ਰਜਿਸਟ੍ਰੇਸ਼ਨ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਵਿਸ਼ੇਸ਼ਤਾ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Notes MCP ਸਰਵਰ ਹੁਣ ਦੂਜੇ ਟੈਨੈਂਟ 'ਤੇ ਚਲਾ ਜਾਂਦਾ ਹੈ। ਤਿੰਨ ਡੈਸਕਟੌਪ ਕਲਾਇੰਟਾਂ ਵਿੱਚੋਂ ਹਰ ਇੱਕ ਨੂੰ
ਨਵੇਂ issuer ਲਈ ਕਲਾਇੰਟ ID ਉਸ ਕ੍ਰਮ ਵਿੱਚ ਮਿਲਦੀ ਹੈ ਜਿਸ ਦੀ MCP ਸਿਫ਼ਾਰਸ਼ ਕਰਦਾ ਹੈ: ਪਹਿਲਾਂ ਪਹਿਲਾਂ ਤੋਂ ਰਜਿਸਟਰ ਕੀਤੀ ਹੋਈ, ਫਿਰ
CIMD, ਫਿਰ ਸਹੀ ਢੰਗ ਨਾਲ ਪੁਰਾਣੀ ਹੋ ਚੁੱਕੀ Dynamic Client Registration
`application_type`.

ਇਹ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਇਸ ਰਾਹੀਂ ਤਿਆਰ ਕੀਤੀ ਗਈ ਸੀ `solution/python/demo.py --write-transcripts`
ਸਥਾਨਕ ਅਧਿਆਪਨ fixtures ਤੋਂ। ਇਸਨੂੰ ਹੱਥ ਨਾਲ ਨਾ ਸੋਧੋ: ਇੱਕ ਟੈਸਟ ਇਸਨੂੰ ਮੁੜ ਤਿਆਰ ਕਰਦਾ ਹੈ
ਅਤੇ ਤੁਲਨਾ ਕਰਦਾ ਹੈ।

- ਬੇਨਤੀ ਦੇ ਟੀਚਿਆਂ ਅਤੇ ਫਾਰਮ ਬਾਡੀਆਂ ਵਿੱਚ ਲਾਈਨ ਬ੍ਰੇਕ ਸਿਰਫ਼ ਦਿਖਾਉਣ ਲਈ ਹਨ। ਮੁੱਲ
  ਡੀਕੋਡ ਕੀਤੇ ਹੋਏ ਦਿਖਾਏ ਗਏ ਹਨ; ਨੈੱਟਵਰਕ 'ਤੇ ਉਹ percent-encoded ਹੁੰਦੇ ਹਨ।
- `{{name_n}}` ਪਲੇਸਹੋਲਡਰ JWT ਅਤੇ ਬੇਤਰਤੀਬ ਮੁੱਲਾਂ ਦੀ ਥਾਂ ਵਰਤੇ ਗਏ ਹਨ। ਡੀਕੋਡ ਕੀਤੇ ਟੋਕਨ
  ਅੰਤ ਵਿੱਚ ਸੂਚੀਬੱਧ ਹਨ।
- `{{basic:client_id}}` ਦਾ ਮਤਲਬ Base64-encoded `client_id:client_secret`
  HTTP Basic ਹੈਡਰ ਵਿੱਚ ਜੋੜਾ `Authorization` ਹੈ।
- `X-Fixture-User` fixture ਦੇ authorization ਸਰਵਰ 'ਤੇ ਵਰਤੋਂਕਾਰ ਦੇ ਬ੍ਰਾਊਜ਼ਰ ਸੈਸ਼ਨ ਦੀ ਥਾਂ ਲੈਂਦਾ ਹੈ
  ।

ਵਾਪਸ ਜਾਓ [ਪਾਠ](../README.md).

Notes ਸਰਵਰ ਹੁਣ ਟੈਨੈਂਟ 2 ਵਰਤਦਾ ਹੈ। ਹਰ ਕਲਾਇੰਟ ਕੋਲ ਇੱਕ ਕਲਾਇੰਟ ID ਹੈ ਜੋ ਟੈਨੈਂਟ 1 ਨੇ
ਜਾਰੀ ਕੀਤੀ ਸੀ ਅਤੇ ਜੋ ਟੈਨੈਂਟ 1 ਦੇ issuer ਨਾਲ ਜੁੜੀ ਹੋਈ ਹੈ, ਇਸ ਲਈ ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਇਸਨੂੰ ਟੈਨੈਂਟ 2 ਨੂੰ ਨਹੀਂ ਭੇਜਦਾ। ਕਲਾਇੰਟ
1 ਕੋਲ Client ID Metadata Document (CIMD)ਹੈ, ਜਿਸਦਾ ਟੈਨੈਂਟ 2 ਸਮਰਥਨ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ ਕਦੇ ਵੀ
ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਐਂਡਪੌਇੰਟ ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦਾ।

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
    "https://auth.example.com/tenant2"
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

## 3. authorization ਸਰਵਰ ਦਾ ਮੈਟਾਡਾਟਾ ਲੱਭੋ (SEP-2351 ਕ੍ਰਮ)

```http
GET /.well-known/oauth-authorization-server/tenant2 HTTP/1.1
Host: auth.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "issuer": "https://auth.example.com/tenant2",
  "authorization_endpoint": "https://auth.example.com/tenant2/authorize",
  "token_endpoint": "https://auth.example.com/tenant2/token",
  "response_types_supported": [
    "code"
  ],
  "grant_types_supported": [
    "authorization_code",
    "refresh_token"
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
  "client_id_metadata_document_supported": true,
  "registration_endpoint": "https://auth.example.com/tenant2/register"
}
```

## 4. Authorization ਬੇਨਤੀ (ਵਰਤੋਂਕਾਰ ਸਾਈਨ ਇਨ ਕਰਦਾ ਹੈ ਅਤੇ ਸਹਿਮਤੀ ਦਿੰਦਾ ਹੈ)

```http
GET /tenant2/authorize?response_type=code
    &client_id=https://client.example.com/oauth/client-metadata.json
    &redirect_uri=http://127.0.0.1:33418/callback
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
Location: http://127.0.0.1:33418/callback?code=code-1&state={{state_1}}&iss=https://auth.example.com/tenant2
```

## 5. Authorization ਸਰਵਰ Client ID Metadata Document ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ

```http
GET /oauth/client-metadata.json HTTP/1.1
Host: client.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "client_id": "https://client.example.com/oauth/client-metadata.json",
  "client_name": "Notes Desktop (CIMD)",
  "redirect_uris": [
    "http://127.0.0.1:33418/callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "response_types": [
    "code"
  ],
  "token_endpoint_auth_method": "none"
}
```

## 6. Authorization ਕੋਡ ਰੀਡੀਮ ਕਰੋ

```http
POST /tenant2/token HTTP/1.1
Host: auth.example.com
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code
&code=code-1
&redirect_uri=http://127.0.0.1:33418/callback
&code_verifier={{code_verifier_1}}
&client_id=https://client.example.com/oauth/client-metadata.json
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

## 7. Authorization ਸਰਵਰ Client ID Metadata Document ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ

```http
GET /oauth/client-metadata.json HTTP/1.1
Host: client.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "client_id": "https://client.example.com/oauth/client-metadata.json",
  "client_name": "Notes Desktop (CIMD)",
  "redirect_uris": [
    "http://127.0.0.1:33418/callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "response_types": [
    "code"
  ],
  "token_endpoint_auth_method": "none"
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
        "text": "list_my_notes ran for 00u-alice via https://client.example.com/oauth/client-metadata.json"
      }
    ],
    "structuredContent": {
      "tool": "list_my_notes",
      "acting_for": "00u-alice",
      "via_client": "https://client.example.com/oauth/client-metadata.json",
      "audience": "https://mcp.example.com/notes"
    }
  }
}
```

ਕਲਾਇੰਟ 2 ਕੋਲ CIMD ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਇਹ ਪੁਰਾਣੀ ਹੋ ਚੁੱਕੀ Dynamic Client
Registration ਵੱਲ ਮੁੜਦਾ ਹੈ। ਇਹ `application_type`ਨੂੰ ਸ਼ਾਮਲ ਨਹੀਂ ਕਰਦਾ, ਜਿਸਨੂੰ OpenID Connect `web`,
ਮੰਨਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਵੈੱਬ ਕਲਾਇੰਟ loopback redirect URI ਨਹੀਂ ਵਰਤ ਸਕਦਾ।

## 9. ਕਾਲ ਕਰੋ `list_my_notes` ਟੋਕਨ ਤੋਂ ਬਿਨਾਂ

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

## 10. ਸੁਰੱਖਿਅਤ ਸਰੋਤ ਦਾ ਮੈਟਾਡਾਟਾ ਪ੍ਰਾਪਤ ਕਰੋ (RFC 9728)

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
    "https://auth.example.com/tenant2"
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

## 11. authorization ਸਰਵਰ ਦਾ ਮੈਟਾਡਾਟਾ ਲੱਭੋ (SEP-2351 ਕ੍ਰਮ)

```http
GET /.well-known/oauth-authorization-server/tenant2 HTTP/1.1
Host: auth.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "issuer": "https://auth.example.com/tenant2",
  "authorization_endpoint": "https://auth.example.com/tenant2/authorize",
  "token_endpoint": "https://auth.example.com/tenant2/token",
  "response_types_supported": [
    "code"
  ],
  "grant_types_supported": [
    "authorization_code",
    "refresh_token"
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
  "client_id_metadata_document_supported": true,
  "registration_endpoint": "https://auth.example.com/tenant2/register"
}
```

## 12. Dynamic Client Registration (ਪੁਰਾਣੀ ਹੋ ਚੁੱਕੀ)

```http
POST /tenant2/register HTTP/1.1
Host: auth.example.com
Content-Type: application/json

{
  "client_name": "Notes Desktop",
  "redirect_uris": [
    "http://127.0.0.1:33418/callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "response_types": [
    "code"
  ],
  "token_endpoint_auth_method": "none"
}
```

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "invalid_redirect_uri",
  "error_description": "http://127.0.0.1:33418/callback isn't allowed for application_type web; native apps register as native"
}
```

ਕਲਾਇੰਟ 3 ਆਪਣੇ loopback redirect URI ਲਈ `application_type` `native` ਭੇਜਦਾ ਹੈ।

## 13. ਕਾਲ ਕਰੋ `list_my_notes` ਟੋਕਨ ਤੋਂ ਬਿਨਾਂ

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

## 14. ਸੁਰੱਖਿਅਤ ਸਰੋਤ ਦਾ ਮੈਟਾਡਾਟਾ ਪ੍ਰਾਪਤ ਕਰੋ (RFC 9728)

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
    "https://auth.example.com/tenant2"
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

## 15. authorization ਸਰਵਰ ਦਾ ਮੈਟਾਡਾਟਾ ਲੱਭੋ (SEP-2351 ਕ੍ਰਮ)

```http
GET /.well-known/oauth-authorization-server/tenant2 HTTP/1.1
Host: auth.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "issuer": "https://auth.example.com/tenant2",
  "authorization_endpoint": "https://auth.example.com/tenant2/authorize",
  "token_endpoint": "https://auth.example.com/tenant2/token",
  "response_types_supported": [
    "code"
  ],
  "grant_types_supported": [
    "authorization_code",
    "refresh_token"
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
  "client_id_metadata_document_supported": true,
  "registration_endpoint": "https://auth.example.com/tenant2/register"
}
```

## 16. Dynamic Client Registration (ਪੁਰਾਣੀ ਹੋ ਚੁੱਕੀ)

```http
POST /tenant2/register HTTP/1.1
Host: auth.example.com
Content-Type: application/json

{
  "client_name": "Notes Desktop",
  "redirect_uris": [
    "http://127.0.0.1:33418/callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "response_types": [
    "code"
  ],
  "token_endpoint_auth_method": "none",
  "application_type": "native"
}
```

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "client_id": "tenant2-dcr-1",
  "client_id_issued_at": 1800000000,
  "application_type": "native",
  "redirect_uris": [
    "http://127.0.0.1:33418/callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "token_endpoint_auth_method": "none"
}
```

## 17. Authorization ਬੇਨਤੀ (ਵਰਤੋਂਕਾਰ ਸਾਈਨ ਇਨ ਕਰਦਾ ਹੈ ਅਤੇ ਸਹਿਮਤੀ ਦਿੰਦਾ ਹੈ)

```http
GET /tenant2/authorize?response_type=code
    &client_id=tenant2-dcr-1
    &redirect_uri=http://127.0.0.1:33418/callback
    &scope=notes:read
    &state={{state_2}}
    &code_challenge={{code_challenge_2}}
    &code_challenge_method=S256
    &resource=https://mcp.example.com/notes HTTP/1.1
Host: auth.example.com
X-Fixture-User: alice
```

```http
HTTP/1.1 302 Found
Location: http://127.0.0.1:33418/callback?code=code-3&state={{state_2}}&iss=https://auth.example.com/tenant2
```

## 18. Authorization ਕੋਡ ਰੀਡੀਮ ਕਰੋ

```http
POST /tenant2/token HTTP/1.1
Host: auth.example.com
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code
&code=code-3
&redirect_uri=http://127.0.0.1:33418/callback
&code_verifier={{code_verifier_2}}
&client_id=tenant2-dcr-1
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
  "scope": "notes:read"
}
```

## 19. ਕਾਲ ਕਰੋ `list_my_notes` ਐਕਸੈੱਸ ਟੋਕਨ ਨਾਲ

```http
POST /notes HTTP/1.1
Host: mcp.example.com
Content-Type: application/json
Accept: application/json, text/event-stream
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: list_my_notes
Authorization: Bearer {{access_token_2}}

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
        "text": "list_my_notes ran for 00u-alice via tenant2-dcr-1"
      }
    ],
    "structuredContent": {
      "tool": "list_my_notes",
      "acting_for": "00u-alice",
      "via_client": "tenant2-dcr-1",
      "audience": "https://mcp.example.com/notes"
    }
  }
}
```

## ਡੀਕੋਡ ਕੀਤੇ ਟੋਕਨ

ਹਰ ਟੋਕਨ ਇੱਕ ਅਸਥਾਈ ਕੁੰਜੀ ਨਾਲ ਸਾਈਨ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਜੋ fixture ਸ਼ੁਰੂ ਹੋਣ ਵੇਲੇ ਬਣਾਈ ਜਾਂਦੀ ਹੈ।

| ਟੋਕਨ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant2` | `00u-alice` | `https://mcp.example.com/notes` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant2` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

ਹੈਡਰ: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

```json
{
  "iss": "https://auth.example.com/tenant2",
  "sub": "00u-alice",
  "aud": "https://mcp.example.com/notes",
  "client_id": "https://client.example.com/oauth/client-metadata.json",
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
  "iss": "https://auth.example.com/tenant2",
  "sub": "00u-alice",
  "aud": "https://mcp.example.com/notes",
  "client_id": "tenant2-dcr-1",
  "scope": "notes:read",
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