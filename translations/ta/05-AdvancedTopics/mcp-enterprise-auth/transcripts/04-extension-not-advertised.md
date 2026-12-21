# அங்கீகார சேவையகம் ID-JAG-ஐ அறிவிக்காதபோது மாற்று வழி

> இந்தப் பாடம் இலக்காகக் கொள்வது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ஏஜென்ட் Enterprise-Managed Authorization-ஐ ஆதரிக்கிறது, ஆனால் இந்த அங்கீகார
சேவையகம் அதை அறிவிக்கவில்லை. நீட்டிப்புகள் விருப்பத்தின் பேரிலேயே பயன்படுத்தப்படுவதால், ஊகிப்பதற்குப் பதிலாக ஏஜென்ட்
அடிப்படைப் பயனர் ஒப்படைப்பு செயல்முறைக்குத் திரும்புகிறது.

இந்த உரைநகல் உருவாக்கப்பட்டது `solution/python/demo.py --write-transcripts`
உள்ளூர் கற்பித்தல் fixture-களிலிருந்து. இதை நீங்களாகத் திருத்த வேண்டாம்: ஒரு சோதனை இதை மீண்டும் உருவாக்கி
ஒப்பிடுகிறது.

- கோரிக்கை இலக்குகள் மற்றும் படிவ உடல்களில் உள்ள வரி முறிப்புகள் காட்சிக்காக மட்டுமே. மதிப்புகள்
  பிரித்தெடுக்கப்பட்ட வடிவில் காட்டப்பட்டுள்ளன; பரிமாற்றத்தில் அவை சதவீதக் குறியாக்கம் செய்யப்பட்டிருக்கும்.
- `{{name_n}}` இடம்காட்டிகள் JWT-களையும் சீரற்ற மதிப்புகளையும் மாற்றுகின்றன. பிரித்தெடுக்கப்பட்ட டோக்கன்கள்
  இறுதியில் பட்டியலிடப்பட்டுள்ளன.
- `{{basic:client_id}}` இது Base64-ஆக குறியாக்கப்பட்ட `client_id:client_secret`
  இணையை HTTP Basic `Authorization` தலைப்பில் குறிக்கிறது.
- `X-Fixture-User` fixture-இன்
  அங்கீகார சேவையகத்தில் பயனரின் உலாவி அமர்வைக் குறிக்கிறது.

திரும்பிச் செல்லவும்: [பாடம்](../README.md).

## 1. அழைப்பு `list_my_notes` அணுகல் டோக்கன் இன்றி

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

## 2. பாதுகாக்கப்பட்ட வளத்தின் மெட்டாடேட்டாவைப் பெறுதல் (RFC 9728)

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

## 3. அங்கீகார சேவையகத்தின் மெட்டாடேட்டாவைத் தேடுதல் (SEP-2351 வரிசை)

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

மெட்டாடேட்டாவில் எந்த `jwt-bearer` grant-உம் ID-JAG grant profile-உம் பட்டியலிடப்படவில்லை. ஏஜென்ட்
நிறுவன IdP-ஐத் தொடர்புகொள்ளாது. அது தனது வழக்கமான
பயனர் ஒப்படைப்பு செயல்முறைக்குச் செல்கிறது.

## 4. அழைப்பு `list_my_notes` அணுகல் டோக்கன் இன்றி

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

## 5. பாதுகாக்கப்பட்ட வளத்தின் மெட்டாடேட்டாவைப் பெறுதல் (RFC 9728)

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

## 6. அங்கீகார சேவையகத்தின் மெட்டாடேட்டாவைத் தேடுதல் (SEP-2351 வரிசை)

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

## 7. அங்கீகாரக் கோரிக்கை (பயனர் உள்நுழைந்து ஒப்புதல் அளிக்கிறார்)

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

## 8. அங்கீகாரக் குறியீட்டை மீட்டெடுத்தல்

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

## 9. அழைப்பு `list_my_notes` அணுகல் டோக்கனுடன்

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

## பிரித்தெடுக்கப்பட்ட டோக்கன்கள்

ஒவ்வொரு டோக்கனும் fixture தொடங்கும்போது உருவாக்கப்படும் தற்காலிக விசையால் கையொப்பமிடப்படுகிறது.

| டோக்கன் | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

தலைப்பு: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->