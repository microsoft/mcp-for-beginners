# ಸೇವೆಯ ಗುರುತು: OAuth client credentials ವಿಸ್ತರಣೆ

> ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಎರಡು ಹಿನ್ನೆಲೆ ಸೇವೆಗಳು ಬಳಕೆದಾರರಿಲ್ಲದೆ ತಮ್ಮದೇ ಗುರುತಿನಲ್ಲಿ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಕರೆಯಲು
OAuth client credentials ವಿಸ್ತರಣೆಯನ್ನು ಬಳಸುತ್ತವೆ
(`io.modelcontextprotocol/oauth-client-credentials`). ಪ್ರತಿ ಪ್ರವೇಶ ಟೋಕನ್‌ನ `sub`
ಮೌಲ್ಯವು ಆ ಸೇವೆಯದೇ `client_id`.

ಈ ಪ್ರತಿಲಿಪಿಯನ್ನು ರಚಿಸಿದ್ದು `solution/python/demo.py --write-transcripts`
ಸ್ಥಳೀಯ ಬೋಧನಾ ಫಿಕ್ಚರ್‌ಗಳಿಂದ. ಇದನ್ನು ಕೈಯಾರೆ ಸಂಪಾದಿಸಬೇಡಿ: ಒಂದು ಪರೀಕ್ಷೆಯು ಇದನ್ನು ಮತ್ತೆ ರಚಿಸಿ
ಹೋಲಿಸುತ್ತದೆ.

- ವಿನಂತಿಯ ಗುರಿಗಳಲ್ಲಿನ ಮತ್ತು ಫಾರ್ಮ್‌ನ ಮುಖ್ಯಾಂಶಗಳಲ್ಲಿನ ಸಾಲು ವಿರಾಮಗಳು ಪ್ರದರ್ಶನಕ್ಕಾಗಿ ಮಾತ್ರ. ಮೌಲ್ಯಗಳನ್ನು
  ಡಿಕೋಡ್ ಮಾಡಿದ ರೂಪದಲ್ಲಿ ತೋರಿಸಲಾಗಿದೆ; ಅವು ಪ್ರಸರಣದ ವೇಳೆ ಶೇಕಡಾ-ಎನ್‌ಕೋಡ್ ಆಗಿರುತ್ತವೆ.
- `{{name_n}}` ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳು JWTಗಳು ಮತ್ತು ಯಾದೃಚ್ಛಿಕ ಮೌಲ್ಯಗಳ ಬದಲಿಗೆ ಇವೆ. ಡಿಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್‌ಗಳನ್ನು
  ಕೊನೆಯಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾಗಿದೆ.
- `{{basic:client_id}}` ಇದು Base64-ಎನ್‌ಕೋಡ್ ಮಾಡಿದ `client_id:client_secret`
  HTTP Basic `Authorization` ಹೆಡರ್‌ನಲ್ಲಿರುವ ಜೋಡಿಯನ್ನು ಸೂಚಿಸುತ್ತದೆ.
- `X-Fixture-User` ಇದು ಫಿಕ್ಚರ್‌ನಲ್ಲಿರುವ ಬಳಕೆದಾರರ ಬ್ರೌಸರ್ ಸೆಷನ್‌ಗೆ ಬದಲಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ
  ಅಧಿಕಾರೀಕರಣ ಸರ್ವರ್‌ನಲ್ಲಿ.

ಇಲ್ಲಿಗೆ ಹಿಂತಿರುಗಿ [ಪಾಠಕ್ಕೆ](../README.md).

ರಾತ್ರಿಯ ವರದಿ ಬಾಟ್ ಇದನ್ನು ಬಳಸಿ ದೃಢೀಕರಿಸಿಕೊಳ್ಳುತ್ತದೆ `private_key_jwt`: ಅಲ್ಪಾವಧಿಯ JWT
ಅದನ್ನು ಅದು ತಾನೇ ಸಹಿ ಮಾಡುತ್ತದೆ.

