# ਸੇਵਾ ਦੀ ਪਛਾਣ: OAuth ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲ ਐਕਸਟੈਂਸ਼ਨ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਦੋ ਪਿਛੋਕੜ ਸੇਵਾਵਾਂ ਬਿਨਾਂ ਕਿਸੇ ਯੂਜ਼ਰ ਦੇ, ਆਪਣੇ ਵਜੋਂ MCP ਸਰਵਰਾਂ ਨੂੰ ਕਾਲ ਕਰਦੀਆਂ ਹਨ, ਅਤੇ ਇਸਤੇਮਾਲ ਕਰਦੀਆਂ ਹਨ
OAuth ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲ ਐਕਸਟੈਂਸ਼ਨ
(`io.modelcontextprotocol/oauth-client-credentials`)ਹਰੇਕ ਐਕਸੈੱਸ ਟੋਕਨ ਦਾ `sub`
ਸੇਵਾ ਦਾ ਆਪਣਾ ਹੁੰਦਾ ਹੈ `client_id`.

ਇਹ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਤਿਆਰ ਕੀਤਾ ਗਿਆ ਸੀ `solution/python/demo.py --write-transcripts`
ਸਥਾਨਕ ਸਿੱਖਿਆਤਮਕ ਫਿਕਸਚਰਾਂ ਤੋਂ। ਇਸਨੂੰ ਹੱਥੀਂ ਨਾ ਸੋਧੋ: ਇੱਕ ਟੈਸਟ ਇਸਨੂੰ ਮੁੜ ਤਿਆਰ ਕਰਦਾ ਹੈ
ਅਤੇ ਤੁਲਨਾ ਕਰਦਾ ਹੈ।

- ਬੇਨਤੀ ਟਾਰਗੇਟਾਂ ਅਤੇ ਫਾਰਮ ਬਾਡੀਆਂ ਵਿੱਚ ਲਾਈਨ ਬ੍ਰੇਕ ਸਿਰਫ਼ ਦਿਖਾਉਣ ਲਈ ਹਨ। ਮੁੱਲ
  ਡੀਕੋਡ ਕੀਤੇ ਹੋਏ ਦਿਖਾਏ ਗਏ ਹਨ; ਵਾਇਰ ਉੱਤੇ ਉਹ percent-encoded ਹੁੰਦੇ ਹਨ।
- `{{name_n}}` ਪਲੇਸਹੋਲਡਰ JWT ਅਤੇ ਬੇਤਰਤੀਬ ਮੁੱਲਾਂ ਦੀ ਥਾਂ ਵਰਤੇ ਗਏ ਹਨ। ਡੀਕੋਡ ਕੀਤੇ ਟੋਕਨ
  ਅੰਤ ਵਿੱਚ ਸੂਚੀਬੱਧ ਹਨ।
- `{{basic:client_id}}` HTTP Basic `client_id:client_secret`
  ਵਿੱਚ HTTP Basic `Authorization` ਹੈਡਰ ਵਿੱਚ ਜੋੜੇ ਦੀ Base64-encoded ਪ੍ਰਤੀਨਿਧਤਾ ਲਈ ਵਰਤਿਆ ਗਿਆ ਹੈ।
- `X-Fixture-User` ਫਿਕਸਚਰ ਦੇ ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਉੱਤੇ ਯੂਜ਼ਰ ਦੇ ਬ੍ਰਾਊਜ਼ਰ ਸੈਸ਼ਨ ਦੀ ਥਾਂ ਵਰਤਿਆ ਗਿਆ ਹੈ
  ।

ਵਾਪਸ ਜਾਓ [ਪਾਠ](../README.md).

ਰਾਤਰੀ ਰਿਪੋਰਟ ਬੋਟ ਪ੍ਰਮਾਣਿਤ ਹੁੰਦਾ ਹੈ `private_key_jwt`: ਇੱਕ ਛੋਟੀ ਮਿਆਦ ਵਾਲਾ JWT
ਜਿਸ ਉੱਤੇ ਇਹ ਖੁਦ ਦਸਤਖ਼ਤ ਕਰਦਾ ਹੈ।

## 1. ਕਾਲ ਕਰੋ `nightly_summary` ਟੋਕਨ ਤੋਂ ਬਿਨਾਂ

