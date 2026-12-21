# MCP ಸರ್ವರ್ ಸ್ಥಳಾಂತರಗೊಂಡ ನಂತರದ ಕ್ಲೈಂಟ್ ನೋಂದಣಿ

> ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಟಿಪ್ಪಣಿಗಳ MCP ಸರ್ವರ್ ಈಗ ಎರಡನೇ ಟೆನಂಟ್‌ಗೆ ಸ್ಥಳಾಂತರಗೊಳ್ಳುತ್ತದೆ. ಮೂರು ಡೆಸ್ಕ್‌ಟಾಪ್ ಕ್ಲೈಂಟ್‌ಗಳು ಪ್ರತಿಯೊಂದೂ
MCP ಶಿಫಾರಸು ಮಾಡುವ ಕ್ರಮದಲ್ಲಿ ಹೊಸ issuer ಗಾಗಿ ಕ್ಲೈಂಟ್ ID ಅನ್ನು ಕಂಡುಕೊಳ್ಳುತ್ತವೆ: ಮೊದಲೇ ನೋಂದಾಯಿಸಲಾದುದು, ನಂತರ
CIMD, ತದನಂತರ ಸರಿಯಾದದರೊಂದಿಗೆ ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ Dynamic Client Registration
`application_type`.

ಈ ಪ್ರತಿಲಿಪಿಯನ್ನು ರಚಿಸಿದ್ದು `solution/python/demo.py --write-transcripts`
ಸ್ಥಳೀಯ ಬೋಧನಾ ಫಿಕ್ಚರ್‌ಗಳಿಂದ. ಇದನ್ನು ಕೈಯಾರೆ ಸಂಪಾದಿಸಬೇಡಿ: ಒಂದು ಪರೀಕ್ಷೆಯು ಇದನ್ನು ಮತ್ತೆ ರಚಿಸಿ
ಹೋಲಿಸುತ್ತದೆ.

- ವಿನಂತಿ ಗುರಿಗಳಲ್ಲಿನ ಮತ್ತು ಫಾರ್ಮ್ ಬಾಡಿಗಳಲ್ಲಿನ ಸಾಲು ವಿರಾಮಗಳು ಪ್ರದರ್ಶನಕ್ಕಾಗಿ ಮಾತ್ರ. ಮೌಲ್ಯಗಳನ್ನು
  ಡಿಕೋಡ್ ಮಾಡಿದ ರೂಪದಲ್ಲಿ ತೋರಿಸಲಾಗಿದೆ; ವೈರ್‌ನಲ್ಲಿ ಅವು percent-encoded ಆಗಿರುತ್ತವೆ.
- `{{name_n}}` ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳು JWTಗಳು ಮತ್ತು ಯಾದೃಚ್ಛಿಕ ಮೌಲ್ಯಗಳನ್ನು ಬದಲಿಸುತ್ತವೆ. ಡಿಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್‌ಗಳನ್ನು
  ಕೊನೆಯಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾಗಿದೆ.
- `{{basic:client_id}}` ಇದು Base64-encoded `client_id:client_secret`
  HTTP Basic‌ನಲ್ಲಿನ ಜೋಡಿಯನ್ನು `Authorization` ಹೆಡರ್‌ನಲ್ಲಿ ಸೂಚಿಸುತ್ತದೆ.
- `X-Fixture-User` ಇದು ಫಿಕ್ಚರ್‌ನಲ್ಲಿರುವ ಬಳಕೆದಾರರ ಬ್ರೌಸರ್ ಸೆಷನ್ ಅನ್ನು
  authorization server‌ನಲ್ಲಿ ಸೂಚಿಸುತ್ತದೆ.

ಪಾಠಕ್ಕೆ [ಹಿಂತಿರುಗಿ](../README.md).

ಟಿಪ್ಪಣಿಗಳ ಸರ್ವರ್ ಈಗ ಟೆನಂಟ್ 2 ಅನ್ನು ಬಳಸುತ್ತದೆ. ಪ್ರತಿಯೊಂದು ಕ್ಲೈಂಟ್‌ನಲ್ಲೂ ಟೆನಂಟ್ 1 ನೀಡಿದ ಕ್ಲೈಂಟ್ ID ಇದೆ; ಅದು ಟೆನಂಟ್ 1ರ issuer‌ಗೆ ಜೋಡಿಸಲಾಗಿದೆ,
ಆದ್ದರಿಂದ ಅವುಗಳಲ್ಲಿ ಯಾವುದೂ ಅದನ್ನು ಟೆನಂಟ್ 2ಕ್ಕೆ ಕಳುಹಿಸುವುದಿಲ್ಲ. ಕ್ಲೈಂಟ್
1ರಲ್ಲಿ Client ID Metadata Document ಇದೆ (CIMD), ಇದನ್ನು ಟೆನಂಟ್ 2 ಬೆಂಬಲಿಸುವುದರಿಂದ ಅದು ಎಂದಿಗೂ
ನೋಂದಣಿ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಕರೆ ಮಾಡುವುದಿಲ್ಲ.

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

