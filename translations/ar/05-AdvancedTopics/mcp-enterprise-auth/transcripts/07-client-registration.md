# تسجيل العميل بعد انتقال خادم MCP

> يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ينتقل خادم الملاحظات MCP إلى مستأجر ثانٍ. ويعثر ثلاثة عملاء لسطح المكتب، كلٌّ على
معرّف عميل للجهة المُصدِرة الجديدة بالترتيب الذي توصي به MCP: التسجيل المسبق، ثم
CIMD، ثم تسجيل العميل الديناميكي المهمل مع الإعداد الصحيح
`application_type`.

أُنشئ هذا النص الحواري بواسطة `solution/python/demo.py --write-transcripts`
من تجهيزات التعليم المحلية. لا تعدّله يدويًا: إذ يعيد أحد الاختبارات إنشاءه
ويقارنه.

- إن فواصل الأسطر في أهداف الطلبات ومحتويات النماذج للعرض فقط. أما القيم
  فمعروضة بعد فك ترميزها؛ وعلى السلك تكون مشفّرة بترميز النسبة المئوية.
- `{{name_n}}` تحلّ العناصر النائبة محل رموز JWT والقيم العشوائية. أما الرموز بعد فك ترميزها
  فسردها في النهاية.
- `{{basic:client_id}}` يرمز إلى المُشفّر بترميز Base64 `client_id:client_secret`
  زوج في ترويسة HTTP Basic `Authorization` ترويسة.
- `X-Fixture-User` يمثّل جلسة متصفح المستخدم لدى خادم التفويض الخاص ببيئة الاختبار
  .

عُد إلى [الدرس](../README.md).

يستخدم خادم الملاحظات الآن المستأجر 2. يحتفظ كل عميل بمعرّف عميل أصدره
المستأجر 1، ومقترن بجهة الإصدار الخاصة بالمستأجر 1، لذا لا يرسله أيٌّ منهم إلى المستأجر 2. العميل
1 لديه مستند بيانات تعريف معرّف العميل (CIMD)، وهو مدعوم من المستأجر 2، لذا لا
يستدعي نقطة نهاية التسجيل.

## 1. استدعاء `list_my_notes` دون رمز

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

## 2. جلب بيانات تعريف المورد المحمي (RFC 9728)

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
    "https://auth.example.com/tenant2"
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

## 3. البحث عن بيانات تعريف خادم التفويض (ترتيب SEP-2351)

```http
GET /.well-known/oauth-authorization-server/tenant2 HTTP/1.1
Host: auth.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "issuer": "https://auth.example.com/tenant2",
  "authorization_endpoint": "https://auth.example.com/tenant2/authorize",
  "token_endpoint": "https://auth.example.com/tenant2/token",
  "response_types_supported": [
    "code"
  ],
  "grant_types_supported": [
    "authorization_code",
    "refresh_token"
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
  "client_id_metadata_document_supported": true,
  "registration_endpoint": "https://auth.example.com/tenant2/register"
}
```

## 4. طلب التفويض (يسجّل المستخدم الدخول ويمنح الموافقة)

```http
GET /tenant2/authorize?response_type=code
    &client_id=https://client.example.com/oauth/client-metadata.json
    &redirect_uri=http://127.0.0.1:33418/callback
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
Location: http://127.0.0.1:33418/callback?code=code-1&state={{state_1}}&iss=https://auth.example.com/tenant2
```

## 5. يجلب خادم التفويض مستند بيانات تعريف معرّف العميل

```http
GET /oauth/client-metadata.json HTTP/1.1
Host: client.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "client_id": "https://client.example.com/oauth/client-metadata.json",
  "client_name": "Notes Desktop (CIMD)",
  "redirect_uris": [
    "http://127.0.0.1:33418/callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "response_types": [
    "code"
  ],
  "token_endpoint_auth_method": "none"
}
```

## 6. استبدال رمز التفويض

```http
POST /tenant2/token HTTP/1.1
Host: auth.example.com
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code
&code=code-1
&redirect_uri=http://127.0.0.1:33418/callback
&code_verifier={{code_verifier_1}}
&client_id=https://client.example.com/oauth/client-metadata.json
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

## 7. يجلب خادم التفويض مستند بيانات تعريف معرّف العميل

```http
GET /oauth/client-metadata.json HTTP/1.1
Host: client.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "client_id": "https://client.example.com/oauth/client-metadata.json",
  "client_name": "Notes Desktop (CIMD)",
  "redirect_uris": [
    "http://127.0.0.1:33418/callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "response_types": [
    "code"
  ],
  "token_endpoint_auth_method": "none"
}
```

## 8. استدعاء `list_my_notes` باستخدام رمز وصول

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
        "text": "list_my_notes ran for 00u-alice via https://client.example.com/oauth/client-metadata.json"
      }
    ],
    "structuredContent": {
      "tool": "list_my_notes",
      "acting_for": "00u-alice",
      "via_client": "https://client.example.com/oauth/client-metadata.json",
      "audience": "https://mcp.example.com/notes"
    }
  }
}
```

ليس لدى العميل 2 مستند CIMD، لذا يعود إلى تسجيل العميل الديناميكي
المهمل. وهو لا يضمّن `application_type`، والذي يتعامل معه OpenID Connect على أنه `web`,
ولا يمكن لعميل الويب استخدام معرّف إعادة توجيه بالحلقة الراجعة.

## 9. استدعاء `list_my_notes` دون رمز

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

