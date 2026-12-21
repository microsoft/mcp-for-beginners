# Identitas layanan: ekstensi kredensial klien OAuth

> Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dua layanan latar belakang memanggil server MCP sebagai dirinya sendiri, tanpa pengguna, menggunakan
ekstensi kredensial klien OAuth
(`io.modelcontextprotocol/oauth-client-credentials`). Subjek setiap token akses `sub`
adalah milik layanan itu sendiri `client_id`.

Transkrip ini dibuat oleh `solution/python/demo.py --write-transcripts`
dari fixture pengajaran lokal. Jangan mengeditnya secara manual: sebuah pengujian membuatnya ulang
dan membandingkannya.

- Pemenggalan baris pada target permintaan dan isi formulir hanya untuk tampilan. Nilai
  ditampilkan setelah didekode; pada saat dikirim, nilainya dikodekan dengan persen.
- `{{name_n}}` placeholder menggantikan JWT dan nilai acak. Token yang sudah didekode
  dicantumkan di bagian akhir.
- `{{basic:client_id}}` mewakili pasangan berkode Base64 `client_id:client_secret`
  dalam header HTTP Basic `Authorization` .
- `X-Fixture-User` mewakili sesi browser pengguna di
  server otorisasi fixture.

Kembali ke [pelajaran](../README.md).

Bot laporan malam mengautentikasi diri menggunakan `private_key_jwt`: JWT berumur singkat
yang ditandatanganinya sendiri.

## 1. Panggil `nightly_summary` tanpa token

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

## 2. Ambil metadata sumber daya yang dilindungi (RFC 9728)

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

## 3. Cari metadata server otorisasi (urutan SEP-2351)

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

## 4. Minta token sebagai layanan itu sendiri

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

## 5. Panggil `nightly_summary` dengan token akses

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

Pengindeks catatan mengautentikasi diri dengan rahasia klien (HTTP Basic). Kemudian ia mencoba
alat yang bertindak atas nama pengguna. Token alat itu memiliki cakupan yang tepat, tetapi tidak ada pengguna, jadi
server menolak permintaan.

## 6. Panggil `index_stats` tanpa token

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

## 7. Ambil metadata sumber daya yang dilindungi (RFC 9728)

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

## 8. Cari metadata server otorisasi (urutan SEP-2351)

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

## 9. Minta token sebagai layanan itu sendiri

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

## 10. Panggil `index_stats` dengan token akses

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

## 11. Panggil `list_my_notes` dengan token akses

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

## Token yang didekode

Setiap token ditandatangani dengan kunci sementara yang dibuat saat fixture dimulai.

| Token | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{client_assertion_1}}` | `client-authentication+jwt` | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant1` | `notes-indexer` | `https://mcp.example.com/notes` |

### `{{client_assertion_1}}`

Header: `{"alg": "ES256", "kid": "report-bot-teaching-key", "typ": "client-authentication+jwt"}`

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

Header: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

Header: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->