# பாதையைக் கொண்ட issuer கண்டறிதல் வரிசை

> இந்தப் பாடம் இலக்காகக் கொள்வது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

அங்கீகாரச் சேவையகத்தின் issuer `https://auth.example.com/tenant1`ஆகும், மேலும் அது
மூன்றாவது SEP-2351 இடத்தில் மட்டுமே metadata-வை வெளியிடுகிறது. ஹோஸ்டின் root-இல் உள்ள போலி ஒன்று
வேறொரு issuer-ஐக் குறிப்பிடுகிறது. கிளையன்ட் தேவையான வரிசையில் இடங்களை முயற்சிக்கிறது
போலி இடத்திலிருந்து எதையும் ஒருபோதும் பெறுவதில்லை.

இந்த உரையாடல் பதிவு உருவாக்கப்பட்டது `solution/python/demo.py --write-transcripts`
உள்ளூர் பயிற்சி fixture-களிலிருந்து. இதை நீங்களாகத் திருத்த வேண்டாம்: ஒரு சோதனை இதை மீண்டும் உருவாக்கி
ஒப்பிட்டுப் பார்க்கிறது.

- கோரிக்கை இலக்குகளிலும் form body-களிலும் உள்ள வரி முறிப்புகள் காட்சிக்காக மட்டுமே. மதிப்புகள்
  decode செய்யப்பட்ட வடிவில் காட்டப்பட்டுள்ளன; அனுப்பும்போது அவை percent-encoded ஆக இருக்கும்.
- `{{name_n}}` இடமாற்றுக் குறியீடுகள் JWT-களையும் சீரற்ற மதிப்புகளையும் மாற்றுகின்றன. decode செய்யப்பட்ட token-கள்
  இறுதியில் பட்டியலிடப்பட்டுள்ளன.
- `{{basic:client_id}}` Base64-encoded `client_id:client_secret`
  HTTP Basic தலைப்பில் உள்ள `Authorization` இணையைச் சுட்டிக்காட்டுகிறது.
- `X-Fixture-User` fixture-இல் உள்ள பயனரின் உலாவி அமர்வைக்
  குறிக்கிறது; அது அங்கீகாரச் சேவையகத்திற்கானது.

திரும்பிச் செல்லவும்: [பாடம்](../README.md).

## 1. அழைக்கவும் `list_my_notes` token இல்லாமல்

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

## 2. பாதுகாக்கப்பட்ட வள metadata-வைப் பெறவும் (RFC 9728)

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

## 3. அங்கீகாரச் சேவையக metadata-வைத் தேடவும் (SEP-2351 வரிசை)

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

## 4. அங்கீகாரச் சேவையக metadata-வைத் தேடவும் (SEP-2351 வரிசை)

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

## 5. அங்கீகாரச் சேவையக metadata-வைத் தேடவும் (SEP-2351 வரிசை)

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

## 6. அங்கீகாரக் கோரிக்கை (பயனர் உள்நுழைந்து ஒப்புதல் அளிக்கிறார்)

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

## 7. அங்கீகாரக் குறியீட்டை மீட்டெடுக்கவும்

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

## 8. அழைக்கவும் `list_my_notes` access token உடன்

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

## Decode செய்யப்பட்ட token-கள்

fixture தொடங்கும்போது உருவாக்கப்படும் தற்காலிக விசையால் ஒவ்வொரு token-மும் கையொப்பமிடப்படுகிறது.

| Token | `typ` | `iss` | `sub` | `aud` |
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