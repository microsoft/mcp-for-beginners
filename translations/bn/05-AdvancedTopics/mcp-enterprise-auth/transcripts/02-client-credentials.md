# সার্ভিস পরিচয়: OAuth ক্লায়েন্ট ক্রেডেনশিয়ালস এক্সটেনশন

> এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

দুটি ব্যাকগ্রাউন্ড সার্ভিস কোনো ব্যবহারকারী ছাড়াই নিজেদের পরিচয়ে MCP সার্ভারগুলোকে কল করে, ব্যবহার করে
OAuth ক্লায়েন্ট ক্রেডেনশিয়ালস এক্সটেনশন
(`io.modelcontextprotocol/oauth-client-credentials`). প্রতিটি অ্যাক্সেস টোকেনের `sub`
হলো সার্ভিসটির নিজস্ব `client_id`.

এই ট্রান্সক্রিপ্টটি তৈরি করেছে `solution/python/demo.py --write-transcripts`
স্থানীয় প্রশিক্ষণ ফিক্সচারগুলো থেকে। হাতে এটি সম্পাদনা করবেন না: একটি পরীক্ষা এটি আবার তৈরি করে
এবং তুলনা করে।

- অনুরোধের গন্তব্য এবং ফর্ম বডিতে লাইনব্রেকগুলো শুধু প্রদর্শনের সুবিধার জন্য। মানগুলো
  ডিকোড করা অবস্থায় দেখানো হয়েছে; ওয়্যারে এগুলো percent-encoded থাকে।
- `{{name_n}}` প্লেসহোল্ডারগুলো JWT এবং এলোমেলো মানের জায়গায় বসানো হয়েছে। ডিকোড করা টোকেনগুলো
  শেষে তালিকাভুক্ত করা হয়েছে।
- `{{basic:client_id}}` এর অর্থ Base64-encoded `client_id:client_secret`
  জোড়া, যা HTTP Basic `Authorization` হেডারে থাকে।
- `X-Fixture-User` ফিকচারের অনুমোদন সার্ভারে ব্যবহারকারীর ব্রাউজার সেশনের জায়গায় ব্যবহৃত হয়
  ।

ফিরে যান [পাঠে](../README.md).

নাইটলি রিপোর্ট বটটি প্রমাণীকরণ করে `private_key_jwt`: একটি স্বল্পমেয়াদি JWT
যেটি এটি নিজেই সাইন করে।

## ১. কল করুন `nightly_summary` টোকেন ছাড়া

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

## সুরক্ষিত রিসোর্সের মেটাডেটা সংগ্রহ করুন (RFC 9728)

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

## অনুমোদন সার্ভারের মেটাডেটা খুঁজুন (SEP-2351 ক্রম)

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

## সার্ভিসটির নিজের পরিচয়ে একটি টোকেনের অনুরোধ করুন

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

## ৫. কল করুন `nightly_summary` অ্যাক্সেস টোকেনসহ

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

নোটস ইনডেক্সারটি একটি ক্লায়েন্ট সিক্রেট দিয়ে প্রমাণীকরণ করে (HTTP Basic). এরপর এটি চেষ্টা করে
এমন একটি টুল, যা কোনো ব্যবহারকারীর হয়ে কাজ করে। এর টোকেনের সঠিক স্কোপ আছে, কিন্তু কোনো ব্যবহারকারী নেই, তাই
সার্ভারটি প্রত্যাখ্যান করে।

## ৬. কল করুন `index_stats` টোকেন ছাড়া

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

## সুরক্ষিত রিসোর্সের মেটাডেটা সংগ্রহ করুন (RFC 9728)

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

## অনুমোদন সার্ভারের মেটাডেটা খুঁজুন (SEP-2351 ক্রম)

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

## সার্ভিসটির নিজের পরিচয়ে একটি টোকেনের অনুরোধ করুন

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

## ১০. কল করুন `index_stats` অ্যাক্সেস টোকেনসহ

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

## ১১. কল করুন `list_my_notes` অ্যাক্সেস টোকেনসহ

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

## ডিকোড করা টোকেন

ফিকচারটি চালু হলে তৈরি করা অস্থায়ী কী দিয়ে প্রতিটি টোকেন সাইন করা হয়।

| টোকেন | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{client_assertion_1}}` | `client-authentication+jwt` | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `notes-indexer` | `https://mcp.example.com/notes` |

### `{{client_assertion_1}}`

হেডার: `{"alg": "ES256", "kid": "report-bot-teaching-key", "typ": "client-authentication+jwt"}`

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

হেডার: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

হেডার: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->