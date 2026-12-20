# လုပ်ငန်းအဖွဲ့အစည်းက စီမံခန့်ခွဲသော ခွင့်ပြုချက်ပေးခြင်း: ID-JAG ဖလှယ်မှု

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

AI agent တစ်ခုသည် browser သို့ ပြန်လည်လမ်းညွှန်ခြင်းမရှိဘဲ Alice ကိုယ်စား လုပ်ဆောင်သည်။ လုပ်ငန်းအဖွဲ့အစည်း၏ IdP သည်
Alice ၏ ID token ကို MCP ခွင့်ပြုချက်ပေးသည့်
server အတွက် audience သတ်မှတ်ထားသော ID-JAG အဖြစ် ဖလှယ်ပေးသည်။ ထို server က ၎င်းကို စစ်ဆေးပြီး audience သတ်မှတ်ထားသော access token တစ်ခုကို
MCP server အတွက် ထုတ်ပေးသည်။ Token သုံးခု၊ audience သုံးခု။

ဤလုပ်ဆောင်မှုမှတ်တမ်းကို `solution/python/demo.py --write-transcripts`
ဒေသတွင်း သင်ကြားရေး fixture များမှ ထုတ်လုပ်ထားသည်။ ကိုယ်တိုင် မပြင်ဆင်ပါနှင့်၊ စမ်းသပ်မှုတစ်ခုက ၎င်းကို ပြန်လည်ထုတ်လုပ်ပြီး
နှိုင်းယှဉ်စစ်ဆေးသည်။

- request target များနှင့် form body များတွင် ပြသထားသော စာကြောင်းခွဲမှုများသည် ဖတ်ရှုရန်အတွက်သာ ဖြစ်သည်။ တန်ဖိုးများကို
  decode လုပ်ထားသည့်အတိုင်း ပြထားပြီး၊ ပို့ဆောင်ရာတွင် percent-encode လုပ်ထားသည်။
- `{{name_n}}` နေရာယူစာသားများသည် JWT များနှင့် ကျပန်းတန်ဖိုးများကို အစားထိုးထားသည်။ Decode လုပ်ထားသော token များကို
  အဆုံးတွင် ဖော်ပြထားသည်။
- `{{basic:client_id}}` အောက်ပါတို့ကို Base64 ဖြင့် encode လုပ်ထားသော `client_id:client_secret`
  HTTP Basic `Authorization` header ရှိ အတွဲအဖြစ် ကိုယ်စားပြုသည်။
- `X-Fixture-User` fixture ၏
  ခွင့်ပြုချက်ပေးသည့် server ပေါ်ရှိ အသုံးပြုသူ၏ browser session ကို ကိုယ်စားပြုသည်။

သင်ခန်းစာသို့ [ပြန်သွားရန်](../README.md).

## 1. ခေါ်ဆိုရန် `list_my_notes` token မပါဘဲ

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

## 2. ကာကွယ်ထားသော resource ၏ metadata ကို ရယူရန် (RFC 9728)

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

## 3. ခွင့်ပြုချက်ပေးသည့် server ၏ metadata ကို ရှာဖွေရန် (SEP-2351 အစဉ်အတိုင်း)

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

## 4. လုပ်ငန်းအဖွဲ့အစည်း၏ IdP metadata ကို ရှာဖွေရန်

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

## 5. လုပ်ငန်းအဖွဲ့အစည်း၏ IdP metadata ကို ရှာဖွေရန်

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

## 6. လုပ်ငန်းအဖွဲ့အစည်း၏ IdP တွင် ID token ကို ID-JAG အဖြစ် ဖလှယ်ရန် (RFC 8693)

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

## 7. MCP ခွင့်ပြုချက်ပေးသည့် server တွင် ID-JAG ကို လဲလှယ်အသုံးပြုရန် (RFC 7523)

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

## 8. ခေါ်ဆိုရန် `list_my_notes` access token ဖြင့်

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

MCP server သည် ID-JAG ကို မည်သည့်အခါမျှ လက်မခံကြောင်း သက်သေပြရန်အတွက် agent သည် ID-JAG
ကိုယ်တိုင်ကို bearer token အဖြစ် တင်ပြသည်။ Server သည် ၎င်း၏ `at+jwt` ခွင့်ပြုချက်ပေးသည့် server ထံမှ ရရှိသော access token ကို မျှော်လင့်ထားသောကြောင့်၊
ခေါ်ဆိုမှုကို ပယ်ချသည်။

## 9. ခေါ်ဆိုရန် `list_my_notes` ID-JAG ကို bearer token အဖြစ် အသုံးပြုပြီး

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

## Decode လုပ်ထားသော token များ

Token တစ်ခုစီကို fixture စတင်ချိန်တွင် ထုတ်လုပ်ထားသော ယာယီသော့ဖြင့် လက်မှတ်ရေးထိုးထားသည်။

| Token | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{id_token_1}}` | `jwt` | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` |
| `{{id_jag_1}}` | `oauth-id-jag+jwt` | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{id_token_1}}`

Header: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "jwt"}`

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

Header: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "oauth-id-jag+jwt"}`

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

Header: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->