```http
POST /reports HTTP/1.1
Host: mcp.example.com
Content-Type: application/json
Accept: application/json, text/event-stream
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: nightly_summary

{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "nightly_summary",
    "arguments": {},
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "enterprise-auth-lab",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {
        "extensions": {
          "io.modelcontextprotocol/oauth-client-credentials": {}
        }
      }
    }
  }
}
```

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer scope="reports:read", resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource/reports"
```

## 2. ਸੁਰੱਖਿਅਤ ਸਰੋਤ ਦਾ ਮੈਟਾਡੇਟਾ ਪ੍ਰਾਪਤ ਕਰੋ (RFC 9728)

```http
GET /.well-known/oauth-protected-resource/reports HTTP/1.1
Host: mcp.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "resource": "https://mcp.example.com/reports",
  "authorization_servers": [
    "https://auth.example.com/tenant1"
  ],
  "scopes_supported": [
    "reports:read"
  ],
  "bearer_methods_supported": [
    "header"
  ]
}
```

## 3. ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਦਾ ਮੈਟਾਡੇਟਾ ਲੱਭੋ (SEP-2351 ਦੇ ਕ੍ਰਮ ਅਨੁਸਾਰ)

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

## 4. ਸੇਵਾ ਵਜੋਂ ਟੋਕਨ ਦੀ ਬੇਨਤੀ ਕਰੋ

```http
POST /tenant1/token HTTP/1.1
Host: auth.example.com
Content-Type: application/x-www-form-urlencoded

grant_type=client_credentials
&resource=https://mcp.example.com/reports
&scope=reports:read
&client_assertion_type=urn:ietf:params:oauth:client-assertion-type:jwt-bearer
&client_assertion={{client_assertion_1}}
```

```http
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: no-store

{
  "access_token": "{{access_token_1}}",
  "token_type": "Bearer",
  "expires_in": 600,
  "scope": "reports:read"
}
```

## 5. ਕਾਲ ਕਰੋ `nightly_summary` ਐਕਸੈੱਸ ਟੋਕਨ ਨਾਲ

```http
POST /reports HTTP/1.1
Host: mcp.example.com
Content-Type: application/json
Accept: application/json, text/event-stream
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: nightly_summary
Authorization: Bearer {{access_token_1}}

{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "nightly_summary",
    "arguments": {},
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "enterprise-auth-lab",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {
        "extensions": {
          "io.modelcontextprotocol/oauth-client-credentials": {}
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
        "text": "nightly_summary ran for no user via nightly-report-bot"
      }
    ],
    "structuredContent": {
      "tool": "nightly_summary",
      "acting_for": null,
      "via_client": "nightly-report-bot",
      "audience": "https://mcp.example.com/reports"
    }
  }
}
```

ਨੋਟਸ ਇੰਡੈਕਸਰ ਕਲਾਇੰਟ ਸੀਕ੍ਰਿਟ ਨਾਲ ਪ੍ਰਮਾਣਿਤ ਹੁੰਦਾ ਹੈ (HTTP Basic)। ਫਿਰ ਇਹ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ
ਇੱਕ ਅਜਿਹਾ ਟੂਲ ਵਰਤਣ ਦੀ ਜੋ ਕਿਸੇ ਯੂਜ਼ਰ ਲਈ ਕੰਮ ਕਰਦਾ ਹੈ। ਇਸਦੇ ਟੋਕਨ ਦਾ ਸਕੋਪ ਸਹੀ ਹੈ, ਪਰ ਇਸ ਵਿੱਚ ਕੋਈ ਯੂਜ਼ਰ ਨਹੀਂ, ਇਸ ਲਈ
ਸਰਵਰ ਇਨਕਾਰ ਕਰਦਾ ਹੈ।

## 6. ਕਾਲ ਕਰੋ `index_stats` ਟੋਕਨ ਤੋਂ ਬਿਨਾਂ

```http
POST /notes HTTP/1.1
Host: mcp.example.com
Content-Type: application/json
Accept: application/json, text/event-stream
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: index_stats

