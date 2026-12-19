# पाथफुल issuer खोजी क्रम

> यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

प्राधिकरण सर्भरको issuer हो `https://auth.example.com/tenant1`, र यसले
मेटाडेटा तेस्रो SEP-2351 स्थानमा मात्र प्रकाशित गर्छ। होस्टको मूल स्थानमा रहेको नक्कली प्रविष्टिले
फरक issuer जनाउँछ। क्लाइन्टले आवश्यक क्रमअनुसार स्थानहरू प्रयास गर्छ
र नक्कली प्रविष्टि कहिल्यै ल्याउँदैन।

यो ट्रान्सक्रिप्ट सिर्जना गर्ने प्रोग्राम हो `solution/python/demo.py --write-transcripts`
स्थानीय शिक्षण फिक्स्चरहरूबाट। यसलाई हातैले सम्पादन नगर्नुहोस्: एउटा परीक्षणले यसलाई फेरि सिर्जना गर्छ
र तुलना गर्छ।

- अनुरोध लक्ष्यहरू र फारामका मुख्य भागहरूमा भएका लाइन ब्रेकहरू देखाउनका लागि मात्र हुन्। मानहरू
  डिकोड गरिएका रूपमा देखाइएका छन्; तारमा तिनीहरू percent-encoded हुन्छन्।
- `{{name_n}}` प्लेसहोल्डरहरूले JWT र अनियमित मानहरू प्रतिस्थापन गर्छन्। डिकोड गरिएका टोकनहरू
  अन्त्यमा सूचीबद्ध छन्।
- `{{basic:client_id}}` ले Base64-encoded `client_id:client_secret`
  HTTP Basic मा रहेको जोडीलाई जनाउँछ `Authorization` हेडर।
- `X-Fixture-User` फिक्स्चरको प्राधिकरण सर्भरमा प्रयोगकर्ताको ब्राउजर सत्रलाई जनाउँछ
  .

पाठमा [फर्कनुहोस्](../README.md).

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
      "io.modelcontextprotocol/clientCapabilities": {}
    }
  }
}
```

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer scope="notes:read", resource_metadata="https://mcp.example.com/.well-known/oauth-protected-resource/notes"
```

## २. सुरक्षित स्रोतको मेटाडेटा ल्याउनुहोस् (RFC 9728)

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

## ३. प्राधिकरण सर्भरको मेटाडेटा खोज्नुहोस् (SEP-2351 क्रम)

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

## ४. प्राधिकरण सर्भरको मेटाडेटा खोज्नुहोस् (SEP-2351 क्रम)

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

## ५. प्राधिकरण सर्भरको मेटाडेटा खोज्नुहोस् (SEP-2351 क्रम)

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

## ६. प्राधिकरण अनुरोध (प्रयोगकर्ता साइन इन गर्छ र सहमति दिन्छ)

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

## ७. प्राधिकरण कोड साट्नुहोस्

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

## ८. कल गर्नुहोस् `list_my_notes` पहुँच टोकनसहित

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

हरेक टोकन फिक्स्चर सुरु हुँदा उत्पन्न गरिएको एकपटक प्रयोग हुने कुञ्जीले हस्ताक्षर गरिएको हुन्छ।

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