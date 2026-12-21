# ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ ಅಧಿಕಾರೀಕರಣ: ID-JAG ವಿನಿಮಯ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಬ್ರೌಸರ್ ಮರುನಿರ್ದೇಶನವಿಲ್ಲದೆ AI ಏಜೆಂಟ್ ಆಲಿಸ್‌ಗಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ. ಎಂಟರ್‌ಪ್ರೈಸ್ IdP
ಆಲಿಸ್‌ನ ID ಟೋಕನ್ ಅನ್ನು MCP ಅಧಿಕಾರೀಕರಣ
ಸರ್ವರ್‌ಗಾಗಿ audience ಹೊಂದಿರುವ ID-JAG ಆಗಿ ವಿನಿಮಯ ಮಾಡುತ್ತದೆ. ಆ ಸರ್ವರ್ ಅದನ್ನು ಪರಿಶೀಲಿಸಿ, audience
MCP ಸರ್ವರ್ ಆಗಿರುವ access token ನೀಡುತ್ತದೆ. ಮೂರು ಟೋಕನ್‌ಗಳು, ಮೂರು audiences.

ಈ ಸಂಭಾಷಣೆಯನ್ನು ರಚಿಸಿದ್ದು `solution/python/demo.py --write-transcripts`
ಸ್ಥಳೀಯ ಬೋಧನಾ ಫಿಕ್ಚರ್‌ಗಳಿಂದ. ಇದನ್ನು ಕೈಯಾರೆ ಸಂಪಾದಿಸಬೇಡಿ: ಒಂದು ಪರೀಕ್ಷೆಯು ಇದನ್ನು ಮರುರಚಿಸಿ
ಹೋಲಿಕೆ ಮಾಡುತ್ತದೆ.

- ವಿನಂತಿ ಗುರಿಗಳು ಮತ್ತು ಫಾರ್ಮ್ ಬಾಡಿಗಳಲ್ಲಿನ ಸಾಲು ವಿರಾಮಗಳು ಪ್ರದರ್ಶನಕ್ಕಾಗಿ ಮಾತ್ರ. ಮೌಲ್ಯಗಳನ್ನು
  ಡಿಕೋಡ್ ಮಾಡಿದ ರೂಪದಲ್ಲಿ ತೋರಿಸಲಾಗಿದೆ; ವೈರ್‌ನಲ್ಲಿ ಅವು percent-encoded ಆಗಿರುತ್ತವೆ.
- `{{name_n}}` ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳು JWTಗಳು ಮತ್ತು ಯಾದೃಚ್ಛಿಕ ಮೌಲ್ಯಗಳನ್ನು ಬದಲಿಸುತ್ತವೆ. ಡಿಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್‌ಗಳನ್ನು
  ಕೊನೆಯಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾಗಿದೆ.
- `{{basic:client_id}}` ಇದು Base64-ಎನ್‌ಕೋಡ್ ಮಾಡಿದ `client_id:client_secret`
  ಜೋಡಿಯನ್ನು HTTP Basic `Authorization` ಹೆಡರ್‌ನಲ್ಲಿ ಸೂಚಿಸುತ್ತದೆ.
- `X-Fixture-User` ಇದು ಫಿಕ್ಚರ್‌ನ
  ಅಧಿಕಾರೀಕರಣ ಸರ್ವರ್‌ನಲ್ಲಿನ ಬಳಕೆದಾರರ ಬ್ರೌಸರ್ ಸೆಷನ್ ಅನ್ನು ಪ್ರತಿನಿಧಿಸುತ್ತದೆ.

ಇಲ್ಲಿಗೆ ಹಿಂತಿರುಗಿ: [ಪಾಠ](../README.md).

## 1. ಕರೆ ಮಾಡಿ `list_my_notes` ಟೋಕನ್ ಇಲ್ಲದೆ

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

## 2. ಸಂರಕ್ಷಿತ ಸಂಪನ್ಮೂಲದ ಮೆಟಾಡೇಟಾವನ್ನು ಪಡೆಯಿರಿ (RFC 9728)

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

## 4. ಎಂಟರ್‌ಪ್ರೈಸ್ IdPಯ ಮೆಟಾಡೇಟಾವನ್ನು ಹುಡುಕಿ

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

## 5. ಎಂಟರ್‌ಪ್ರೈಸ್ IdPಯ ಮೆಟಾಡೇಟಾವನ್ನು ಹುಡುಕಿ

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

## 6. ಎಂಟರ್‌ಪ್ರೈಸ್ IdPಯಲ್ಲಿ ID ಟೋಕನ್ ಅನ್ನು ID-JAG ಆಗಿ ವಿನಿಮಯ ಮಾಡಿ (RFC 8693)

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

## 7. MCP ಅಧಿಕಾರೀಕರಣ ಸರ್ವರ್‌ನಲ್ಲಿ ID-JAG ಅನ್ನು ರಿಡೀಮ್ ಮಾಡಿ (RFC 7523)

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

## 8. ಕರೆ ಮಾಡಿ `list_my_notes` access token ಬಳಸಿ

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

MCP ಸರ್ವರ್ ಎಂದಿಗೂ ID-JAG ಅನ್ನು ಸ್ವೀಕರಿಸುವುದಿಲ್ಲವೆಂದು ಸಾಬೀತುಪಡಿಸಲು, ಏಜೆಂಟ್ ID-JAG ಅನ್ನು
ಅದನ್ನೇ bearer token ಆಗಿ ಒದಗಿಸುತ್ತದೆ. ಸರ್ವರ್‌ಗೆ ಒಂದು `at+jwt` ಅದರ
ಅಧಿಕಾರೀಕರಣ ಸರ್ವರ್‌ನಿಂದ ಬಂದ access token ಬೇಕಾಗಿರುವುದರಿಂದ, ಅದು ಕರೆಯನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ.

## 9. ಕರೆ ಮಾಡಿ `list_my_notes` ID-JAG ಅನ್ನು bearer token ಆಗಿ ಬಳಸಿ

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

## ಡಿಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್‌ಗಳು

ಫಿಕ್ಚರ್ ಆರಂಭವಾದಾಗ ರಚಿಸಲಾದ ತಾತ್ಕಾಲಿಕ ಕೀಲಿಯಿಂದ ಪ್ರತಿಯೊಂದು ಟೋಕನ್‌ಗೆ ಸಹಿ ಮಾಡಲಾಗಿದೆ.

| ಟೋಕನ್ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{id_token_1}}` | `jwt` | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` |
| `{{id_jag_1}}` | `oauth-id-jag+jwt` | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{id_token_1}}`

ಹೆಡರ್: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "jwt"}`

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

ಹೆಡರ್: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "oauth-id-jag+jwt"}`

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

ಹೆಡರ್: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->