{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "index_stats",
    "arguments": {},
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "enterprise-auth-lab",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {
        "extensions": {
          "io.modelcontextprotocol/oauth-client-credentials": {}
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

## 7. ਸੁਰੱਖਿਅਤ ਸਰੋਤ ਦਾ ਮੈਟਾਡੇਟਾ ਪ੍ਰਾਪਤ ਕਰੋ (RFC 9728)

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

## 8. ਅਧਿਕਾਰਕਰਨ ਸਰਵਰ ਦਾ ਮੈਟਾਡੇਟਾ ਲੱਭੋ (SEP-2351 ਦੇ ਕ੍ਰਮ ਅਨੁਸਾਰ)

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

## 9. ਸੇਵਾ ਵਜੋਂ ਟੋਕਨ ਦੀ ਬੇਨਤੀ ਕਰੋ

```http
POST /tenant1/token HTTP/1.1
Host: auth.example.com
Content-Type: application/x-www-form-urlencoded
Authorization: Basic {{basic:notes-indexer}}

grant_type=client_credentials
&resource=https://mcp.example.com/notes
&scope=notes:read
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

## 10. ਕਾਲ ਕਰੋ `index_stats` ਐਕਸੈੱਸ ਟੋਕਨ ਨਾਲ

```http
POST /notes HTTP/1.1
Host: mcp.example.com
Content-Type: application/json
Accept: application/json, text/event-stream
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: index_stats
Authorization: Bearer {{access_token_2}}

{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "index_stats",
    "arguments": {},
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientInfo": {
        "name": "enterprise-auth-lab",
        "version": "1.0.0"
      },
      "io.modelcontextprotocol/clientCapabilities": {
        "extensions": {
          "io.modelcontextprotocol/oauth-client-credentials": {}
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
        "text": "index_stats ran for no user via notes-indexer"
      }
    ],
    "structuredContent": {
      "tool": "index_stats",
      "acting_for": null,
      "via_client": "notes-indexer",
      "audience": "https://mcp.example.com/notes"
    }
  }
}
```

## 11. ਕਾਲ ਕਰੋ `list_my_notes` ਐਕਸੈੱਸ ਟੋਕਨ ਨਾਲ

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
      "io.modelcontextprotocol/clientCapabilities": {
        "extensions": {
          "io.modelcontextprotocol/oauth-client-credentials": {}
        }
      }
    }
  }
}
```

```http
HTTP/1.1 403 Forbidden
Content-Type: application/json

{
  "error": "user_delegation_required",
  "error_description": "list_my_notes acts for a user; a service token has no user"
}
```

## ਡੀਕੋਡ ਕੀਤੇ ਟੋਕਨ

ਹਰੇਕ ਟੋਕਨ ਉੱਤੇ ਫਿਕਸਚਰ ਸ਼ੁਰੂ ਹੋਣ ਵੇਲੇ ਬਣਾਈ ਗਈ ਇੱਕ ਅਸਥਾਈ ਕੁੰਜੀ ਨਾਲ ਦਸਤਖ਼ਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।

| ਟੋਕਨ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{client_assertion_1}}` | `client-authentication+jwt` | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `notes-indexer` | `https://mcp.example.com/notes` |

### `{{client_assertion_1}}`

ਹੈਡਰ: `{"alg": "ES256", "kid": "report-bot-teaching-key", "typ": "client-authentication+jwt"}`

```json
{
  "iss": "nightly-report-bot",
  "sub": "nightly-report-bot",
  "aud": "https://auth.example.com/tenant1",
  "iat": 1800000000,
  "exp": 1800000120,
  "jti": "ca-1"
}
```

### `{{access_token_1}}`

ਹੈਡਰ: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

```json
{
  "iss": "https://auth.example.com/tenant1",
  "sub": "nightly-report-bot",
  "aud": "https://mcp.example.com/reports",
  "client_id": "nightly-report-bot",
  "scope": "reports:read",
  "iat": 1800000000,
  "exp": 1800000600,
  "jti": "at-1"
}
```

### `{{access_token_2}}`

ਹੈਡਰ: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

```json
{
  "iss": "https://auth.example.com/tenant1",
  "sub": "notes-indexer",
  "aud": "https://mcp.example.com/notes",
  "client_id": "notes-indexer",
  "scope": "notes:read",
  "iat": 1800000000,
  "exp": 1800000600,
  "jti": "at-2"
}
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->