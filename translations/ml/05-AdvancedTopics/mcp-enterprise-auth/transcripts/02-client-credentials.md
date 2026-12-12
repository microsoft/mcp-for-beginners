# സേവന ഐഡന്റിറ്റി: OAuth ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് എക്സ്റ്റൻഷൻ

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

രണ്ട് പശ്ചാത്തല സേവനങ്ങൾ, ഉപയോക്താവില്ലാതെ, സ്വയം എന്ന നിലയിൽ MCP സെർവറുകളെ വിളിക്കുന്നത്
OAuth ക്ലയന്റ് ക്രെഡൻഷ്യൽസ് എക്സ്റ്റൻഷൻ
(`io.modelcontextprotocol/oauth-client-credentials`). ഓരോ ആക്സസ് ടോക്കണിലെയും `sub`
സേവനത്തിന്റേതായതാണ് `client_id`.

ഈ ട്രാൻസ്ക്രിപ്റ്റ് സൃഷ്ടിച്ചത് `solution/python/demo.py --write-transcripts`
പ്രാദേശിക അധ്യാപന ഫിക്‌ചറുകളിൽ നിന്ന്. ഇത് കൈകൊണ്ട് തിരുത്തരുത്: ഒരു ടെസ്റ്റ് ഇത് വീണ്ടും സൃഷ്ടിച്ച്
താരതമ്യം ചെയ്യുന്നു.

- അഭ്യർത്ഥന ലക്ഷ്യങ്ങളിലെയും ഫോം ബോഡികളിലെയും വരിമുറിവുകൾ പ്രദർശനത്തിനായി മാത്രമുള്ളതാണ്. മൂല്യങ്ങൾ
  ഡീകോഡ് ചെയ്ത നിലയിലാണ് കാണിച്ചിരിക്കുന്നത്; നെറ്റ്‌വർക്കിലൂടെ അയയ്ക്കുമ്പോൾ അവ percent-encoded ആയിരിക്കും.
- `{{name_n}}` പ്ലേസ്‌ഹോൾഡറുകൾ JWT-കൾക്കും റാൻഡം മൂല്യങ്ങൾക്കും പകരമാണ്. ഡീകോഡ് ചെയ്ത ടോക്കണുകൾ
  അവസാനത്തിൽ നൽകിയിരിക്കുന്നു.
- `{{basic:client_id}}` Base64-എൻകോഡ് ചെയ്ത `client_id:client_secret`
  ജോഡിയെ ഒരു HTTP Basic `Authorization` ഹെഡറിൽ പ്രതിനിധീകരിക്കുന്നു.
- `X-Fixture-User` ഫിക്‌ചറിലെ ഓതറൈസേഷൻ സെർവറിലുള്ള ഉപയോക്താവിന്റെ ബ്രൗസർ സെഷനെ പ്രതിനിധീകരിക്കുന്നു
  സെർവർ.

തിരികെ പോകുക [പാഠത്തിലേക്ക്](../README.md).

രാത്രികാല റിപ്പോർട്ട് ബോട്ട് പ്രാമാണീകരിക്കുന്നത് `private_key_jwt`: അത് സ്വയം ഒപ്പിട്ട ഹ്രസ്വകാല JWT
ഉപയോഗിച്ചാണ്.

## 1. വിളിക്കുക `nightly_summary` ടോക്കണില്ലാതെ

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

## 2. സംരക്ഷിത റിസോഴ്‌സിന്റെ മെറ്റാഡാറ്റ നേടുക (RFC 9728)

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

## 3. ഓതറൈസേഷൻ സെർവറിന്റെ മെറ്റാഡാറ്റ അന്വേഷിക്കുക (SEP-2351 ക്രമത്തിൽ)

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

## 4. സേവനം എന്ന നിലയിൽ തന്നെ ഒരു ടോക്കൺ അഭ്യർത്ഥിക്കുക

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

## 5. വിളിക്കുക `nightly_summary` ആക്സസ് ടോക്കണോടെ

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

നോട്ട്സ് ഇൻഡക്സർ ക്ലയന്റ് സീക്രട്ട് ഉപയോഗിച്ച് പ്രാമാണീകരിക്കുന്നു (HTTP Basic). തുടർന്ന് അത് ശ്രമിക്കുന്നത്
ഉപയോക്താവിന് വേണ്ടി പ്രവർത്തിക്കുന്ന ഒരു ടൂളാണ്. അതിന്റെ ടോക്കണിന് ശരിയായ സ്കോപ്പുണ്ട്, പക്ഷേ ഉപയോക്താവില്ല; അതിനാൽ
സെർവർ നിരസിക്കുന്നു.

## 6. വിളിക്കുക `index_stats` ടോക്കണില്ലാതെ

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

## 7. സംരക്ഷിത റിസോഴ്‌സിന്റെ മെറ്റാഡാറ്റ നേടുക (RFC 9728)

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

## 8. ഓതറൈസേഷൻ സെർവറിന്റെ മെറ്റാഡാറ്റ അന്വേഷിക്കുക (SEP-2351 ക്രമത്തിൽ)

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

## 9. സേവനം എന്ന നിലയിൽ തന്നെ ഒരു ടോക്കൺ അഭ്യർത്ഥിക്കുക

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

## 10. വിളിക്കുക `index_stats` ആക്സസ് ടോക്കണോടെ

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

## 11. വിളിക്കുക `list_my_notes` ആക്സസ് ടോക്കണോടെ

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

## ഡീകോഡ് ചെയ്ത ടോക്കണുകൾ

ഫിക്‌ചർ ആരംഭിക്കുമ്പോൾ സൃഷ്ടിക്കുന്ന താൽക്കാലിക കീ ഉപയോഗിച്ചാണ് ഓരോ ടോക്കണും ഒപ്പിടുന്നത്.

| ടോക്കൺ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{client_assertion_1}}` | `client-authentication+jwt` | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `notes-indexer` | `https://mcp.example.com/notes` |

### `{{client_assertion_1}}`

ഹെഡർ: `{"alg": "ES256", "kid": "report-bot-teaching-key", "typ": "client-authentication+jwt"}`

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

ഹെഡർ: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

ഹെഡർ: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->