## 1. ಕರೆ ಮಾಡಿ `nightly_summary` ಟೋಕನ್ ಇಲ್ಲದೆ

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

## 2. ಸಂರಕ್ಷಿತ ಸಂಪನ್ಮೂಲದ ಮೆಟಾಡೇಟಾವನ್ನು ಪಡೆಯಿರಿ (RFC 9728)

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

## 3. ಅಧಿಕಾರೀಕರಣ ಸರ್ವರ್‌ನ ಮೆಟಾಡೇಟಾವನ್ನು ಹುಡುಕಿ (SEP-2351 ಕ್ರಮ)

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

## 4. ಸೇವೆಯಾಗಿ ಟೋಕನ್‌ಗಾಗಿ ವಿನಂತಿಸಿ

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

## 5. ಕರೆ ಮಾಡಿ `nightly_summary` ಪ್ರವೇಶ ಟೋಕನ್‌ನೊಂದಿಗೆ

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

ಟಿಪ್ಪಣಿಗಳ ಸೂಚ್ಯಂಕಕಾರನು ಕ್ಲೈಂಟ್ ರಹಸ್ಯವನ್ನು ಬಳಸಿ ದೃಢೀಕರಿಸಿಕೊಳ್ಳುತ್ತದೆ (HTTP Basic). ನಂತರ ಅದು ಪ್ರಯತ್ನಿಸುತ್ತದೆ
ಬಳಕೆದಾರರ ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಒಂದು ಟೂಲ್ ಅನ್ನು. ಅದರ ಟೋಕನ್‌ಗೆ ಸರಿಯಾದ ಸ್ಕೋಪ್ ಇದೆ, ಆದರೆ ಬಳಕೆದಾರರಿಲ್ಲ; ಆದ್ದರಿಂದ
ಸರ್ವರ್ ನಿರಾಕರಿಸುತ್ತದೆ.

## 6. ಕರೆ ಮಾಡಿ `index_stats` ಟೋಕನ್ ಇಲ್ಲದೆ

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

## 7. ಸಂರಕ್ಷಿತ ಸಂಪನ್ಮೂಲದ ಮೆಟಾಡೇಟಾವನ್ನು ಪಡೆಯಿರಿ (RFC 9728)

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

## 8. ಅಧಿಕಾರೀಕರಣ ಸರ್ವರ್‌ನ ಮೆಟಾಡೇಟಾವನ್ನು ಹುಡುಕಿ (SEP-2351 ಕ್ರಮ)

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

## 9. ಸೇವೆಯಾಗಿ ಟೋಕನ್‌ಗಾಗಿ ವಿನಂತಿಸಿ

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

## 10. ಕರೆ ಮಾಡಿ `index_stats` ಪ್ರವೇಶ ಟೋಕನ್‌ನೊಂದಿಗೆ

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

## 11. ಕರೆ ಮಾಡಿ `list_my_notes` ಪ್ರವೇಶ ಟೋಕನ್‌ನೊಂದಿಗೆ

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

## ಡಿಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್‌ಗಳು

ಫಿಕ್ಚರ್ ಪ್ರಾರಂಭವಾದಾಗ ರಚಿಸಲಾದ ತಾತ್ಕಾಲಿಕ ಕೀಲಿಯಿಂದ ಪ್ರತಿ ಟೋಕನ್‌ಗೆ ಸಹಿ ಮಾಡಲಾಗುತ್ತದೆ.

| ಟೋಕನ್ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{client_assertion_1}}` | `client-authentication+jwt` | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `notes-indexer` | `https://mcp.example.com/notes` |

### `{{client_assertion_1}}`

ಹೆಡರ್: `{"alg": "ES256", "kid": "report-bot-teaching-key", "typ": "client-authentication+jwt"}`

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

ಹೆಡರ್: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

ಹೆಡರ್: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->