## 3. authorization server ಮೆಟಾಡೇಟಾವನ್ನು ಹುಡುಕಿ (SEP-2351 ಕ್ರಮ)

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

## 4. Authorization ವಿನಂತಿ (ಬಳಕೆದಾರರು ಸೈನ್ ಇನ್ ಮಾಡಿ ಸಮ್ಮತಿ ನೀಡುತ್ತಾರೆ)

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

## 5. Authorization server Client ID Metadata Document ಅನ್ನು ಪಡೆಯುತ್ತದೆ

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

## 6. Authorization ಕೋಡ್ ಅನ್ನು ವಿನಿಮಯಿಸಿ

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

## 7. Authorization server Client ID Metadata Document ಅನ್ನು ಪಡೆಯುತ್ತದೆ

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

## 8. ಕರೆ ಮಾಡಿ `list_my_notes` ಪ್ರವೇಶ ಟೋಕನ್‌ನೊಂದಿಗೆ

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

ಕ್ಲೈಂಟ್ 2ರಲ್ಲಿ CIMD ಇಲ್ಲ, ಆದ್ದರಿಂದ ಅದು ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ Dynamic Client
Registration‌ಗೆ ಮರಳುತ್ತದೆ. ಅದು `application_type`, ಅನ್ನು OpenID Connect ಹೀಗೆ ಪರಿಗಣಿಸುತ್ತದೆ `web`,
ಮತ್ತು ವೆಬ್ ಕ್ಲೈಂಟ್ ಲೂಪ್‌ಬ್ಯಾಕ್ redirect URI ಅನ್ನು ಬಳಸಲು ಸಾಧ್ಯವಿಲ್ಲ.

## 9. ಕರೆ ಮಾಡಿ `list_my_notes` ಟೋಕನ್ ಇಲ್ಲದೆ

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

## 10. ಸಂರಕ್ಷಿತ ಸಂಪನ್ಮೂಲದ ಮೆಟಾಡೇಟಾವನ್ನು ಪಡೆಯಿರಿ (RFC 9728)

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

## 11. authorization server ಮೆಟಾಡೇಟಾವನ್ನು ಹುಡುಕಿ (SEP-2351 ಕ್ರಮ)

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

## 12. Dynamic Client Registration (ಅಸಮ್ಮತಿಗೊಳಿಸಲಾಗಿದೆ)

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

ಕ್ಲೈಂಟ್ 3 ಕಳುಹಿಸುವುದು `application_type` `native` ಅದರ ಲೂಪ್‌ಬ್ಯಾಕ್ redirect URI ಗಾಗಿ.

## 13. ಕರೆ ಮಾಡಿ `list_my_notes` ಟೋಕನ್ ಇಲ್ಲದೆ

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

## 14. ಸಂರಕ್ಷಿತ ಸಂಪನ್ಮೂಲದ ಮೆಟಾಡೇಟಾವನ್ನು ಪಡೆಯಿರಿ (RFC 9728)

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

## 15. authorization server ಮೆಟಾಡೇಟಾವನ್ನು ಹುಡುಕಿ (SEP-2351 ಕ್ರಮ)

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

## 16. Dynamic Client Registration (ಅಸಮ್ಮತಿಗೊಳಿಸಲಾಗಿದೆ)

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

## 17. Authorization ವಿನಂತಿ (ಬಳಕೆದಾರರು ಸೈನ್ ಇನ್ ಮಾಡಿ ಸಮ್ಮತಿ ನೀಡುತ್ತಾರೆ)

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

## 18. Authorization ಕೋಡ್ ಅನ್ನು ವಿನಿಮಯಿಸಿ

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

## 19. ಕರೆ ಮಾಡಿ `list_my_notes` ಪ್ರವೇಶ ಟೋಕನ್‌ನೊಂದಿಗೆ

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

## ಡಿಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್‌ಗಳು

ಫಿಕ್ಚರ್ ಪ್ರಾರಂಭವಾದಾಗ ರಚಿಸಲಾದ ತಾತ್ಕಾಲಿಕ ಕೀಲಿಯಿಂದ ಪ್ರತಿಯೊಂದು ಟೋಕನ್‌ಗೆ ಸಹಿ ಮಾಡಲಾಗಿದೆ.

| ಟೋಕನ್ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant2` | `00u-alice` | `https://mcp.example.com/notes` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant2` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

ಹೆಡರ್: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

ಹೆಡರ್: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->