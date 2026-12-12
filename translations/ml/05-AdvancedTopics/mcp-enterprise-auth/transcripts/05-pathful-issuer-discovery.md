# Pathful ഇഷ്യൂവർ കണ്ടെത്തൽ ക്രമം

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഓതറൈസേഷൻ സെർവറിന്റെ ഇഷ്യൂവർ `https://auth.example.com/tenant1`ആണ്, കൂടാതെ അത്
മൂന്നാമത്തെ SEP-2351 സ്ഥാനത്ത് മാത്രമാണ് മെറ്റാഡാറ്റ പ്രസിദ്ധീകരിക്കുന്നത്. ഹോസ്റ്റ് റൂട്ടിലെ ഒരു വ്യാജ എൻട്രി
മറ്റൊരു ഇഷ്യൂവറിനെ സൂചിപ്പിക്കുന്നു. ക്ലയന്റ് ആവശ്യമായ ക്രമത്തിൽ സ്ഥാനങ്ങൾ പരിശോധിക്കുന്നു
വ്യാജ എൻട്രി ഒരിക്കലും ലഭ്യമാക്കുന്നില്ല.

ഈ ട്രാൻസ്ക്രിപ്റ്റ് സൃഷ്ടിച്ചത് `solution/python/demo.py --write-transcripts`
പ്രാദേശിക പഠന ഫിക്‌ചറുകളിൽ നിന്നാണ്. ഇത് കൈകൊണ്ട് തിരുത്തരുത്: ഒരു ടെസ്റ്റ് ഇത് വീണ്ടും സൃഷ്ടിച്ച്
താരതമ്യം ചെയ്യുന്നു.

- അഭ്യർത്ഥനാ ലക്ഷ്യങ്ങളിലെയും ഫോം ബോഡികളിലെയും വരിമുറികൾ പ്രദർശനത്തിനായി മാത്രമാണ്. മൂല്യങ്ങൾ
  ഡീകോഡ് ചെയ്ത രൂപത്തിലാണ് കാണിച്ചിരിക്കുന്നത്; വയറിൽ അവ പെർസെന്റ്-എൻകോഡ് ചെയ്തിരിക്കും.
- `{{name_n}}` പ്ലെയ്‌സ്‌ഹോൾഡറുകൾ JWT-കളെയും യാദൃച്ഛിക മൂല്യങ്ങളെയും മാറ്റിസ്ഥാപിക്കുന്നു. ഡീകോഡ് ചെയ്ത ടോക്കണുകൾ
  അവസാനത്തിൽ പട്ടികപ്പെടുത്തിയിരിക്കുന്നു.
- `{{basic:client_id}}` Base64-എൻകോഡ് ചെയ്ത `client_id:client_secret`
  HTTP Basic-ലെ ജോഡിയെയാണ് സൂചിപ്പിക്കുന്നത് `Authorization` ഹെഡറിൽ.
- `X-Fixture-User` ഫിക്‌ചർ
  ഓതറൈസേഷൻ സെർവറിലെ ഉപയോക്താവിന്റെ ബ്രൗസർ സെഷനെ സൂചിപ്പിക്കുന്നു.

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
      "io.modelcontextprotocol/clientCapabilities": {}
    }
  }
}
```

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer scope="notes:read", resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource/notes"
```

## സംരക്ഷിത റിസോഴ്‌സ് മെറ്റാഡാറ്റ ലഭ്യമാക്കുക (RFC 9728)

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

## ഓതറൈസേഷൻ സെർവർ മെറ്റാഡാറ്റ കണ്ടെത്തുക (SEP-2351 ക്രമം)

```http
GET /.well-known/oauth-authorization-server/tenant1 HTTP/1.1
Host: auth.example.com
```

```http
HTTP/1.1 404 Not Found
Content-Type: application/json

{
  "error": "not_found"
}
```

## ഓതറൈസേഷൻ സെർവർ മെറ്റാഡാറ്റ കണ്ടെത്തുക (SEP-2351 ക്രമം)

```http
GET /.well-known/openid-configuration/tenant1 HTTP/1.1
Host: auth.example.com
```

```http
HTTP/1.1 404 Not Found
Content-Type: application/json

{
  "error": "not_found"
}
```

## ഓതറൈസേഷൻ സെർവർ മെറ്റാഡാറ്റ കണ്ടെത്തുക (SEP-2351 ക്രമം)

```http
GET /tenant1/.well-known/openid-configuration HTTP/1.1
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

## 6. ഓതറൈസേഷൻ അഭ്യർത്ഥന (ഉപയോക്താവ് സൈൻ ഇൻ ചെയ്ത് സമ്മതം നൽകുന്നു)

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

## 7. ഓതറൈസേഷൻ കോഡ് കൈമാറി ടോക്കൺ നേടുക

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

## 8. വിളിക്കുക `list_my_notes` ആക്‌സസ് ടോക്കൺ ഉപയോഗിച്ച്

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

## ഡീകോഡ് ചെയ്ത ടോക്കണുകൾ

ഫിക്‌ചർ ആരംഭിക്കുമ്പോൾ സൃഷ്ടിക്കുന്ന താൽക്കാലിക കീ ഉപയോഗിച്ചാണ് ഓരോ ടോക്കണും ഒപ്പിട്ടിരിക്കുന്നത്.

| ടോക്കൺ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

തലക്കെട്ട്: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->