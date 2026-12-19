# اجازت کاری سرور ریفریش ٹوکن جاری کرنے سے انکار کرتا ہے

> یہ سبق ہدف بناتا ہے [MCP تفصیلات 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اجازت کاری سرور فہرست میں شامل کرتا ہے `offline_access` اور `refresh_token` گرانٹ،
اس لیے کلائنٹ درخواست کرتا ہے `offline_access`۔ سرور خاموشی سے صرف
`notes:read` جاری کرتا ہے اور کوئی ریفریش ٹوکن واپس نہیں کرتا۔ جب ایکسیس ٹوکن کی میعاد ختم ہو جاتی ہے تو
کلائنٹ انہی اسکوپس کے ساتھ دوبارہ اجازت حاصل کرتا ہے۔

یہ ٹرانسکرپٹ تیار کی گئی تھی `solution/python/demo.py --write-transcripts`
مقامی تدریسی فکسچرز سے۔ اسے ہاتھ سے نہ بدلیں: ایک ٹیسٹ اسے دوبارہ تیار کرتا ہے
اور موازنہ کرتا ہے۔

- درخواست کے اہداف اور فارم باڈیز میں سطری وقفے صرف دکھانے کے لیے ہیں۔ اقدار
  ڈی کوڈ شدہ دکھائی گئی ہیں؛ نیٹ ورک پر یہ percent-encoded ہوتی ہیں۔
- `{{name_n}}` پلیس ہولڈرز JWTs اور بے ترتیب اقدار کی جگہ استعمال ہوتے ہیں۔ ڈی کوڈ شدہ ٹوکن
  آخر میں درج ہیں۔
- `{{basic:client_id}}` Base64-encoded کی نمائندگی کرتا ہے `client_id:client_secret`
  جوڑا، جو HTTP Basic `Authorization` ہیڈر میں ہوتا ہے۔
- `X-Fixture-User` صارف کے براؤزر کے سیشن کی جگہ استعمال ہوتا ہے، جو فکسچر کے
  اجازت کاری سرور پر ہے۔

واپس جائیں [سبق پر](../README.md).

## 1۔ کال کریں `list_my_notes` ٹوکن کے بغیر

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

## 2۔ محفوظ وسیلے کا میٹاڈیٹا حاصل کریں (RFC 9728)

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

## 3۔ اجازت کاری سرور کا میٹاڈیٹا تلاش کریں (SEP-2351 کی ترتیب)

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

## 4۔ اجازت کاری کی درخواست (صارف سائن ان کرتا ہے اور رضامندی دیتا ہے)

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

## 5۔ اجازت کاری کوڈ کو استعمال کریں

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

## 6۔ کال کریں `list_my_notes` ایکسیس ٹوکن کے ساتھ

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

ایکسیس ٹوکن 600 سیکنڈ تک کارآمد رہتا ہے۔ فکسچر کی گھڑی 600 سیکنڈ آگے بڑھتی ہے۔
کلائنٹ کے پاس کوئی ریفریش ٹوکن نہیں ہے، اس لیے وہ بالکل انہی
اسکوپس کے ساتھ دوبارہ اجازت حاصل کرتا ہے جن کی اس نے پہلی بار درخواست کی تھی۔

## 7۔ اجازت کاری کی درخواست (صارف سائن ان کرتا ہے اور رضامندی دیتا ہے)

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

## 8۔ اجازت کاری کوڈ کو استعمال کریں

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

## 9۔ کال کریں `list_my_notes` ایکسیس ٹوکن کے ساتھ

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

## ڈی کوڈ شدہ ٹوکن

ہر ٹوکن پر اس عارضی کلید سے دستخط کیے گئے ہیں جو فکسچر شروع ہونے پر تیار ہوتی ہے۔

| ٹوکن | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

ہیڈر: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

ہیڈر: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->