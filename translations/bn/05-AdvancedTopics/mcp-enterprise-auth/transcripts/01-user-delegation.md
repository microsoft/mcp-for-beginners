# ব্যবহারকারীকে অর্পিত অনুমোদন: PKCE-সহ authorization code

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Alice একটি ডেস্কটপ অ্যাপে সাইন ইন করেন, যেটি তাঁর হয়ে notes MCP server-কে কল করে।
অ্যাপটি MCP-এর মূল প্রবাহ ব্যবহার করে: protected resource metadata, authorization server
metadata, PKCE-সহ একটি authorization code, এবং একটি `resource` নির্দেশক—দুটিতেই
অনুমোদন ও টোকেন অনুরোধে।

এই ট্রান্সক্রিপ্টটি তৈরি করেছে `solution/python/demo.py --write-transcripts`
স্থানীয় teaching fixture থেকে। নিজে হাতে সম্পাদনা করবেন না: একটি পরীক্ষা এটি আবার তৈরি করে
এবং তুলনা করে।

- অনুরোধের লক্ষ্য ও ফর্ম বডির লাইনব্রেক শুধু প্রদর্শনের সুবিধার জন্য। মানগুলো
  ডিকোড করা অবস্থায় দেখানো হয়েছে; নেটওয়ার্কে এগুলো percent-encoded থাকে।
- `{{name_n}}` placeholder-গুলো JWT ও এলোমেলো মানের বিকল্প। ডিকোড করা টোকেনগুলো
  শেষে তালিকাভুক্ত করা হয়েছে।
- `{{basic:client_id}}` এর অর্থ Base64-এ এনকোড করা `client_id:client_secret`
  HTTP Basic-এ থাকা জোড়া `Authorization` হেডার।
- `X-Fixture-User` fixture-এর authorization server-এ ব্যবহারকারীর ব্রাউজার সেশনের বিকল্প হিসেবে ব্যবহৃত হয়
  ।

ফিরে যান [পাঠে](../README.md).

## ১. কল করুন `list_my_notes` টোকেন ছাড়া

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

## ২. সুরক্ষিত রিসোর্সের মেটাডেটা আনুন (RFC 9728)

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

## ৩. authorization server-এর মেটাডেটা খুঁজুন (SEP-2351-এর ক্রম)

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

## ৪. অনুমোদনের অনুরোধ (ব্যবহারকারী সাইন ইন করেন এবং সম্মতি দেন)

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

## ৫. authorization code বিনিময় করুন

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

## ৬. কল করুন `list_my_notes` access token-সহ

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

এখন ব্যবহারকারী চান `create_note`যার জন্য প্রয়োজন `notes:write`। সার্ভার
403 উত্তর দেয় `insufficient_scope`এবং ক্লায়েন্ট আবার অনুমোদনের অনুরোধ করে এই স্কোপগুলোর সমন্বিত সেট নিয়ে:
আগে চাওয়া স্কোপগুলো এবং চ্যালেঞ্জে চাওয়া স্কোপটি (SEP-2350).

## ৭. কল করুন `create_note` access token-সহ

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

## ৮. অনুমোদনের অনুরোধ (ব্যবহারকারী সাইন ইন করেন এবং সম্মতি দেন)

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

## ৯. authorization code বিনিময় করুন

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

## ১০. কল করুন `create_note` access token-সহ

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

## ডিকোড করা টোকেন

fixture চালু হলে তৈরি করা অস্থায়ী কী দিয়ে প্রতিটি টোকেনে স্বাক্ষর করা হয়।

| টোকেন | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

হেডার: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

হেডার: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->