# ทางเลือกสำรองเมื่อเซิร์ฟเวอร์การให้สิทธิ์ไม่ได้ประกาศรองรับ ID-JAG

> บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

เอเจนต์รองรับการให้สิทธิ์ที่จัดการโดยองค์กร แต่เซิร์ฟเวอร์การให้สิทธิ์นี้
ไม่ได้ประกาศรองรับส่วนนี้ ส่วนขยายต้องเลือกเปิดใช้ ดังนั้นเอเจนต์จึงกลับไปใช้
ขั้นตอนการมอบสิทธิ์ผู้ใช้หลัก แทนการคาดเดา

บันทึกการทำงานนี้สร้างขึ้นโดย `solution/python/demo.py --write-transcripts`
จากชุดข้อมูลตัวอย่างสำหรับการสอนในเครื่อง อย่าแก้ไขด้วยตนเอง เพราะการทดสอบจะสร้างไฟล์นี้ใหม่
และเปรียบเทียบ

- การขึ้นบรรทัดใหม่ในเป้าหมายคำขอและเนื้อหาฟอร์มมีไว้เพื่อการแสดงผลเท่านั้น ค่าต่าง ๆ
  แสดงในรูปแบบที่ถอดรหัสแล้ว ส่วนข้อมูลที่ส่งจริงจะถูกเข้ารหัสเป็นเปอร์เซ็นต์
- `{{name_n}}` ตัวยึดแทนค่าใช้แทน JWT และค่าสุ่ม โทเค็นที่ถอดรหัสแล้ว
  แสดงไว้ที่ท้ายเอกสาร
- `{{basic:client_id}}` ใช้แทนคู่ `client_id:client_secret`
  ที่เข้ารหัสด้วย Base64 ใน `Authorization` ส่วนหัว HTTP Basic
- `X-Fixture-User` ใช้แทนเซสชันเบราว์เซอร์ของผู้ใช้ที่เซิร์ฟเวอร์การให้สิทธิ์
  สำหรับ fixture

กลับไปยัง [บทเรียน](../README.md).

## 1. เรียก `list_my_notes` โดยไม่มีโทเค็น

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

## 2. ดึงข้อมูลเมทาดาทาของทรัพยากรที่มีการป้องกัน (RFC 9728)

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

## 3. ค้นหาเมทาดาทาของเซิร์ฟเวอร์การให้สิทธิ์ (ตามลำดับ SEP-2351)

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

เมทาดาทาไม่มี `jwt-bearer` grant และไม่มีโปรไฟล์ grant สำหรับ ID-JAG เอเจนต์
จะไม่ติดต่อ IdP ขององค์กร แต่จะส่งต่อไปยังขั้นตอน
การมอบสิทธิ์ผู้ใช้มาตรฐาน

## 4. เรียก `list_my_notes` โดยไม่มีโทเค็น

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

## 5. ดึงข้อมูลเมทาดาทาของทรัพยากรที่มีการป้องกัน (RFC 9728)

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

## 6. ค้นหาเมทาดาทาของเซิร์ฟเวอร์การให้สิทธิ์ (ตามลำดับ SEP-2351)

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

## 7. คำขอให้สิทธิ์ (ผู้ใช้ลงชื่อเข้าใช้และให้ความยินยอม)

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

## 8. แลกรหัสการให้สิทธิ์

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

## 9. เรียก `list_my_notes` พร้อมโทเค็นการเข้าถึง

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

## โทเค็นที่ถอดรหัสแล้ว

โทเค็นทุกรายการลงนามด้วยคีย์ชั่วคราวที่สร้างขึ้นเมื่อ fixture เริ่มทำงาน

| โทเค็น | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

ส่วนหัว: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->