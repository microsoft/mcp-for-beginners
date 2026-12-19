# ការបម្រុងទុកនៅពេលម៉ាស៊ីនមេការអនុញ្ញាតមិនផ្សព្វផ្សាយ ID-JAG

> មេរៀននេះផ្អែកលើ [ការបញ្ជាក់ MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ភ្នាក់ងារនេះគាំទ្រការអនុញ្ញាតដែលគ្រប់គ្រងដោយសហគ្រាស ប៉ុន្តែម៉ាស៊ីនមេការអនុញ្ញាតនេះ
មិនផ្សព្វផ្សាយវាទេ។ ផ្នែកបន្ថែមត្រូវជ្រើសរើសបើក ដូច្នេះភ្នាក់ងារត្រឡប់ទៅប្រើ
លំហូរប្រគល់សិទ្ធិអ្នកប្រើស្នូល ជាជាងទាយដោយខ្លួនឯង។

ប្រតិចារិកនេះត្រូវបានបង្កើតដោយ `solution/python/demo.py --write-transcripts`
ពីឯកសារសាកល្បងបង្រៀនក្នុងមូលដ្ឋាន។ កុំកែវាដោយដៃ៖ ការធ្វើតេស្តមួយបង្កើតវាឡើងវិញ
ហើយធ្វើការប្រៀបធៀប។

- ការបំបែកបន្ទាត់ក្នុងគោលដៅសំណើ និងតួសំណុំបែបបទ គឺសម្រាប់តែបង្ហាញប៉ុណ្ណោះ។ តម្លៃ
  ត្រូវបានបង្ហាញជាទម្រង់ឌិកូដ; នៅលើបណ្ដាញ វាត្រូវបានអ៊ិនកូដជា percent-encoding។
- `{{name_n}}` កន្លែងដាក់ជំនួស JWT និងតម្លៃចៃដន្យ។ ថូខឹនដែលបានឌិកូដ
  ត្រូវបានរាយនៅចុងបញ្ចប់។
- `{{basic:client_id}}` តំណាងឱ្យគូដែលបានអ៊ិនកូដជា Base64 `client_id:client_secret`
  គូដែលប្រើក្នុង HTTP Basic `Authorization` បឋមកថា។
- `X-Fixture-User` តំណាងឱ្យសម័យកម្មវិធីរុករករបស់អ្នកប្រើនៅម៉ាស៊ីនមេ
  ការអនុញ្ញាតក្នុង fixture។

ត្រឡប់ទៅ [មេរៀន](../README.md).

## 1. ហៅ `list_my_notes` ដោយគ្មានថូខឹន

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

## 2. ទាញយកទិន្នន័យមេតារបស់ធនធានដែលត្រូវបានការពារ (RFC 9728)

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

## 3. ស្វែងរកទិន្នន័យមេតារបស់ម៉ាស៊ីនមេការអនុញ្ញាត (លំដាប់ SEP-2351)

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
    "client_credentials"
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
  "authorization_response_iss_parameter_supported": true
}
```

ទិន្នន័យមេតាមិនរាយបញ្ជី `jwt-bearer` grant និងគ្មាន grant profile របស់ ID-JAG ទេ។ ភ្នាក់ងារ
មិនទាក់ទងទៅ IdP របស់សហគ្រាសទេ។ វាបន្តទៅកាន់លំហូរ
ប្រគល់សិទ្ធិអ្នកប្រើស្តង់ដាររបស់វា។

## 4. ហៅ `list_my_notes` ដោយគ្មានថូខឹន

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

## 5. ទាញយកទិន្នន័យមេតារបស់ធនធានដែលត្រូវបានការពារ (RFC 9728)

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

## 6. ស្វែងរកទិន្នន័យមេតារបស់ម៉ាស៊ីនមេការអនុញ្ញាត (លំដាប់ SEP-2351)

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
    "client_credentials"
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
  "authorization_response_iss_parameter_supported": true
}
```

## 7. សំណើសុំការអនុញ្ញាត (អ្នកប្រើចូលគណនី និងផ្តល់ការយល់ព្រម)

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

## 8. ប្តូរលេខកូដការអនុញ្ញាត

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

## 9. ហៅ `list_my_notes` ដោយប្រើថូខឹនចូលប្រើ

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

## ថូខឹនដែលបានឌិកូដ

ថូខឹនទាំងអស់ត្រូវបានចុះហត្ថលេខាដោយប្រើសោបណ្ដោះអាសន្ន ដែលបង្កើតឡើងនៅពេល fixture ចាប់ផ្តើម។

| ថូខឹន | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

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

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->