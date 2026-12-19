# ការផ្ទេរសិទ្ធិដោយអ្នកប្រើ៖ កូដអនុញ្ញាតជាមួយ PKCE

> មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Alice ចូលគណនីក្នុងកម្មវិធីលើកុំព្យូទ័រ ដែលហៅ MCP server សម្រាប់កំណត់ចំណាំជំនួសនាង។
កម្មវិធីប្រើលំហូរស្នូលរបស់ MCP៖ ទិន្នន័យមេតារបស់ធនធានដែលបានការពារ ទិន្នន័យមេតារបស់ម៉ាស៊ីនមេអនុញ្ញាត កូដអនុញ្ញាតជាមួយ PKCE និង
សូចនាករ `resource` នៅក្នុងទាំងសំណើអនុញ្ញាត
និងសំណើថូខឹន។

កំណត់ត្រាប្រតិបត្តិនេះត្រូវបានបង្កើតដោយ `solution/python/demo.py --write-transcripts`
ពីឯកសារសាកល្បងបង្រៀនក្នុងមូលដ្ឋាន។ កុំកែវាដោយដៃ៖ ការសាកល្បងមួយនឹងបង្កើតវាឡើងវិញ
ហើយប្រៀបធៀប។

- ការបំបែកបន្ទាត់ក្នុងគោលដៅសំណើ និងតួសំណើទម្រង់បែបបទ គឺសម្រាប់តែការបង្ហាញប៉ុណ្ណោះ។ តម្លៃ
  ត្រូវបានបង្ហាញក្រោយឌិកូដ; នៅពេលបញ្ជូន វាត្រូវបានអ៊ិនកូដជា percent។
- `{{name_n}}` តម្លៃជំនួសត្រូវបានប្រើជំនួស JWT និងតម្លៃចៃដន្យ។ ថូខឹនដែលបានឌិកូដ
  ត្រូវបានរាយនៅខាងចុង។
- `{{basic:client_id}}` តំណាងឱ្យគូដែលបានអ៊ិនកូដជា Base64 `client_id:client_secret`
  នៅក្នុងបឋមកថា HTTP Basic `Authorization` ។
- `X-Fixture-User` ជំនួសវគ្គប្រើកម្មវិធីរុករករបស់អ្នកប្រើនៅឯ
  ម៉ាស៊ីនមេអនុញ្ញាតសម្រាប់ឯកសារសាកល្បង។

ត្រឡប់ទៅ [មេរៀន](../README.md).

## ១. ហៅ `list_my_notes` ដោយគ្មានថូខឹន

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

## ២. ទាញយកទិន្នន័យមេតារបស់ធនធានដែលបានការពារ (RFC 9728)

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

## ៣. ស្វែងរកទិន្នន័យមេតារបស់ម៉ាស៊ីនមេអនុញ្ញាត (លំដាប់ SEP-2351)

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

## ៤. សំណើអនុញ្ញាត (អ្នកប្រើចូលគណនី និងផ្តល់ការយល់ព្រម)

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

## ៥. ប្តូរកូដអនុញ្ញាត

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

## ៦. ហៅ `list_my_notes` ជាមួយថូខឹនចូលប្រើ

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

ឥឡូវនេះ អ្នកប្រើស្នើសុំ `create_note`ដែលត្រូវការ `notes:write`។ ម៉ាស៊ីនមេ
ឆ្លើយតប 403 `insufficient_scope`ហើយកម្មវិធីអនុញ្ញាតម្តងទៀត ដោយប្រើសំណុំនៃវិសាលភាពរួម
រវាងវិសាលភាពដែលវាបានស្នើពីមុន និងវិសាលភាពដែលត្រូវបានទាមទារ (SEP-2350).

## ៧. ហៅ `create_note` ជាមួយថូខឹនចូលប្រើ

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

## ៨. សំណើអនុញ្ញាត (អ្នកប្រើចូលគណនី និងផ្តល់ការយល់ព្រម)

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

## ៩. ប្តូរកូដអនុញ្ញាត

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

## ១០. ហៅ `create_note` ជាមួយថូខឹនចូលប្រើ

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

## ថូខឹនដែលបានឌិកូដ

ថូខឹននីមួយៗត្រូវបានចុះហត្ថលេខាដោយប្រើសោបណ្ដោះអាសន្ន ដែលបង្កើតនៅពេលឯកសារសាកល្បងចាប់ផ្តើម។

| ថូខឹន | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

បឋមកថា៖ `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

បឋមកថា៖ `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->