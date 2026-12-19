# Clientregistratie nadat de MCP-server is verhuisd

> Deze les is gebaseerd op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

De MCP-server voor notities verhuist naar een tweede tenant. Drie desktopclients vinden elk een
client-ID voor de nieuwe issuer in de volgorde die MCP aanbeveelt: eerst vooraf geregistreerd, dan
CIMD, en daarna de verouderde Dynamic Client Registration met de juiste
`application_type`.

Dit transcript is gegenereerd door `solution/python/demo.py --write-transcripts`
op basis van de lokale lesfixtures. Bewerk het niet handmatig: een test genereert het opnieuw
en vergelijkt het.

- Regelafbrekingen in aanvraagdoelen en formulierinhoud zijn alleen voor de weergave. Waarden
  worden gedecodeerd weergegeven; op de draad zijn ze percentgecodeerd.
- `{{name_n}}` plaatsaanduidingen vervangen JWT's en willekeurige waarden. De gedecodeerde tokens
  staan aan het einde vermeld.
- `{{basic:client_id}}` staat voor het met Base64 gecodeerde `client_id:client_secret`
  paar in een HTTP Basic- `Authorization` header.
- `X-Fixture-User` staat voor de browsersessie van de gebruiker bij de fixture-
  autorisatieserver.

Terug naar de [les](../README.md).

De server voor notities gebruikt nu tenant 2. Elke client heeft een client-ID die tenant 1
heeft uitgegeven, gekoppeld aan de issuer van tenant 1, dus geen enkele client stuurt deze naar tenant 2. Client
1 heeft een Client ID Metadata Document (CIMD), dat tenant 2 ondersteunt, dus roept deze nooit
het registratie-eindpunt aan.

## 1. Aanroepen `list_my_notes` zonder token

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

## 2. Metadata van de beveiligde resource ophalen (RFC 9728)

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

## 3. Zoeken naar metadata van de autorisatieserver (volgorde van SEP-2351)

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

## 4. Autorisatieverzoek (de gebruiker meldt zich aan en geeft toestemming)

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

## 5. De autorisatieserver haalt het Client ID Metadata Document op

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

## 6. De autorisatiecode inwisselen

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

## 7. De autorisatieserver haalt het Client ID Metadata Document op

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

## 8. Aanroepen `list_my_notes` met een toegangstoken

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

Client 2 heeft geen CIMD en valt daarom terug op de verouderde Dynamic Client
Registration. Deze laat `application_type`weg, wat OpenID Connect behandelt als `web`,
en een webclient kan geen loopback-omleidings-URI gebruiken.

## 9. Aanroepen `list_my_notes` zonder token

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

## 10. Metadata van de beveiligde resource ophalen (RFC 9728)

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

## 11. Zoeken naar metadata van de autorisatieserver (volgorde van SEP-2351)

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

## 12. Dynamische clientregistratie (verouderd)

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

Client 3 stuurt `application_type` `native` voor de loopback-omleidings-URI.

## 13. Aanroepen `list_my_notes` zonder token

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

## 14. Metadata van de beveiligde resource ophalen (RFC 9728)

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

## 15. Zoeken naar metadata van de autorisatieserver (volgorde van SEP-2351)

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

## 16. Dynamische clientregistratie (verouderd)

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

## 17. Autorisatieverzoek (de gebruiker meldt zich aan en geeft toestemming)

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

## 18. De autorisatiecode inwisselen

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

## 19. Aanroepen `list_my_notes` met een toegangstoken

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

## Gedecodeerde tokens

Elk token is ondertekend met een wegwerpsleutel die wordt gegenereerd wanneer de fixture start.

| Token | `typ` | `iss` | `sub` | `aud` |
| --- | --- | --- | --- | --- |
| `{{access_token_1}}` | `at+jwt` | `https://auth.example.com/tenant2` | `00u-alice` | `https://mcp.example.com/notes` |
| `{{access_token_2}}` | `at+jwt` | `https://auth.example.com/tenant2` | `00u-alice` | `https://mcp.example.com/notes` |

### `{{access_token_1}}`

Header: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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

Header: `{"alg": "ES256", "kid": "as-teaching-key", "typ": "at+jwt"}`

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
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->