# Hizmet kimliği: OAuth istemci kimlik bilgileri uzantısı

> Bu ders şu sürümü hedefler: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

İki arka plan hizmeti, kullanıcı olmadan, kendileri olarak MCP sunucularını
OAuth istemci kimlik bilgileri uzantısını kullanarak çağırır
(`io.modelcontextprotocol/oauth-client-credentials`). Her erişim belirtecinin `sub`
değeri hizmetin kendi `client_id`.

Bu döküm, şu kaynak tarafından oluşturuldu: `solution/python/demo.py --write-transcripts`
yerel öğretim fixture'larından. Elle düzenlemeyin: bir test bunu yeniden oluşturur
ve karşılaştırır.

- İstek hedeflerindeki ve form gövdelerindeki satır sonları yalnızca görüntüleme amaçlıdır. Değerler
  çözülmüş hâliyle gösterilir; aktarım sırasında yüzde kodlamalıdır.
- `{{name_n}}` yer tutucular JWT'lerin ve rastgele değerlerin yerini alır. Çözümlenmiş belirteçler
  sonda listelenmiştir.
- `{{basic:client_id}}` Base64 kodlamalı `client_id:client_secret`
  bir HTTP Basic başlığındaki `Authorization` çiftini temsil eder.
- `X-Fixture-User` fixture'ın yetkilendirme sunucusundaki kullanıcının tarayıcı oturumunu temsil eder
  yetkilendirme sunucusu.

Derse [geri dön](../README.md).

Gece raporu botu şu yöntemle kimlik doğrular `private_key_jwt`: kısa ömürlü bir JWT
kendisi imzalar.

## 1. Çağır `nightly_summary` belirteç olmadan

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

## 2. Korumalı kaynak meta verilerini getir (RFC 9728)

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

## 3. Yetkilendirme sunucusu meta verilerini ara (SEP-2351 sırası)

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

## 4. Hizmetin kendisi olarak belirteç iste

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

## 5. Çağır `nightly_summary` erişim belirteciyle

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

Not dizinleyicisi, istemci sırrıyla kimlik doğrular (HTTP Basic). Ardından şunu dener:
kullanıcı adına işlem yapan bir araç. Belirteci doğru kapsama sahip, ancak kullanıcı yok; bu yüzden
sunucu isteği reddeder.

## 6. Çağır `index_stats` belirteç olmadan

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

## 7. Korumalı kaynak meta verilerini getir (RFC 9728)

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

## 8. Yetkilendirme sunucusu meta verilerini ara (SEP-2351 sırası)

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

## 9. Hizmetin kendisi olarak belirteç iste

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

## 10. Çağır `index_stats` erişim belirteciyle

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

## 11. Çağır `list_my_notes` erişim belirteciyle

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

## Çözümlenmiş belirteçler

Her belirteç, fixture başlatıldığında oluşturulan geçici bir anahtarla imzalanır.

| Belirteç | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{client_assertion_1}}` | `client-authentication+jwt` | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `notes-indexer` | `https://mcp.example.com/notes` |

### `{{client_assertion_1}}`

Üstbilgi: `{"alg": "ES256", "kid": "report-bot-teaching-key", "typ": "client-authentication+jwt"}`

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

Üstbilgi: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

Üstbilgi: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->