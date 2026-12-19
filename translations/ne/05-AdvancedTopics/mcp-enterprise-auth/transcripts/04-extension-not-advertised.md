# प्राधिकरण सर्भरले ID-JAG विज्ञापन नगर्दा अपनाइने वैकल्पिक प्रक्रिया

> यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

एजेन्टले Enterprise-Managed Authorization समर्थन गर्छ, तर यो प्राधिकरण
सर्भरले यसको विज्ञापन गर्दैन। एक्सटेन्सनहरू ऐच्छिक हुन्छन्, त्यसैले एजेन्टले अड्कलबाजी गर्नुको सट्टा
मूल प्रयोगकर्ता-प्रतिनिधिमण्डल प्रवाहमा फर्कन्छ।

यो ट्रान्सक्रिप्ट यसद्वारा उत्पन्न गरिएको हो `solution/python/demo.py --write-transcripts`
स्थानीय शिक्षण फिक्स्चरहरूबाट। यसलाई हातैले सम्पादन नगर्नुहोस्: एउटा परीक्षणले यसलाई पुनः उत्पन्न गरेर
तुलना गर्छ।

- अनुरोध लक्ष्य र फारामको मुख्य भागमा भएका लाइन ब्रेकहरू प्रदर्शनका लागि मात्र हुन्। मानहरू
  डिकोड गरिएको रूपमा देखाइएका छन्; तारमा तिनीहरू प्रतिशत-इन्कोड गरिएका हुन्छन्।
- `{{name_n}}` प्लेसहोल्डरहरूले JWT र अनियमित मानहरूको ठाउँ लिन्छन्। डिकोड गरिएका टोकनहरू
  अन्त्यमा सूचीबद्ध छन्।
- `{{basic:client_id}}` यसले Base64-इन्कोड गरिएको `client_id:client_secret`
  जोडीलाई HTTP Basic `Authorization` हेडरमा जनाउँछ।
- `X-Fixture-User` यसले फिक्स्चरको प्राधिकरण
  सर्भरमा प्रयोगकर्ताको ब्राउजर सत्रको ठाउँ लिन्छ।

फर्कनुहोस् [पाठमा](../README.md).

## १. कल गर्नुहोस् `list_my_notes` टोकनबिना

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

## सुरक्षित स्रोतको मेटाडेटा ल्याउनुहोस् (RFC 9728)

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

## प्राधिकरण सर्भरको मेटाडेटा खोज्नुहोस् (SEP-2351 क्रम)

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

मेटाडेटामा कुनै `jwt-bearer` अनुदान सूचीबद्ध छैन र ID-JAG अनुदान प्रोफाइल पनि छैन। एजेन्टले
इन्टरप्राइज IdP सँग सम्पर्क गर्दैन। यसले आफ्नो मानक
प्रयोगकर्ता-प्रतिनिधिमण्डल प्रवाहमा हस्तान्तरण गर्छ।

## ४. कल गर्नुहोस् `list_my_notes` टोकनबिना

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

## सुरक्षित स्रोतको मेटाडेटा ल्याउनुहोस् (RFC 9728)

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

## प्राधिकरण सर्भरको मेटाडेटा खोज्नुहोस् (SEP-2351 क्रम)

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

## प्राधिकरण अनुरोध (प्रयोगकर्ताले साइन इन गरेर सहमति दिन्छ)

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

## प्राधिकरण कोड साट्नुहोस्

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

## ९. कल गर्नुहोस् `list_my_notes` पहुँच टोकनसहित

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

## डिकोड गरिएका टोकनहरू

प्रत्येक टोकनमा फिक्स्चर सुरु हुँदा उत्पन्न गरिएको अस्थायी कुञ्जीले हस्ताक्षर गरिएको हुन्छ।

| टोकन | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

हेडर: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->