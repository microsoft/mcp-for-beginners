# Path ပါဝင်သော issuer ရှာဖွေမှုအစီအစဉ်

> ဤသင်ခန်းစာက ရည်ညွှန်းထားသည့် စံသတ်မှတ်ချက်မှာ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

authorization server ၏ issuer သည် `https://auth.example.com/tenant1`ဖြစ်ပြီး ၎င်းသည်
မက်တာဒေတာကို တတိယ SEP-2351 တည်နေရာတွင်သာ ထုတ်ပြန်ထားသည်။ host root ရှိ အယောင်ဆောင်တစ်ခုက
မတူညီသော issuer တစ်ခုကို ဖော်ပြထားသည်။ client သည် သတ်မှတ်ထားသော အစီအစဉ်အတိုင်း တည်နေရာများကို စမ်းသပ်ပြီး
အယောင်ဆောင်ကို မည်သည့်အခါမျှ မရယူပါ။

ဤမှတ်တမ်းကို ထုတ်လုပ်ခဲ့သည့် ပရိုဂရမ်မှာ `solution/python/demo.py --write-transcripts`
ဖြစ်ပြီး ဒေသတွင်း သင်ကြားရေး fixtures များမှ ထုတ်ယူထားသည်။ ကိုယ်တိုင် တည်းဖြတ်ခြင်း မလုပ်ပါနှင့်။ စမ်းသပ်မှုတစ်ခုက ၎င်းကို ပြန်ထုတ်ပေးပြီး
နှိုင်းယှဉ်စစ်ဆေးသည်။

- request target များနှင့် form body များရှိ စာကြောင်းခွဲများသည် ပြသရန်အတွက်သာ ဖြစ်သည်။ တန်ဖိုးများကို
  decode လုပ်ပြီးသားအတိုင်း ဖော်ပြထားသည်။ wire ပေါ်တွင် ၎င်းတို့ကို percent-encode လုပ်ထားသည်။
- `{{name_n}}` placeholder များသည် JWT များနှင့် ကျပန်းတန်ဖိုးများအစား အသုံးပြုထားသည်။ decode လုပ်ပြီးသား token များကို
  အဆုံးတွင် ဖော်ပြထားသည်။
- `{{basic:client_id}}` သည် Base64 ဖြင့် ကုဒ်ပြောင်းထားသော `client_id:client_secret`
  HTTP Basic `Authorization` header အတွင်းရှိ အတွဲကို ကိုယ်စားပြုသည်။
- `X-Fixture-User` သည် fixture
  authorization server ရှိ အသုံးပြုသူ၏ browser session ကို ကိုယ်စားပြုသည်။

ဤနေရာသို့ ပြန်သွားရန် [သင်ခန်းစာ](../README.md).

## ၁။ ခေါ်ဆိုပါ `list_my_notes` token မပါဘဲ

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

## ၂။ ကာကွယ်ထားသော ရင်းမြစ်၏ မက်တာဒေတာကို ရယူပါ (RFC 9728)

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

## ၃။ authorization server မက်တာဒေတာကို ရှာဖွေပါ (SEP-2351 အစီအစဉ်)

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

## ၄။ authorization server မက်တာဒေတာကို ရှာဖွေပါ (SEP-2351 အစီအစဉ်)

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

## ၅။ authorization server မက်တာဒေတာကို ရှာဖွေပါ (SEP-2351 အစီအစဉ်)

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

## ၆။ authorization တောင်းဆိုမှု (အသုံးပြုသူသည် sign in ဝင်ပြီး သဘောတူညီချက်ပေးသည်)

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

## ၇။ authorization code ကို အသုံးပြု၍ လဲလှယ်ပါ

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

## ၈။ ခေါ်ဆိုပါ `list_my_notes` access token ဖြင့်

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

## Decode လုပ်ပြီးသား token များ

token တစ်ခုစီကို fixture စတင်ချိန်တွင် ထုတ်လုပ်ထားသော ယာယီသော့ဖြင့် လက်မှတ်ရေးထိုးထားသည်။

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