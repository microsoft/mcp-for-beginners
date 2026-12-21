# എന്റർപ്രൈസ് നിയന്ത്രിത അംഗീകാരം: ID-JAG കൈമാറ്റം

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ബ്രൗസറിലേക്ക് റീഡയറക്‌ട് ചെയ്യാതെ ആലീസിനുവേണ്ടി ഒരു AI ഏജന്റ് പ്രവർത്തിക്കുന്നു. എന്റർപ്രൈസ് IdP
ആലീസിന്റെ ID ടോക്കൺ, പ്രേക്ഷകർ MCP അംഗീകാര
സെർവറായ ഒരു ID-JAG-നായി കൈമാറ്റം ചെയ്യുന്നു. ആ സെർവർ അത് പരിശോധിച്ച്, പ്രേക്ഷകർ
MCP സെർവറായ ഒരു ആക്സസ് ടോക്കൺ നൽകുന്നു. മൂന്ന് ടോക്കണുകൾ, മൂന്ന് പ്രേക്ഷകർ.

ഈ ട്രാൻസ്ക്രിപ്റ്റ് സൃഷ്ടിച്ചത് `solution/python/demo.py --write-transcripts`
പ്രാദേശിക പഠന ഫിക്‌ചറുകളിൽ നിന്നാണ്. ഇത് കൈകൊണ്ട് തിരുത്തരുത്: ഒരു ടെസ്റ്റ് ഇത് വീണ്ടും സൃഷ്ടിച്ച്
താരതമ്യം ചെയ്യും.

- അഭ്യർത്ഥന ലക്ഷ്യങ്ങളിലെയും ഫോം ബോഡികളിലെയും വരിമുറികൾ പ്രദർശനത്തിനുവേണ്ടി മാത്രമാണ്. മൂല്യങ്ങൾ
  ഡീകോഡ് ചെയ്ത രൂപത്തിലാണ് കാണിച്ചിരിക്കുന്നത്; വയറിലൂടെ അയയ്ക്കുമ്പോൾ അവ ശതമാന-എൻകോഡ് ചെയ്തിരിക്കും.
- `{{name_n}}` പ്ലെയ്‌സ്‌ഹോൾഡറുകൾ JWT-കൾക്കും ക്രമരഹിത മൂല്യങ്ങൾക്കും പകരമാണ്. ഡീകോഡ് ചെയ്ത ടോക്കണുകൾ
  അവസാനത്തിൽ പട്ടികപ്പെടുത്തിയിരിക്കുന്നു.
- `{{basic:client_id}}` Base64-എൻകോഡ് ചെയ്ത `client_id:client_secret`
  HTTP Basic-ലെ ജോടിയെ സൂചിപ്പിക്കുന്നു `Authorization` ഹെഡറിൽ.
- `X-Fixture-User` ഫിക്‌ചറിലെ അംഗീകാര സെർവറിൽ ഉപയോക്താവിന്റെ ബ്രൗസർ സെഷനെ
  സൂചിപ്പിക്കുന്നു.

തിരികെ പോകുക: [പാഠത്തിലേക്ക്](../README.md).

## 1. വിളിക്കുക `list_my_notes` ടോക്കൺ ഇല്ലാതെ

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

## 2. സംരക്ഷിത ഉറവിടത്തിന്റെ മെറ്റാഡാറ്റ നേടുക (RFC 9728)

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

## 3. അംഗീകാര സെർവറിന്റെ മെറ്റാഡാറ്റ കണ്ടെത്തുക (SEP-2351 ക്രമം)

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

## 4. എന്റർപ്രൈസ് IdP-യുടെ മെറ്റാഡാറ്റ കണ്ടെത്തുക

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

## 5. എന്റർപ്രൈസ് IdP-യുടെ മെറ്റാഡാറ്റ കണ്ടെത്തുക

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

## 6. എന്റർപ്രൈസ് IdP-യിൽ ID ടോക്കൺ ID-JAG-നായി കൈമാറ്റം ചെയ്യുക (RFC 8693)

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

## 7. MCP അംഗീകാര സെർവറിൽ ID-JAG വീണ്ടെടുക്കുക (RFC 7523)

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

## 8. വിളിക്കുക `list_my_notes` ആക്സസ് ടോക്കൺ ഉപയോഗിച്ച്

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

MCP സെർവർ ഒരിക്കലും ID-JAG സ്വീകരിക്കുന്നില്ലെന്ന് തെളിയിക്കാൻ, ഏജന്റ് ID-JAG-നെ
ഒരു ബെയറർ ടോക്കണായി നേരിട്ട് സമർപ്പിക്കുന്നു. സെർവർ പ്രതീക്ഷിക്കുന്നത് ഒരു `at+jwt` അതിന്റെ
അംഗീകാര സെർവറിൽ നിന്നുള്ള ആക്സസ് ടോക്കണാണ്, അതിനാൽ അത് ഈ അഭ്യർത്ഥന നിരസിക്കുന്നു.

## 9. വിളിക്കുക `list_my_notes` ബെയറർ ടോക്കണായി ID-JAG ഉപയോഗിച്ച്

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

## ഡീകോഡ് ചെയ്ത ടോക്കണുകൾ

ഫിക്‌ചർ ആരംഭിക്കുമ്പോൾ സൃഷ്ടിക്കുന്ന താൽക്കാലിക കീ ഉപയോഗിച്ചാണ് ഓരോ ടോക്കണും ഒപ്പിട്ടിരിക്കുന്നത്.

| ടോക്കൺ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{id_token_1}}` | `jwt` | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` |
| `{{id_jag_1}}` | `oauth-id-jag+jwt` | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{id_token_1}}`

ഹെഡർ: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "jwt"}`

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

ഹെഡർ: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "oauth-id-jag+jwt"}`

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

ഹെഡർ: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->