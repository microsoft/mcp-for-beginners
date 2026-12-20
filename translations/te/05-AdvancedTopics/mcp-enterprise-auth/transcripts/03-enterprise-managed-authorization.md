# ఎంటర్‌ప్రైజ్-నిర్వహిత ఆథరైజేషన్: ID-JAG మార్పిడి

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

AI ఏజెంట్ బ్రౌజర్ రీడైరెక్ట్ లేకుండా Alice తరఫున పనిచేస్తుంది. ఎంటర్‌ప్రైజ్ IdP
Alice యొక్క ID టోకెన్‌ను, audience MCP ఆథరైజేషన్‌కు సంబంధించిన ID-JAGగా మారుస్తుంది
సర్వర్‌కు మార్పిడి చేస్తుంది. ఆ సర్వర్ దాన్ని తనిఖీ చేసి, audience గా
MCP సర్వర్ ఉన్న యాక్సెస్ టోకెన్‌ను జారీ చేస్తుంది. మూడు టోకెన్లు, మూడు audiences.

ఈ ట్రాన్స్‌క్రిప్ట్‌ను రూపొందించింది `solution/python/demo.py --write-transcripts`
స్థానిక బోధనా ఫిక్చర్ల నుంచి. దీన్ని చేతితో సవరించవద్దు: ఒక పరీక్ష దీన్ని మళ్లీ రూపొందించి
పోల్చుతుంది.

- అభ్యర్థన లక్ష్యాల్లోని, ఫారమ్ బాడీల్లోని లైన్ బ్రేక్‌లు ప్రదర్శన కోసం మాత్రమే. విలువలు
  డీకోడ్ చేసిన రూపంలో చూపబడ్డాయి; నెట్‌వర్క్‌లో అవి percent-encoded రూపంలో ఉంటాయి.
- `{{name_n}}` ప్లేస్‌హోల్డర్‌లు JWTలు, యాదృచ్ఛిక విలువల స్థానంలో ఉంటాయి. డీకోడ్ చేసిన టోకెన్లు
  చివరలో జాబితా చేయబడ్డాయి.
- `{{basic:client_id}}` ఇది Base64-ఎన్‌కోడ్ చేసిన `client_id:client_secret`
  జతకు బదులుగా ఉంటుంది; ఇది HTTP Basic `Authorization` హెడర్‌లో ఉంటుంది.
- `X-Fixture-User` ఇది ఫిక్చర్‌లోని ఆథరైజేషన్ సర్వర్ వద్ద వినియోగదారు బ్రౌజర్ సెషన్‌కు బదులుగా ఉంటుంది
  ఆథరైజేషన్ సర్వర్.

తిరిగి వెళ్ళండి: [పాఠానికి](../README.md).

## 1. కాల్ చేయండి `list_my_notes` టోకెన్ లేకుండా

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

## 2. రక్షిత వనరు మెటాడేటాను పొందండి (RFC 9728)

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

## 3. ఆథరైజేషన్ సర్వర్ మెటాడేటా కోసం చూడండి (SEP-2351 క్రమం)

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

## 4. ఎంటర్‌ప్రైజ్ IdP మెటాడేటా కోసం చూడండి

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

## 5. ఎంటర్‌ప్రైజ్ IdP మెటాడేటా కోసం చూడండి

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

## 6. ఎంటర్‌ప్రైజ్ IdP వద్ద ID టోకెన్‌ను ID-JAGగా మార్చుకోండి (RFC 8693)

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

## 7. MCP ఆథరైజేషన్ సర్వర్ వద్ద ID-JAGను రీడీమ్ చేయండి (RFC 7523)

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

## 8. కాల్ చేయండి `list_my_notes` యాక్సెస్ టోకెన్‌తో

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

MCP సర్వర్ ఎప్పుడూ ID-JAGను అంగీకరించదని నిరూపించడానికి, ఏజెంట్ ID-JAGనే
బేరర్ టోకెన్‌గా సమర్పిస్తుంది. సర్వర్ ఆశించేది ఒక `at+jwt` తన
ఆథరైజేషన్ సర్వర్ నుంచి వచ్చిన యాక్సెస్ టోకెన్‌నే; అందువల్ల అది కాల్‌ను తిరస్కరిస్తుంది.

## 9. కాల్ చేయండి `list_my_notes` ID-JAGను బేరర్ టోకెన్‌గా ఉపయోగించి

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

## డీకోడ్ చేసిన టోకెన్లు

ఫిక్చర్ ప్రారంభమైనప్పుడు రూపొందించిన తాత్కాలిక కీతో ప్రతి టోకెన్‌పై సంతకం చేయబడుతుంది.

| టోకెన్ | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{id_token_1}}` | `jwt` | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` |
| `{{id_jag_1}}` | `oauth-id-jag+jwt` | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{id_token_1}}`

హెడర్: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "jwt"}`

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

హెడర్: `{"alg": "ES256", "kid": "idp-teaching-key", "typ": "oauth-id-jag+jwt"}`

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

హెడర్: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->