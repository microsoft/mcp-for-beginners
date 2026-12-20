# ಬಳಕೆದಾರರ ಪರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವಿಕೆ: PKCE ಜೊತೆಯ authorization code

> ಈ ಪಾಠವು ಕೆಳಗಿನ ನಿರ್ದಿಷ್ಟೀಕರಣದ ಆಧಾರದಲ್ಲಿದೆ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಆಲಿಸ್ ಡೆಸ್ಕ್‌ಟಾಪ್ ಆ್ಯಪ್‌ಗೆ ಸೈನ್ ಇನ್ ಮಾಡುತ್ತಾಳೆ; ಅದು ಅವಳ ಪರವಾಗಿ notes MCP ಸರ್ವರ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ.
ಆ್ಯಪ್ MCP ಕೋರ್ ಫ್ಲೋ ಅನ್ನು ಬಳಸುತ್ತದೆ: ಸಂರಕ್ಷಿತ ಸಂಪನ್ಮೂಲದ ಮೆಟಾಡೇಟಾ, authorization server ಮೆಟಾಡೇಟಾ,
PKCE ಜೊತೆಯ authorization code, ಮತ್ತು ಒಂದು `resource` ಸೂಚಕವನ್ನು authorization ಮತ್ತು token ವಿನಂತಿಗಳಲ್ಲೂ
ಬಳಸುತ್ತದೆ.

ಈ ಪ್ರತಿಲೇಖನವನ್ನು `solution/python/demo.py --write-transcripts`
ಸ್ಥಳೀಯ teaching fixtures ನಿಂದ ರಚಿಸಲಾಗಿದೆ. ಇದನ್ನು ಕೈಯಾರೆ ತಿದ್ದುಪಡಿ ಮಾಡಬೇಡಿ: ಒಂದು ಪರೀಕ್ಷೆಯು ಇದನ್ನು ಮರುರಚಿಸಿ
ಹೋಲಿಸುತ್ತದೆ.

- ವಿನಂತಿಯ ಗುರಿಗಳು ಮತ್ತು ಫಾರ್ಮ್ ಬಾಡಿಗಳಲ್ಲಿನ ಸಾಲು ವಿರಾಮಗಳು ಪ್ರದರ್ಶನಕ್ಕಾಗಿ ಮಾತ್ರ. ಮೌಲ್ಯಗಳನ್ನು
  ಡಿಕೋಡ್ ಮಾಡಿದ ರೂಪದಲ್ಲಿ ತೋರಿಸಲಾಗಿದೆ; ವೈರ್‌ನಲ್ಲಿ ಅವು percent-encoded ಆಗಿರುತ್ತವೆ.
- `{{name_n}}` ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳು JWTಗಳು ಮತ್ತು ಯಾದೃಚ್ಛಿಕ ಮೌಲ್ಯಗಳ ಬದಲಿಗೆ ಇವೆ. ಡಿಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್‌ಗಳನ್ನು
  ಕೊನೆಯಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾಗಿದೆ.
- `{{basic:client_id}}` ಇದು Base64-ಎನ್‌ಕೋಡ್ ಮಾಡಿದ `client_id:client_secret`
  ಜೋಡಿಯನ್ನು HTTP Basic `Authorization` ಹೆಡರ್‌ನಲ್ಲಿ ಸೂಚಿಸುತ್ತದೆ.
- `X-Fixture-User` ಇದು fixture ನಲ್ಲಿನ authorization server ಗೆ ಬಳಕೆದಾರರ ಬ್ರೌಸರ್ ಸೆಷನ್ ಅನ್ನು
  ಸೂಚಿಸುತ್ತದೆ.

ಪಾಠಕ್ಕೆ [ಹಿಂತಿರುಗಿ](../README.md).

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
      "io.modelcontextprotocol/clientCapabilities": {}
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

## 3. authorization server ಮೆಟಾಡೇಟಾವನ್ನು ಹುಡುಕಿ (SEP-2351 ಕ್ರಮ)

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

## 4. Authorization ವಿನಂತಿ (ಬಳಕೆದಾರರು ಸೈನ್ ಇನ್ ಮಾಡಿ ಸಮ್ಮತಿ ನೀಡುತ್ತಾರೆ)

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

## 5. authorization code ಅನ್ನು ವಿನಿಮಯಿಸಿ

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

## 6. ಕರೆ ಮಾಡಿ `list_my_notes` access token ಜೊತೆಯಲ್ಲಿ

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

ಬಳಕೆದಾರರು ಈಗ `create_note`ಅನ್ನು ಕೇಳುತ್ತಾರೆ; ಅದಕ್ಕೆ `notes:write`ಅಗತ್ಯವಿದೆ. ಸರ್ವರ್
403 ದೋಷದೊಂದಿಗೆ ಉತ್ತರಿಸುತ್ತದೆ `insufficient_scope`ಮತ್ತು ಕ್ಲೈಂಟ್, ಅದು ಮೊದಲು ಕೇಳಿದ್ದ scope ಗಳ ಮತ್ತು ಸವಾಲಿನಲ್ಲಿ ಕೇಳಲಾದ scope ನ ಒಕ್ಕೂಟವನ್ನು ಬಳಸಿಕೊಂಡು ಮತ್ತೆ authorization ಪಡೆಯುತ್ತದೆ
ಮೊದಲು ಕೇಳಿದ್ದ scope ಗಳ ಮತ್ತು ಸವಾಲಿನಲ್ಲಿ ಕೇಳಲಾದ scope ನ ಒಕ್ಕೂಟವನ್ನು (SEP-2350).

## 7. ಕರೆ ಮಾಡಿ `create_note` access token ಜೊತೆಯಲ್ಲಿ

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

## 8. Authorization ವಿನಂತಿ (ಬಳಕೆದಾರರು ಸೈನ್ ಇನ್ ಮಾಡಿ ಸಮ್ಮತಿ ನೀಡುತ್ತಾರೆ)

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

## 9. authorization code ಅನ್ನು ವಿನಿಮಯಿಸಿ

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

## 10. ಕರೆ ಮಾಡಿ `create_note` access token ಜೊತೆಯಲ್ಲಿ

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

## ಡಿಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್‌ಗಳು

ಪ್ರತಿ ಟೋಕನ್‌ಗೂ, fixture ಪ್ರಾರಂಭವಾದಾಗ ರಚಿಸಲಾದ ತಾತ್ಕಾಲಿಕ ಕೀಲಿಯಿಂದ ಸಹಿ ಮಾಡಲಾಗಿದೆ.

| ಟೋಕನ್ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

ಹೆಡರ್: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

ಹೆಡರ್: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->