# ခွင့်ပြုချက်ဆာဗာက ID-JAG ကို မကြေညာသည့်အခါ အစားထိုးအသုံးပြုမှု

> ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

အေးဂျင့်သည် Enterprise-Managed Authorization ကို ပံ့ပိုးသော်လည်း ဤခွင့်ပြုချက်
ဆာဗာက ၎င်းကို မကြေညာထားပါ။ Extension များကို ရွေးချယ်အသုံးပြုရသောကြောင့် အေးဂျင့်သည်
ခန့်မှန်းမည့်အစား အဓိကအသုံးပြုသူကိုယ်စားခွင့်ပြုချက် လုပ်ဆောင်စဉ်သို့ ပြန်လည်ပြောင်းလဲအသုံးပြုသည်။

ဤမှတ်တမ်းကို `solution/python/demo.py --write-transcripts`
မှ ဒေသတွင်းသင်ကြားရေး fixture များဖြင့် ဖန်တီးထားသည်။ ကိုယ်တိုင်မပြင်ဆင်ပါနှင့်၊ စမ်းသပ်မှုတစ်ခုက ၎င်းကို ပြန်လည်ဖန်တီးပြီး
နှိုင်းယှဉ်စစ်ဆေးမည်ဖြစ်သည်။

- တောင်းဆိုမှု target များနှင့် form body များရှိ စာကြောင်းခွဲထားမှုများသည် ပြသရန်အတွက်သာ ဖြစ်သည်။ တန်ဖိုးများကို
  ပြန်ဖော်ထားသည့်အတိုင်း ပြထားပြီး၊ ပို့ဆောင်ရာတွင် ရာခိုင်နှုန်းကုဒ်ဖြင့် ကုဒ်ပြောင်းထားသည်။
- `{{name_n}}` နေရာယူတန်ဖိုးများသည် JWT များနှင့် ကျပန်းတန်ဖိုးများကို အစားထိုးထားသည်။ ပြန်ဖော်ထားသော token များကို
  အဆုံးတွင် ဖော်ပြထားသည်။
- `{{basic:client_id}}` သည် Base64 ကုဒ်ပြောင်းထားသော `client_id:client_secret`
  HTTP Basic header ထဲရှိ `Authorization` အတွဲကို ကိုယ်စားပြုသည်။
- `X-Fixture-User` သည် fixture ၏ ခွင့်ပြုချက်
  ဆာဗာတွင် အသုံးပြုသူ၏ browser session ကို ကိုယ်စားပြုသည်။

သို့ ပြန်သွားရန် [သင်ခန်းစာ](../README.md).

## ၁။ ခေါ်ဆိုရန် `list_my_notes` တိုကင်မပါဘဲ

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

## ၂။ ကာကွယ်ထားသော ရင်းမြစ်၏ metadata ကို ရယူရန် (RFC 9728)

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

## ၃။ ခွင့်ပြုချက်ဆာဗာ၏ metadata ကို ရှာဖွေရန် (SEP-2351 အစီအစဉ်)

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

metadata တွင် မည်သည့် `jwt-bearer` grant နှင့် ID-JAG grant profile မျှ မပါဝင်ပါ။ အေးဂျင့်သည်
လုပ်ငန်းအဖွဲ့အစည်း၏ IdP ကို ဆက်သွယ်ခြင်းမပြုပါ။ ၎င်းသည် ၎င်း၏ ပုံမှန်
အသုံးပြုသူကိုယ်စားခွင့်ပြုချက် လုပ်ဆောင်စဉ်သို့ လွှဲပြောင်းပေးသည်။

## ၄။ ခေါ်ဆိုရန် `list_my_notes` တိုကင်မပါဘဲ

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

## ၅။ ကာကွယ်ထားသော ရင်းမြစ်၏ metadata ကို ရယူရန် (RFC 9728)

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

## ၆။ ခွင့်ပြုချက်ဆာဗာ၏ metadata ကို ရှာဖွေရန် (SEP-2351 အစီအစဉ်)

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

## ၇။ ခွင့်ပြုချက်တောင်းဆိုမှု (အသုံးပြုသူက ဝင်ရောက်ပြီး သဘောတူညီသည်)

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

## ၈။ ခွင့်ပြုချက်ကုဒ်ကို ထုတ်ယူအသုံးပြုရန်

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

## ၉။ ခေါ်ဆိုရန် `list_my_notes` access token ဖြင့်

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

## ပြန်ဖော်ထားသော token များ

token တိုင်းကို fixture စတင်ချိန်တွင် ဖန်တီးထားသော ယာယီသော့ဖြင့် လက်မှတ်ရေးထိုးထားသည်။

| Token | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

Header: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->