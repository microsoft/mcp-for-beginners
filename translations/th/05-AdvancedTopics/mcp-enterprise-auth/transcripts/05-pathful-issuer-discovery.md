# ลำดับการค้นพบ issuer ตามเส้นทาง

> บทเรียนนี้มุ่งเน้น [ข้อกำหนด MCP ฉบับ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

issuer ของเซิร์ฟเวอร์การให้สิทธิ์คือ `https://auth.example.com/tenant1`และเซิร์ฟเวอร์ดังกล่าว
เผยแพร่ข้อมูลเมตาเฉพาะที่ตำแหน่ง SEP-2351 แห่งที่สามเท่านั้น มีตัวลวงที่รากของโฮสต์
ระบุ issuer อื่น ไคลเอ็นต์ลองใช้ตำแหน่งต่าง ๆ ตามลำดับที่กำหนด
และไม่ดึงข้อมูลจากตัวลวง

ทรานสคริปต์นี้สร้างขึ้นโดย `solution/python/demo.py --write-transcripts`
จากชุดข้อมูลสอนในเครื่อง อย่าแก้ไขด้วยตนเอง: การทดสอบจะสร้างไฟล์นี้ใหม่
และเปรียบเทียบ

- การขึ้นบรรทัดใหม่ในเป้าหมายคำขอและเนื้อหาแบบฟอร์มมีไว้เพื่อการแสดงผลเท่านั้น ค่า
  แสดงในรูปแบบที่ถอดรหัสแล้ว; ในการส่งผ่านเครือข่ายจะถูกเข้ารหัสเป็นเปอร์เซ็นต์
- `{{name_n}}` ตัวยึดตำแหน่งใช้แทน JWT และค่าสุ่ม โทเค็นที่ถอดรหัสแล้ว
  แสดงไว้ที่ส่วนท้าย
- `{{basic:client_id}}` ใช้แทนค่า `client_id:client_secret`
  ที่เข้ารหัสด้วย Base64 ใน `Authorization` ส่วนหัว HTTP Basic
- `X-Fixture-User` ใช้แทนเซสชันเบราว์เซอร์ของผู้ใช้ที่เซิร์ฟเวอร์
  การให้สิทธิ์ของชุดข้อมูลทดสอบ

กลับไปที่ [บทเรียน](../README.md).

## 1. เรียกใช้ `list_my_notes` โดยไม่มีโทเค็น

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

## 2. ดึงข้อมูลเมตาของทรัพยากรที่มีการป้องกัน (RFC 9728)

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

## 3. ค้นหาข้อมูลเมตาของเซิร์ฟเวอร์การให้สิทธิ์ (ลำดับ SEP-2351)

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

## 4. ค้นหาข้อมูลเมตาของเซิร์ฟเวอร์การให้สิทธิ์ (ลำดับ SEP-2351)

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

## 5. ค้นหาข้อมูลเมตาของเซิร์ฟเวอร์การให้สิทธิ์ (ลำดับ SEP-2351)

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

## 6. คำขอให้สิทธิ์ (ผู้ใช้ลงชื่อเข้าใช้และให้ความยินยอม)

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

## 7. แลกเปลี่ยนรหัสการให้สิทธิ์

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

## 8. เรียกใช้ `list_my_notes` ด้วยโทเค็นการเข้าถึง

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

โทเค็นทุกตัวลงลายเซ็นด้วยคีย์ใช้ครั้งเดียวที่สร้างขึ้นเมื่อชุดข้อมูลทดสอบเริ่มทำงาน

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