# അംഗീകാര സെർവർ പുതുക്കൽ ടോക്കൺ നൽകാൻ വിസമ്മതിക്കുന്നു

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

അംഗീകാര സെർവർ പട്ടികപ്പെടുത്തുന്നത് `offline_access` യും `refresh_token` ഗ്രാന്റും,
അതിനാൽ ക്ലയന്റ് ആവശ്യപ്പെടുന്നത് `offline_access`. സെർവർ നിശ്ശബ്ദമായി അനുവദിക്കുന്നത്
`notes:read` മാത്രമാണ്; പുതുക്കൽ ടോക്കൺ തിരികെ നൽകുന്നില്ല. ആക്‌സസ് ടോക്കൺ കാലഹരണപ്പെടുമ്പോൾ,
അതേ സ്കോപ്പുകൾ ഉപയോഗിച്ച് ക്ലയന്റ് വീണ്ടും അംഗീകാരം നേടുന്നു.

ഈ സംഭാഷണരേഖ സൃഷ്ടിച്ചത് `solution/python/demo.py --write-transcripts`
പ്രാദേശിക പഠന ഫിക്‌ചറുകളിൽ നിന്നാണ്. ഇത് കൈകൊണ്ട് തിരുത്തരുത്: ഒരു പരിശോധന ഇത് വീണ്ടും സൃഷ്ടിച്ച്
താരതമ്യം ചെയ്യുന്നു.

- അഭ്യർത്ഥന ലക്ഷ്യങ്ങളിലെയും ഫോം ബോഡികളിലെയും വരിമുറികൾ പ്രദർശനത്തിനായി മാത്രമുള്ളതാണ്. മൂല്യങ്ങൾ
  ഡീകോഡ് ചെയ്ത രൂപത്തിലാണ് കാണിച്ചിരിക്കുന്നത്; നെറ്റ്‌വർക്കിലൂടെ അയയ്ക്കുമ്പോൾ അവ പെർസെന്റ്-എൻകോഡ് ചെയ്തിരിക്കും.
- `{{name_n}}` പ്ലേസ്‌ഹോൾഡറുകൾ JWT-കളെയും ക്രമരഹിത മൂല്യങ്ങളെയും മാറ്റിസ്ഥാപിക്കുന്നു. ഡീകോഡ് ചെയ്ത ടോക്കണുകൾ
  അവസാനത്തിൽ പട്ടികപ്പെടുത്തിയിരിക്കുന്നു.
- `{{basic:client_id}}` HTTP Basic `client_id:client_secret`
  ഹെഡറിലെ `Authorization` ജോഡിയെയാണ് സൂചിപ്പിക്കുന്നത്.
- `X-Fixture-User` ഫിക്‌ചർ അംഗീകാര സെർവറിലെ ഉപയോക്താവിന്റെ ബ്രൗസർ സെഷനെയാണ് സൂചിപ്പിക്കുന്നത്
  .

മടങ്ങുക: [പാഠത്തിലേക്ക്](../README.md).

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

## 2. സംരക്ഷിത റിസോഴ്‌സ് മെറ്റാഡാറ്റ ലഭ്യമാക്കുക (RFC 9728)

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

## 3. അംഗീകാര സെർവർ മെറ്റാഡാറ്റ കണ്ടെത്തുക (SEP-2351 ക്രമം)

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

## 4. അംഗീകാര അഭ്യർത്ഥന (ഉപയോക്താവ് സൈൻ ഇൻ ചെയ്ത് സമ്മതം നൽകുന്നു)

```http
GET /tenant1/authorize?response_type=code
    &client_id=notes-desktop
    &redirect_uri=https://client.example.com/callback
    &scope=notes:read offline_access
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

## 5. അംഗീകാര കോഡ് വീണ്ടെടുക്കുക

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

## 6. വിളിക്കുക `list_my_notes` ആക്‌സസ് ടോക്കൺ ഉപയോഗിച്ച്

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

ആക്‌സസ് ടോക്കണിന്റെ കാലാവധി 600 സെക്കൻഡാണ്. ഫിക്‌ചറിന്റെ ക്ലോക്ക് 600 സെക്കൻഡ് മുന്നോട്ടു നീങ്ങുന്നു.
ക്ലയന്റിന്റെ കൈവശം പുതുക്കൽ ടോക്കൺ ഇല്ലാത്തതിനാൽ, അത് വീണ്ടും അംഗീകാരം നേടുന്നു; അതിനായി കൃത്യമായി
ആദ്യ തവണ ആവശ്യപ്പെട്ട അതേ സ്കോപ്പുകൾ തന്നെ ഉപയോഗിക്കുന്നു.

## 7. അംഗീകാര അഭ്യർത്ഥന (ഉപയോക്താവ് സൈൻ ഇൻ ചെയ്ത് സമ്മതം നൽകുന്നു)

```http
GET /tenant1/authorize?response_type=code
    &client_id=notes-desktop
    &redirect_uri=https://client.example.com/callback
    &scope=notes:read offline_access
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

## 8. അംഗീകാര കോഡ് വീണ്ടെടുക്കുക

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
  "scope": "notes:read"
}
```

## 9. വിളിക്കുക `list_my_notes` ആക്‌സസ് ടോക്കൺ ഉപയോഗിച്ച്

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

ഫിക്‌ചർ ആരംഭിക്കുമ്പോൾ സൃഷ്ടിക്കുന്ന താൽക്കാലിക കീ ഉപയോഗിച്ചാണ് ഓരോ ടോക്കണും ഒപ്പിടുന്നത്.

| ടോക്കൺ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

ഹെഡർ: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

ഹെഡർ: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

```json
{
  "iss": "https://auth.example.com/tenant1",
  "sub": "00u-alice",
  "aud": "https://mcp.example.com/notes",
  "client_id": "notes-desktop",
  "scope": "notes:read",
  "iat": 1800000600,
  "exp": 1800001200,
  "jti": "at-4"
}
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->