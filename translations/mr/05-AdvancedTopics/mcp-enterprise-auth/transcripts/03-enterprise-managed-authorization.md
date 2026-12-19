# एंटरप्राइझ-व्यवस्थापित प्राधिकरण: ID-JAG एक्सचेंज

> हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ब्राउझर रीडायरेक्टशिवाय AI एजंट Alice च्या वतीने काम करतो. एंटरप्राइझ IdP
Alice च्या ID टोकनची देवाणघेवाण अशा ID-JAG साठी करतो, ज्याचा audience MCP प्राधिकरण
सर्व्हर असतो. तो सर्व्हर त्याची तपासणी करतो आणि ज्या access token चा audience
MCP सर्व्हर असतो तो जारी करतो. तीन टोकन्स, तीन audiences.

हे ट्रान्सक्रिप्ट तयार केले आहे `solution/python/demo.py --write-transcripts`
स्थानिक शिक्षणासाठीच्या fixtures मधून. ते हाताने संपादित करू नका: एक चाचणी ते पुन्हा तयार करते
आणि त्याची तुलना करते.

- विनंती लक्ष्यांमधील आणि फॉर्म बॉडीमधील ओळीतील खंड केवळ प्रदर्शनासाठी आहेत. मूल्ये
  डीकोड केलेली दाखवली आहेत; वायरवर ती percent-encoded असतात.
- `{{name_n}}` प्लेसहोल्डर्स JWTs आणि यादृच्छिक मूल्यांच्या जागी वापरले आहेत. डीकोड केलेली टोकन्स
  शेवटी सूचीबद्ध केली आहेत.
- `{{basic:client_id}}` याचा अर्थ Base64-एन्कोड केलेली `client_id:client_secret`
  जोडी, जी HTTP Basic `Authorization` शीर्षलेखात वापरली जाते.
- `X-Fixture-User` हे fixture मधील प्राधिकरण सर्व्हरवरील वापरकर्त्याच्या ब्राउझर सत्राची जागा घेते
  प्राधिकरण सर्व्हरवर.

परत जा [धड्याकडे](../README.md).

## १. कॉल करा `list_my_notes` टोकनशिवाय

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

## २. संरक्षित संसाधनाचा मेटाडेटा मिळवा (RFC 9728)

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

## ३. प्राधिकरण सर्व्हरचा मेटाडेटा शोधा (SEP-2351 क्रम)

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

## ४. एंटरप्राइझ IdP चा मेटाडेटा शोधा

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

## ५. एंटरप्राइझ IdP चा मेटाडेटा शोधा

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

## ६. एंटरप्राइझ IdP कडून ID टोकनची ID-JAG साठी देवाणघेवाण करा (RFC 8693)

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

## ७. MCP प्राधिकरण सर्व्हरवर ID-JAG रिडीम करा (RFC 7523)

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

## ८. कॉल करा `list_my_notes` access token सह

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

MCP सर्व्हर ID-JAG कधीही स्वीकारत नाही हे सिद्ध करण्यासाठी, एजंट ID-JAG
स्वतःच bearer token म्हणून सादर करतो. सर्व्हरला त्याच्या `at+jwt` प्राधिकरण सर्व्हरकडून आलेला access token
अपेक्षित असतो, म्हणून तो कॉल नाकारतो.

## ९. कॉल करा `list_my_notes` ID-JAG bearer token म्हणून वापरून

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

## डीकोड केलेली टोकन्स

प्रत्येक टोकनवर fixture सुरू झाल्यावर तयार केलेल्या तात्पुरत्या कीने स्वाक्षरी केलेली असते.

| टोकन | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{id_token_1}}` | `jwt` | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` |
| `{{id_jag_1}}` | `oauth-id-jag+jwt` | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{id_token_1}}`

शीर्षलेख: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "jwt"}`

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

शीर्षलेख: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "oauth-id-jag+jwt"}`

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

शीर्षलेख: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->