## 10. جلب بيانات تعريف المورد المحمي (RFC 9728)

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
    "https://auth.example.com/tenant2"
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

## 11. البحث عن بيانات تعريف خادم التفويض (ترتيب SEP-2351)

```http
GET /.well-known/oauth-authorization-server/tenant2 HTTP/1.1
Host: auth.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "issuer": "https://auth.example.com/tenant2",
  "authorization_endpoint": "https://auth.example.com/tenant2/authorize",
  "token_endpoint": "https://auth.example.com/tenant2/token",
  "response_types_supported": [
    "code"
  ],
  "grant_types_supported": [
    "authorization_code",
    "refresh_token"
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
  "client_id_metadata_document_supported": true,
  "registration_endpoint": "https://auth.example.com/tenant2/register"
}
```

## 12. تسجيل العميل الديناميكي (مهمل)

```http
POST /tenant2/register HTTP/1.1
Host: auth.example.com
Content-Type: application/json

{
  "client_name": "Notes Desktop",
  "redirect_uris": [
    "http://127.0.0.1:33418/callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "response_types": [
    "code"
  ],
  "token_endpoint_auth_method": "none"
}
```

```http
HTTP/1.1 400 Bad Request
Content-Type: application/json

{
  "error": "invalid_redirect_uri",
  "error_description": "http://127.0.0.1:33418/callback isn't allowed for application_type web; native apps register as native"
}
```

يرسل العميل 3 `application_type` `native` لمعرّف إعادة التوجيه بالحلقة الراجعة الخاص به.

## 13. استدعاء `list_my_notes` دون رمز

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

## 14. جلب بيانات تعريف المورد المحمي (RFC 9728)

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
    "https://auth.example.com/tenant2"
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

## 15. البحث عن بيانات تعريف خادم التفويض (ترتيب SEP-2351)

```http
GET /.well-known/oauth-authorization-server/tenant2 HTTP/1.1
Host: auth.example.com
```

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
  "issuer": "https://auth.example.com/tenant2",
  "authorization_endpoint": "https://auth.example.com/tenant2/authorize",
  "token_endpoint": "https://auth.example.com/tenant2/token",
  "response_types_supported": [
    "code"
  ],
  "grant_types_supported": [
    "authorization_code",
    "refresh_token"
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
  "client_id_metadata_document_supported": true,
  "registration_endpoint": "https://auth.example.com/tenant2/register"
}
```

## 16. تسجيل العميل الديناميكي (مهمل)

```http
POST /tenant2/register HTTP/1.1
Host: auth.example.com
Content-Type: application/json

{
  "client_name": "Notes Desktop",
  "redirect_uris": [
    "http://127.0.0.1:33418/callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "response_types": [
    "code"
  ],
  "token_endpoint_auth_method": "none",
  "application_type": "native"
}
```

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "client_id": "tenant2-dcr-1",
  "client_id_issued_at": 1800000000,
  "application_type": "native",
  "redirect_uris": [
    "http://127.0.0.1:33418/callback"
  ],
  "grant_types": [
    "authorization_code",
    "refresh_token"
  ],
  "token_endpoint_auth_method": "none"
}
```

## 17. طلب التفويض (يسجّل المستخدم الدخول ويمنح الموافقة)

```http
GET /tenant2/authorize?response_type=code
    &client_id=tenant2-dcr-1
    &redirect_uri=http://127.0.0.1:33418/callback
    &scope=notes:read
    &state={{state_2}}
    &code_challenge={{code_challenge_2}}
    &code_challenge_method=S256
    &resource=https://mcp.example.com/notes HTTP/1.1
Host: auth.example.com
X-Fixture-User: alice
```

```http
HTTP/1.1 302 Found
Location: http://127.0.0.1:33418/callback?code=code-3&state={{state_2}}&iss=https://auth.example.com/tenant2
```

## 18. استبدال رمز التفويض

```http
POST /tenant2/token HTTP/1.1
Host: auth.example.com
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code
&code=code-3
&redirect_uri=http://127.0.0.1:33418/callback
&code_verifier={{code_verifier_2}}
&client_id=tenant2-dcr-1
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

## 19. استدعاء `list_my_notes` باستخدام رمز وصول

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
        "text": "list_my_notes ran for 00u-alice via tenant2-dcr-1"
      }
    ],
    "structuredContent": {
      "tool": "list_my_notes",
      "acting_for": "00u-alice",
      "via_client": "tenant2-dcr-1",
      "audience": "https://mcp.example.com/notes"
    }
  }
}
```

## الرموز بعد فك ترميزها

كل رمز موقّع بمفتاح مؤقت يُنشأ عند بدء بيئة الاختبار.

| الرمز | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant2` | `00u-alice` | `https://mcp.example.com/notes` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant2` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

الترويسة: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

```json
{
  "iss": "https://auth.example.com/tenant2",
  "sub": "00u-alice",
  "aud": "https://mcp.example.com/notes",
  "client_id": "https://client.example.com/oauth/client-metadata.json",
  "scope": "notes:read",
  "iat": 1800000000,
  "exp": 1800000600,
  "jti": "at-2"
}
```

### `{{access_token_2}}`

الترويسة: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

```json
{
  "iss": "https://auth.example.com/tenant2",
  "sub": "00u-alice",
  "aud": "https://mcp.example.com/notes",
  "client_id": "tenant2-dcr-1",
  "scope": "notes:read",
  "iat": 1800000000,
  "exp": 1800000600,
  "jti": "at-4"
}
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->