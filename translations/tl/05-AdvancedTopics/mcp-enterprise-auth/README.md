# Sino ang nag-isyu ng token na ito, at para kanino?

> Ang araling ito ay para sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sinasagot ng bawat access token ang dalawang tanong: sino ang nag-isyu nito, at para kanino ito. Sa
lab na ito, magpapatakbo ka nang magkatabi ng tatlong paraan ng pagkuha ng token para sa isang MCP server,
gamit ang mga lokal na fixture. Pagkatapos, babasahin mo ang issuer, subject, (`iss`), at audience
(`sub`), ng bawat token, at makikita mong tinatanggihan ng mga server ang mga token na (`aud`)maling sumasagot sa alinman sa dalawang tanong.
Maling sagot sa alinmang tanong.

Isipin ang isang gusali ng opisina. Ang **visitor badge** ay delegasyon ng user: iniisyu ito ng resepsyon para sa isang bisita at isang palapag, matapos mag-sign in ang bisita. Ang
delivery **van pass
ay mga kredensyal ng kliyente: pinapapasok nito ang sasakyan, pero walang taong nasa likod** nito, kaya hindi nito mabubuksan ang opisina ng sinuman. Ang
employee badge **na iniisyu ng punong** tanggapan ay Enterprise-Managed Authorization
EMA (EMA): ginagarantiyahan ng punong tanggapan ang
empleyado, at ipinagpapalit ng lokal na resepsyon ang sulat na iyon para sa badge ng palapag. Walang
gumagamit ng sulat ng punong tanggapan para direktang magbukas ng pinto.

Saklaw ng lab ang dalawang Stable na extension ng awtorisasyon, isang pagbabago sa paraan ng paghahanap ng mga kliyente ng
metadata, at ang mga pagsusuring pumipigil sa maling paggamit ng mga token:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [Pagtuklas ng authorization server](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  para sa mga issuer na may path (SEP-2351)
- [Mga refresh token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  na maaaring tumangging mag-isyu ang authorization server (SEP-2207)
- Mga pagsusuri sa issuer ng tugon sa awtorisasyon
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), at mga kredensyal ng kliyente
  na pinananatili ayon sa issuer

> [!IMPORTANT]
> Mga panturo lamang na fixture ang lahat ng narito. Mga Python object ang identity provider, mga authorization
> server, at mga MCP server na pumipirma ng mga token gamit ang pansamantalang
> ES256 key at nakapirming orasan. Hindi lumalabas sa proseso ang mga request. Huwag kopyahin ang mga
> fixture para gamitin sa production. Sa halip, gamitin ang iyong identity provider at MCP SDK.

## Mga layunin sa pagkatuto

- Iguhit ang tatlong flow: delegasyon ng user gamit ang authorization code at PKCE,
  machine-to-machine (M2M) gamit ang extension na client credentials, at ang EMA
  na pagpapalit ng identity assertion para sa isang access token.
- Tukuyin ang issuer, subject, at audience ng bawat token sa bawat flow, at
  ipaliwanag kung bakit magkakaiba ang audience ng ID token, ID-JAG, at access token.
  magkakaibang audience ang mga ito.
- Ihambing ang pagkakakilanlan ng serbisyo sa user na itinalaga sa pamamagitan ng enterprise
  identity provider (IdP).
- Matukoy kung hindi inaanunsyo ng authorization server ang isang extension, at bumalik
  sa pangunahing flow o maayos na mabigo.
- Buuin ang mga metadata URL para sa issuer na may path, ayon sa pagkakasunod-sunod na hinihingi ng MCP.
- Pangasiwaan ang authorization server na tumatangging mag-isyu ng refresh token,
  nang hindi humihingi ng mas malawak na access.
- Ihiwalay ang tatlong pagsusuri ng issuer: issuer ng metadata, issuer ng tugon sa awtorisasyon,
  at issuer ng access token.
- Panatilihin ang mga kredensyal ng kliyente ayon sa issuer ng authorization server, at magrehistro sa
  inirerekomendang pagkakasunod-sunod.

## Mga kailangan muna

Basahin ang mga seksyon tungkol sa OAuth ng [seguridad ng MCP](../../02-Security/README.md). Ipinapakita ng
[aralin tungkol sa Entra ID](../mcp-security-entra/README.md) at ng
[demo ng OAuth 2.0](../mcp-oauth2-demo/README.md) ang isang totoong tenant at isang Spring
authorization server. Hindi kailangan ang alinman sa mga ito sa lab na ito.

| Wika | Runtime | Naka-pin na SDK | Mga tagubilin |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusyon sa Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Wala; TypeScript `6.0.3` para sa build | [Solusyon sa TypeScript](solution/typescript/README.md) |
| HTTP | Anumang Markdown viewer | Wala | [Mga transcript](#run-the-lab) |

Hindi kailangan ng mga cloud resource, account, o network access. Pinapatakbo ng TypeScript
port ang pangunahing kontrata gamit ang parehong mga lokal na issuer. Hindi nito inuulit
ang bawat Python test; tingnan ang README nito.

Maglaan ng 60 hanggang 90 minuto.

## Kilalanin ang mga kalahok

| Kalahok | Identifier | Tungkulin |
| --- | --- | --- |
| Enterprise IdP | `https://idp.example.com` | Nagpapa-sign in sa mga user at nag-iisyu ng mga ID token at ID-JAG |
| MCP authorization server, tenant 1 | `https://auth.example.com/tenant1` | Nag-iisyu ng mga access token para sa parehong MCP server. May path ang issuer nito. |
| MCP authorization server, tenant 2 | `https://auth.example.com/tenant2` | Ginagamit lamang kapag lumipat ang notes server |
| MCP server A | `https://mcp.example.com/notes` | Mga tool para sa mga tala: `list_my_notes`, `create_note`, `index_stats` |
| MCP server B | `https://mcp.example.com/reports` | Tool para sa mga ulat: `nightly_summary` |
| Mga user | `00u-alice` (finance), `00u-bob` (sales) | Pinapahintulutan ng enterprise policy ang pagbasa at pagsulat para sa finance, at pagbasa lamang para sa sales |

Ang mga kliyente ay `notes-desktop` (isang desktop app kung saan nag-sign in ang user),
`notes-agent` (isang AI agent na ginagarantiyahan ng enterprise IdP), at dalawang serbisyo
na walang user: `notes-indexer` at `nightly-report-bot`.

## Tatlong paraan ng pagkuha ng access token

### Delegasyon ng user gamit ang authorization code at PKCE

Ito ang pangunahing MCP flow. Gumagamit si Alice ng desktop app. Ipinapadala ng app ang browser niya
sa MCP authorization server, kasama ang PKCE challenge
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) at isang `resource`
parameter ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) na tumutukoy sa
MCP server. Tungkol kay Alice ang access token na ibinabalik, at para ito sa server na iyon lamang.
sa server na iyon.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

Kapag `create_note` nagbalik `403 insufficient_scope`, pinapatakbo ng app ang
[step-up flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
at hinihingi ang pinagsamang saklaw ng hiniling nito dati at ng pinangalanan ng
challenge (SEP-2350). Tingnan ang [transcript 01](transcripts/01-user-delegation.md).

### Machine-to-machine gamit ang extension na client credentials

Walang user ang isang trabahong tumatakbo tuwing gabi. Pinatutunayan nito ang sarili nitong pagkakakilanlan gamit ang pirmadong client
assertion ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) at ginagamit nito ang
grant `client_credentials` . Walang browser o screen ng pahintulot.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

Tingnan ang [transcript 02](transcripts/02-client-credentials.md). Ipinapakita rin nito ang
`notes-indexer`, pangalawang serbisyong nagpapatotoo gamit ang client secret.

### Awtorisasyong pinamamahalaan ng enterprise

Nag-sign in na si Alice sa isang AI agent sa pamamagitan ng IdP ng kumpanya niya, kaya nasa agent ang ID token niya. Hinihiling ng agent sa IdP na ipagpalit ang ID token na iyon para sa isang
ID token para sa isang
Identity Assertion JWT Authorization Grant (ID-JAG) gamit ang pagpapalit ng token
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Pagkatapos, inihaharap nito
ang ID-JAG sa MCP authorization server gamit ang JWT bearer grant. Walang screen ng pahintulot na nakikita si Alice, at ang policy ng IdP ang nagpapasya kung ano ang maaaring gawin ng agent.
Walang nakikitang screen ng pahintulot si Alice, at ang policy ng IdP ang nagpapasya kung ano ang maaaring gawin ng agent.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

Tingnan ang [transcript 03](transcripts/03-enterprise-managed-authorization.md). Direktang ipinapadala ng
huling request nito ang ID-JAG sa MCP server, na tumatanggi rito.

## Basahin ang issuer at audience ng bawat token

### Mga issuer at audience sa pagpapalitan ng ID-JAG

Tatlong token, dalawang issuer, tatlong audience. Sa susunod na hop lamang valid ang bawat token.
Ang mga label ay ang mga totoong value ng claim mula sa fixture, at inihahambing ng isang test ang mga ito sa mga token na ipinadala sa wire.
at inihahambing ng isang test ang mga ito sa mga token na ipinadala sa wire.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- Ang **ID token**'ay may SSO client bilang audience (`notes-agent-sso`). Pinatutunayan nito
  na nag-sign in si Alice sa agent. Hindi ito magagamit saanman.
- Ang **ID-JAG**'ay may issuer ng MCP authorization server bilang audience. Sinasabi ng espesipikasyon ng EMA na ang token exchange
  ay dapat magkaroon ng `audience` "**MUST** issuer
  identifier ng Resource Authorization Server", at ang `resource`kung itinakda,
  "**MUST** ay dapat maging Resource Identifier ng MCP Server"
  ([seksyon 4 ng EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Ang **access token**'ay may MCP server bilang audience. Dapat itong
  "**MUST**" limitahan "sa MCP Server na tinukoy ng `resource` claim
  sa ID-JAG" (seksyon 5.1 ng EMA).

Tumatanggap lamang ang MCP server ng `at+jwt` mga token
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) mula sa sarili nitong
authorization server, na ito mismo ang audience. Kaya hindi ito kailanman tumatanggap ng
ID-JAG, kahit na si Alice ang subject ng dalawa.

### Mga issuer at audience sa kontrata ng client credentials

Sa M2M, ang kliyente mismo ang nag-iisyu ng assertion nito, at walang user saanman.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

Sinasabi ng extension na client credentials na ang `iss` at `sub` ng assertion ay ang
client ID, at ang `aud` nito ay ang issuer identifier ng authorization server, "bilang
nag-iisang value", hindi ang URL ng token endpoint
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Tinatanggihan ng fixture ang assertion na nakadirekta sa token endpoint, at
tinatanggihan din nito ang assertion na muling ginamit.

### Bawat token sa lab

| Token | Issuer (`iss`) | Subject (`sub`) | Audience (`aud`) | Kumikilos para sa | Sinusuri ng |
| --- | --- | --- | --- | --- | --- |
| Access token para sa delegasyon ng user | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Si Alice, sa pamamagitan ng `notes-desktop` | MCP server A |
| Client assertion | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Walang sinuman. Pinatutunayan nito ang pagkakakilanlan ng kliyente. | MCP authorization server |
| Access token para sa client credentials | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Ang serbisyo mismo | MCP server B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Si Alice, habang nagso-sign in sa agent | Ang agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Si Alice, sa pamamagitan ng `notes-agent` | MCP authorization server |
| EMA access token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Si Alice, sa pamamagitan ng `notes-agent` | MCP server A |

Tinatanggihan sa server A ang token para sa server B, gayundin ang token na may parehong server sa audience nito, token mula sa tenant 2, token na tumutukoy sa root issuer
at nag-expire na token. Bawat isa ay
`https://auth.example.com`bawat isa ay
`401 invalid_token`.

## Pagkakakilanlan ng serbisyo kumpara sa delegasyon ng user

Nilalaktawan ng dalawang extension ang browser, kaya madaling mapagkamalan ang mga ito. Ang pagkakaiba ay
kung tungkol kanino ang token. Dito, `notes-indexer` gumagamit ng client credentials at
`notes-agent` gumagamit ng EMA para sa parehong notes server.

| Tanong | Client credentials (pagkakakilanlan ng serbisyo) | Awtorisasyong pinamamahalaan ng enterprise (delegasyon ng user) |
| --- | --- | --- |
| Extension | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| Sino ang nagpapasimula nito | Isang naka-iskedyul na trabaho, na walang user | Si Alice, sa pamamagitan ng AI agent na kinasinkan niya |
| Sino ang gumagarantiya sa tumatawag | Ang kliyente mismo, gamit ang secret o pirmadong assertion | Ang enterprise IdP, gamit ang ID-JAG tungkol kay Alice |
| Grant sa MCP authorization server | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Pag-redirect ng browser | Wala | Wala. Hindi kailanman binibisita ng agent ang authorization endpoint ng MCP authorization server. |
| Access token `sub` | `notes-indexer`, ang kliyente | `00u-alice`, ang user |
| Access token `client_id` | `notes-indexer` | `notes-agent` |
| Access token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Sino ang naglilimita sa mga scope | Ang allowance ng authorization server para sa kliyenteng iyon (`notes:read`) | Policy ng IdP para sa grupo ng user, saka ang authorization server |
| `list_my_notes` (kumikilos para sa isang user) | 403 `user_delegation_required` | 200, kumikilos para sa `00u-alice` |
| `index_stats` (tool ng serbisyo) | 200, walang user: kumikilos ang serbisyo bilang sarili nito | 200, kumikilos para sa `00u-alice` |
| Refresh token | Wala. Humiling ng bagong token gamit ang parehong mga kredensyal. | Wala. Kumuha ng bagong ID-JAG mula sa IdP. |

Ang isang client credentials token ay may `sub` katumbas ng `client_id`. Itinuturing ito ng notes server bilang “walang user” at tinatanggihan ang mga tool na kumikilos para sa isang user. Isa itong patakaran ng server
sa lab na ito, hindi tuntunin ng extension. Ang server mo ang nagpapasya kung aling
mga tool ang maaaring tawagan ng serbisyo. Huwag kailanman hayaang kumilos bilang user ang isang client ID na nagkataong tumutugma sa
subject ng user; tumatanggi ang authorization server sa lab na ito na
magrehistro ng gayong client.
Patakaran

Ganoon din gumagana ang patakaran sa pamamagitan ng EMA. Nasa sales si Bob, kaya ibinibigay sa kanya ng IdP ang
`notes:read` lamang. Kapag `create_note` humihiling ng `notes:write`, nagpapaangat ng antas ang agent, ngunit read-only pa rin ang sinasabi ng IdP, at humihinto ang agent nang may
sa halip na sumubok muli.
`403 insufficient_scope` Makipagnegosasyon sa extension, at mag-fallback kapag wala ito

## Makipagnegosasyon sa extension, at mag-fallback kapag wala ito

Opsyonal ang mga extension: “Opsyonal ang mga extension at hindi kailanman aktibo bilang default”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Ipinapahayag ng bawat panig kung ano ang sinusuportahan nito:

- Inililista ng client ang extension sa bawat request na
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`nito. Ipinapakita ito ng
  mga transcript sa bawat `tools/call`.
- Para sa EMA, tinitingnan ng client ang metadata ng MCP authorization server para sa
  `urn:ietf:params:oauth:grant-profile:id-jag` sa
  `authorization_grant_profiles_supported` (seksyon 6 ng EMA), at ang metadata ng IdP para sa
  metadata para sa `urn:ietf:params:oauth:token-type:id-jag` sa
  `identity_chaining_requested_token_types_supported`.
- Para sa client credentials, inililista ng authorization server ang `client_credentials`
  sa `grant_types_supported`. Maaari ring ianunsyo ng MCP server ang extension sa
  mga `server/discover` kakayahan nito, na tinatawag ng extension na opsyonal ngunit
  inirerekomenda.

Kapag hindi sinusuportahan ng isang panig ang extension, “kailangang
mag-fallback ang panig na sumusuporta sa gawi ng pangunahing protocol o tanggihan ang request gamit ang
naaangkop na error kung mandatory ang extension”
([Maayos na pag-degrade](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Sinusubukan ng lab ang parehong resulta:

| Sitwasyon | Ginagawa ng client | Ibinibigay ang access |
| --- | --- | --- |
| Hindi inaanunsyo ng authorization server ang ID-JAG profile, at may fallback ang agent | Ginagamit ang pangunahing authorization code flow. Hindi nito kailanman tinatawagan ang IdP. | Pareho `notes:read` ang hihilingin sana nito |
| Ganoon din, pero kinakailangan ng agent ang EMA | Nagbubunga ng `ExtensionUnavailable` bago magpadala ng anumang token request | Wala |
| Hindi sinusuportahan ng authorization server ang `client_credentials` | Nagbubunga ng `ExtensionUnavailable`. Walang ipinapadalang kredensyal. | Wala |
| Hindi inaanunsyo ng MCP server ang client credentials extension | Gumagana pa rin: metadata ng authorization server ang nagpapasya | `reports:read` lamang |

Hindi kailanman nangangahulugan ang pag-fallback na humiling ng higit pa. Hinihiling ng fallback client ang mga
scope na tinukoy ng MCP server, hindi ang anumang maaaring pinahintulutan ng extension. Tingnan ang
[transcript 04](transcripts/04-extension-not-advertised.md).

## Hanapin ang metadata ng issuer na may path

May path ang issuer ng Tenant 1: `https://auth.example.com/tenant1`. May dalawang
paraan ng paglalagay ng `/.well-known/` pangalan sa URL na tulad nito:

- **Pagpasok sa path** inilalagay ang well-known na pangalan sa pagitan ng host at path.
- **Pagdaragdag sa path** idinadagdag ang well-known na pangalan pagkatapos ng path.

Para sa mga URL ng issuer na may mga bahagi ng path, “dapat **MUST** subukan ng mga client ang mga endpoint ayon sa sumusunod na
pagkakasunod-sunod ng prayoridad”
([Pagdiskubre ng authorization server](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadata ng OAuth 2.0 authorization server na may pagpasok sa path:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Pagdiskubre ng OpenID Connect na may pagpasok sa path:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Pagdiskubre ng OpenID Connect na may pagdaragdag sa path:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Para sa issuer na walang path, gaya ng IdP, sinusubukan ng client ang
`/.well-known/oauth-authorization-server` at pagkatapos ay ang
`/.well-known/openid-configuration` sa root.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

Maaaring ihatid ng fixture ang metadata ng tenant 1 sa alinman sa tatlong URL. Nagbibigay rin ito ng
pang-akit sa root ng host na nagsasaad ng issuer `https://auth.example.com`
at nag-aalok ng `notes:admin` scope. Humihinto ang client sa unang `200`, at hindi kailanman
hinihiling ang root URL; tinatanggihan din nito ang anumang dokumentong ang `issuer` ay hindi eksaktong
issuer na hinanap nito. Ayon sa espesipikasyon, kung magkaiba ang mga issuer,
“ang client **MUST NOT** gamitin ang metadata”. Binubuo ng MCP Python SDK ang kaparehong
listahan, at inihahambing ng isang pagsubok ang dalawa. Tingnan ang
[transcript 05](transcripts/05-pathful-issuer-discovery.md), kung saan ibinabalik ng unang dalawang
URL ang `404`.

## Huwag umasa sa refresh token

Ang [mga tuntunin sa refresh token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) ay nagbibigay sa mga client ng pahintulot, hindi ng garantiya. Maaaring "**MAY** magdagdag ang isang client ng
`offline_access` sa `scope` parameter kapag inililista ito ng authorization server sa
nito, at `scopes_supported`hindi dapat "**MUST NOT** ipagpalagay na ibibigay ang mga refresh token; nananatili sa AS ang pagpapasya”. Hindi dapat
SHOULD NOT "**ilista ng mga MCP server ang**" mga ito
`offline_access` sa metadata ng kanilang protektadong resource.

Inililista ng Tenant 1 ang `offline_access` at ang `refresh_token` grant, ngunit sa ganitong
sitwasyon, tumatanggi itong magbigay nito. Ibinibigay nito ang `notes:read` at inaalis ang
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

Hindi muling sumusubok ang client gamit ang mga dagdag na scope, at hindi ito nagpapadala ng refresh
request na wala itong token para rito. Kapag nag-expire ang access token, muling nag-a-authorize ito
gamit ang eksaktong mga scope na hiniling nito sa unang pagkakataon. Tingnan ang
[transcript 06](transcripts/06-refresh-token-declined.md).

May dalawang kaugnay na tuntuning umiiral sa buong lab:

- Hindi kailanman nagpapalawak ng scope ang refresh. Kung humihingi ng higit pa ang refresh request kaysa sa
  orihinal na grant, ibinabalik nito ang `invalid_scope`
  ([seksyon 6 ng RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  hindi maililipat ng refresh token ang sarili nito sa ibang resource, at isang beses lang magagamit ang bawat pinaikot na refresh
  token. Kung kailangan ng higit pang scope, kailangang humiling muli sa user.
- Walang kasamang refresh token ang mga EMA access token. “Hindi dapat
  magbalik ng Refresh Token ang authorization server” para sa isang ID-JAG, at nakakakuha ang client ng bagong
  ID-JAG kapag nag-expire ang access token
  ([seksyon 4.4.3 ng ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Suriin ang tatlong magkakaibang issuer

Lumilitaw ang “issuer” sa tatlong magkakahiwalay na pagsusuri, at pinipigilan ng bawat isa ang magkaibang
pag-atake:

| Pagsusuri | Ihambing | Sa | Tuntunin | Kapag hindi nagtugma |
| --- | --- | --- | --- | --- |
| Issuer ng metadata | `issuer` sa dokumento ng metadata | Ang issuer na pinagmulan ng URL na binuo mo | [seksyon 3.3 ng RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Huwag gamitin ang metadata |
| Issuer ng tugon sa authorization | `iss` sa redirect pabalik sa app mo | Ang issuer na pinadalhan mo ng user | [seksyon 2.4 ng RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Huwag i-redeem ang code, at huwag ipakita ang error |
| Issuer ng access token | `iss` claim sa token | Sariling authorization server ng MCP server | [seksyon 4 ng RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Pinipigilan ng ikalawang pagsusuri ang pag-atake ng mix-up, kung saan nililinlang ng isang malisyosong authorization server
ang app mo para ipadala rito ang code ng ibang server. Dapat "**MUST**
ilapat ng mga MCP client ang validation sa Seksyon 2.4 ng RFC 9207 bago ipadala ang
authorization code sa anumang token endpoint”, at dapat silang maghambing gamit ang simpleng string
comparison, nang walang pagbabago sa laki ng titik o pag-normalize ng trailing slash
([Pag-validate ng tugon sa authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` sa tugon | Aksyon ng client |
| --- | --- | --- |
| `true` | Nasa tugon | Ihambing sa naitalang issuer |
| `true` | Wala | Tanggihan ang tugon |
| `false` o wala | Nasa tugon | Ihambing sa naitalang issuer |
| `false` o wala | Wala | Magpatuloy |

Sinusubukan ng mga test ng lab ang bawat hanay ng talahanayang iyon laban sa
`validate_authorization_response_iss`MCP Python SDK, at tinitiyak nilang pinatitigil ng hindi pagtutugma ang
client bago ang anumang token request. May kaparehong
[mga pagsusuri ang TypeScript sample sa](../../02-Security/samples/cimd-dcr-auth/README.md) MCP security
at
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“dapat huminto ang hindi pagtutugma ng issuer bago ang pagpapalitan ng token”.

> [!WARNING]
> Hindi sinasabi ng subject ng token kung sino ang nag-isyu nito. Parehong tungkol sa
> ang ID-JAG at ang access token `00u-alice`. Laging suriin ang `iss`, `aud`, at ang `typ`
> mga ito nang magkasama; magtiwala lamang sa mga issuer na kinonpigurasyon mo.

## Magrehistro nang isang beses sa bawat authorization server

Dapat ang mga client na sumusuporta sa lahat ng opsyon ay "**SHOULD**" magrehistro sa ganitong pagkakasunod-sunod
([Pagpaparehistro ng client](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Paunang nakarehistrong impormasyon ng client para sa authorization server na iyon.
2. Dokumento ng Metadata ng Client ID (CIMD), kapag itinakda ito ng authorization server
   `client_id_metadata_document_supported`.
3. Dynamic Client Registration (DCR), na hindi na ginagamit at pinananatili para sa
   paatras na pagkakatugma.
4. Tanungin ang user.

Nasa authorization server na nag-isyu sa mga kredensyal ang mga ito. Dapat
"**MUST** iugnay ng mga client ang mga kredensyal na iyon sa partikular na authorization server
na nag-isyu sa mga ito, gamit bilang susi ang `issuer` identifier ng authorization server”, at
"**MUST NOT** muling gamitin ang mga kredensyal ng client mula sa ibang authorization server”
(kaparehong pahina, Pagbubuklod sa Authorization Server).

Sa [transcript 07](transcripts/07-client-registration.md), lumilipat ang notes server
mula tenant 1 patungong tenant 2. Hawak ng tatlong desktop client ang mga `notes-desktop`,
inilabas ng tenant 1, kaya walang nagpapadala nito sa tenant 2:

- Ginagamit ng CIMD client ang HTTPS client ID nito, na gumagana sa anumang authorization
  server na sumusuporta sa CIMD. Hindi nito kailanman tinatawagan ang endpoint ng pagpaparehistro.
- Tinatanggihan ang isang DCR client na hindi nagsasama ng `application_type` , dahil itinuturing ito ng OIDC
  bilang `web` at hindi maaaring gumamit ang isang `web` app ng loopback redirect URI. Dapat
  ang mga DCR client "**MUST** tumukoy ng naaangkop na `application_type`".
- Nagtagumpay ang isang DCR client na nagpapadala ng `application_type: "native"` , at iniimbak nito ang
  bagong client ID sa ilalim ng issuer ng tenant 2.

Hindi rin makakalikha ng service identity ang DCR. Ang authorization server sa
lab na ito ay nagpaparehistro lamang ng mga public client na may `authorization_code` at mga
`refresh_token` grant, at hindi maaaring magtakda ng sariling
`client_credentials`.

## Magpadala ng metadata ng request na masusuri ng server

Taglay ng bawat MCP request sa mga transcript ang `Mcp-Method` at mga `Mcp-Name`
header kasabay ng JSON-RPC body
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Sinusuri ng fixture MCP server ang token, saka tinatanggihan ang request kung hindi nagtutugma ang mga header nito
at body; HTTP ang tugon nito na `400` at JSON-RPC error na `-32020`, bago nito
patakbuhin ang anumang tool. Ipinapadala rin ng
client ang bersyon ng protocol at impormasyon ng client nito sa `_meta` bawat
request, dahil walang session na nakaaalala sa mga ito.

## Patakbuhin ang lab

Sundin ang [solusyon sa Python](solution/python/README.md) para mag-set up, pagkatapos ay patakbuhin ang
demo gamit ang `solution/python`:

```powershell
python -W error demo.py
```

Nagpapatakbo ang demo ng walong sitwasyon at nagpi-print ng isang JSON report. Ipinapakita ng mga naka-commit na HTTP
transcript ang kaparehong mga request sa wire:

| Transcript | Ano ang hahanapin |
| --- | --- |
| [01 Pagpapasa ng pahintulot ng user](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` sa redirect, pag-angat ng antas sa `notes:read notes:write` |
| [02 Mga kredensyal ng client](transcripts/02-client-credentials.md) | Pagpapatunay ng client, `sub` ay katumbas ng `client_id`, `403 user_delegation_required` |
| [03 Awtorisasyong pinamamahalaan ng enterprise](transcripts/03-enterprise-managed-authorization.md) | Pagpapalitan ng token `audience`, JWT bearer grant, tinanggihan ng MCP server ang ID-JAG |
| [04 Hindi inanunsyo ang extension](transcripts/04-extension-not-advertised.md) | Walang request sa IdP, nag-fallback sa authorization code flow |
| [05 Pagdiskubre ng issuer na may path](transcripts/05-pathful-issuer-discovery.md) | Dalawang `404` sagot, saka metadata sa ikatlong URL |
| [Tinanggihan ang refresh token](transcripts/06-refresh-token-declined.md) | `offline_access` hiniling, `notes:read` ipinagkaloob, muling pagpapahintulot |
| [Pagpaparehistro ng kliyente](transcripts/07-client-registration.md) | CIMD, isang tinanggihang kahilingan sa DCR, pagkatapos ay `application_type` `native` |

### Inaasahang output

Pinaikli rito ang ulat: may ilang key na hindi isinama, at bawat halagang ipinapakita
ay eksaktong tumutugma sa demo. Sinusuri ng isang test ang block na ito laban sa `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## I-verify ang asal

Mula sa `solution/python`, patakbuhin:

```powershell
python -W error -m pytest -q
```

Asahan ang 33 test na pumasa. Nagtatapos ang bawat test sa isang audit na nagbabasa ng log ng kahilingan,
bineberipika ang bawat token na inilabas o tinanggap, at sinusuri ito batay sa
mga limitasyong mula sa configuration: ang mga scope na tinutukoy ng bawat MCP server, ang allowance ng bawat
serbisyo, at ang patakaran ng IdP para sa bawat grupo. Sinusuri rin ang refresh
batay sa grant na pinagmulan nito. Kaya walang test na makapapasa kung palihim na pinalalawak ng isang flow ang
access, at pinatutunayan ng isang meta-test na nahuhuli ng audit ang bawat uri ng pagpapalawak.

| Pamantayan | Test |
| --- | --- |
| Tumutugma sa mga totoong token ang mga issuer at audience sa diagram ng palitan ng ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Tumutugma sa mga totoong token ang mga issuer at audience sa diagram ng kontrata para sa client credentials | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tumutugma sa mga fixture ang talahanayan ng service identity laban sa user delegation | `test_c2_service_identity_versus_user_delegation_table` |
| Lokal na metadata lang, at naka-disable ang mga socket | `test_c3_all_metadata_comes_from_local_fixtures` |
| Pathful issuer: paglalagay muna, saka pagdaragdag, ayon sa pagkakasunod-sunod ng SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Tinatanggihan ng authorization server ang refresh token, at muling nagpapahintulot ang kliyente gamit ang parehong mga scope | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| User delegation gamit ang PKCE at `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tatlong magkakaibang audience, at hindi kailanman tumatanggap ng ID-JAG ang MCP server | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Tinatanggihan ang token na may maling audience | `test_wrong_audience_token_rejected` |
| Fallback kapag hindi inaanunsyo ang EMA | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Hindi sinusuportahan ang client credentials | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` tinatanggihan ang hindi pagtutugma bago ang kahilingan para sa token | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Magkakaiba ang tatlong pagsusuri sa issuer | `test_three_issuer_checks_are_distinct` |
| Hindi kailanman pinalalawak ng refresh ang scope | `test_refresh_never_broadens_scope` |
| Nagre-renew ang EMA gamit ang bagong ID-JAG, hindi refresh token | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Tinatanggihan ng authorization server ang mga maling ID-JAG: maling `aud`, `resource`, `client_id`, `typ`, o signing key; nag-expire na; walang subject; o may scope na lampas sa ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| Inilalapat ng IdP ang patakaran ng grupo at ang mga tuntunin sa audience sa palitan ng token | `test_idp_enforces_policy_on_token_exchange` |
| Nananatili sa allowance ng bawat serbisyo ang client credentials | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Tinatanggihan ng parehong token endpoint ang maraming paraan ng pagpapatotoo ng kliyente gamit ang HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` at `Mcp-Name` dapat tumugma sa body | `test_mcp_request_headers_must_match_body` |
| Mga kredensyal na ini-index ayon sa issuer | `test_credentials_keyed_by_issuer_after_server_moves` |
| Pagkakasunod-sunod ng pagpaparehistro, CIMD, at DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Gumagana ang mga provider ng MCP Python SDK laban sa mga fixture | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Nahuhuli ng audit ang pagpapalawak | `test_audit_detects_each_kind_of_broadening` |
| Tumutugma sa mga fixture ang mga transcript at ang README na ito | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Ang [TypeScript port](solution/typescript/README.md) ay nagpapatakbo ng mga test gamit ang
parehong audit. Mula sa `solution/typescript`, patakbuhin `npm ci`, `npm run build`, at
`npm test`. Sinasaklaw ng mga ito ang tatlong audience, ang pagtanggi sa maling audience, ang
fallback at ang malinis na pagkabigo nito, ang hindi pagtutugma sa RFC 9207, ang tinanggihang `iss` refresh token, pag-discover ng pathful issuer, at mga kredensyal na ini-index ayon sa issuer.
at mga kredensyal na ini-index ayon sa issuer.

## Subukan ito sa totoong tenant

Para ulitin ang lab gamit ang totoong identity provider, tingnan muna ang inilathala nitong
metadata. Hanapin ang `authorization_grant_profiles_supported` sa MCP
authorization server at ang `identity_chaining_requested_token_types_supported`
sa IdP. Kung wala ang alinman, hindi sinusuportahan ng provider ang EMA at dapat mag-fallback ang iyong
kliyente gaya ng nasa transcript 04. Pagkatapos, ihambing ang mga na-decode na token
sa talahanayan sa [Bawat token sa lab](#every-token-in-the-lab).

> [!NOTE]
> Hindi pa nasusubukan ang lab na ito sa Microsoft Entra ID, Okta, o iba pang
> hosted IdP. Hindi pa nabeberipika rito kung naglalabas ang isang partikular na provider ng mga ID-JAG, at kung anong mga claim ang kasama rito.
> **HINDI NABEberipika** rito. Ipinapakita ng [aralin sa Entra ID](../mcp-security-entra/README.md)
> ang gumaganang setup ng user delegation gamit ang totoong tenant.

## Mga hindi nabeberipika ng lab na ito

Hindi saklaw ng mga isinagawang test ang mga ito, at minarkahan ang bawat isa bilang **HINDI NABEberipika**:

- Ang asal ng mga totoong identity provider, kabilang ang Microsoft Entra ID at Okta.
- Totoong networking at TLS. Mga function call na isinasagawa sa loob ng proseso ang lahat ng kahilingan.
- Mga bahagi ng Python lab na hindi inuulit ng TypeScript port, gaya ng
  mga test ng SDK provider at pagpaparehistro ng CIMD at DCR. Nakatala ang mga ito sa README nito.
- Pag-lint ng Markdown at pag-render ng Mermaid ng README na ito.
- Ganap na pagsunod ng MCP server. Sumasagot lang ang fixture `tools/call` server.
  Ang capabilities object nito ang dadalhin ng isang resulta ng `server/discover` ,
  ngunit hindi nito ibinibigay ang paraang `server/discover` .
- Mga SAML assertion o refresh token ng IdP bilang subject sa palitan ng token.
- Pamamahala ng production key. Gumagawa ng mga pansamantalang key ang mga fixture sa pagsisimula.

## Kaugnayan nito sa iba pang aralin

- [Seguridad ng MCP](../../02-Security/README.md) ipinakikilala ang OAuth para sa MCP at may
  halimbawang TypeScript para sa CIMD at DCR.
- [Entra ID](../mcp-security-entra/README.md) nag-iisyu ng mga pangkalahatang Entra access
  token para sa user delegation. Hindi nito ipinapakita ang palitan ng ID-JAG.
- [Demo ng OAuth 2.0](../mcp-oauth2-demo/README.md) nagpapatakbo ng Spring authorization
  server gamit ang `client_credentials`. Nauna ito sa kontrata ng
  extension ng client credentials, gaya ng audience ng client assertion.

## Pinagmulan ng mga sanggunian

Sinuri noong 2026-12-03 batay sa mga pahinang inilathala sa ibaba. Nakalista ang dalawang extension ng authorization bilang
mga **Stable** sa
[pangkalahatang-ideya ng mga extension](https://modelcontextprotocol.io/extensions/overview).

### Mga normatibong sanggunian

| Paksa | Sanggunian | Katayuan |
| --- | --- | --- |
| EMA: pagpapalitan ng token `audience` at `resource` (DAPAT), audience ng access token (DAPAT), pag-discover sa pamamagitan ng `authorization_grant_profiles_supported` | [Pangkalahatang-ideya ng EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Espesipikasyon ng EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) mga seksiyon 4, 5.1, 6 | SEP-990, Stable |
| Format ng ID-JAG, `typ` `oauth-id-jag+jwt`, walang refresh token (HINDI DAPAT), metadata ng IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) mga seksiyon 4.4.1, 4.4.3, 7 | Internet-Draft ng IETF |
| Client credentials: assertion `iss`, `sub`, at `aud` (issuer lang), kakayahan ng kliyente sa `_meta`, opsyonal na anunsiyo ng server | [Client Credentials ng OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [Espesipikasyon 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Stable |
| Opsyonal ang mga extension; mag-fallback o tumanggi kapag hindi sinusuportahan | [Pangkalahatang-ideya ng mga extension](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Kasalukuyan |
| Pagkakasunod-sunod ng pag-discover ng pathful issuer (DAPAT), eksaktong issuer sa metadata (DAPAT) | [Pag-discover ng authorization server](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAAARI), huwag magpalagay na may refresh token (HINDI DAPAT), wala sa resource metadata (HINDI DAPAT) | [Mga refresh token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Humihiling ang step-up ng pinagsamang mga scope | [Daloy ng step-up authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Pagpapatunay ng `iss` tugon ng authorization (DAPAT), walang normalisasyon (HINDI DAPAT) | [Pagpapatunay ng tugon ng authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Pagkakasunod-sunod ng pagpaparehistro (DAPAT), `application_type` (DAPAT), mga kredensyal na ini-index ayon sa issuer (DAPAT) | [Pagpaparehistro ng kliyente](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; hindi na ginagamit ang DCR |
| Hindi mapalalawak ng refresh ang scope | [RFC 6749 seksiyon 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Pagtutugma ng mga URL ng metadata at issuer | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) mga seksiyon 3.1 at 3.3 | RFC |
| Access token `typ` `at+jwt` at `iss` at `aud` mga pagsusuri | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) seksyon 4 | RFC |
| Palitan ng token, JWT bearer grant at client assertions, PKCE, mga resource indicator, metadata ng protektadong resource | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Gawi sa lab, hindi espesipikasyon

- Ang `user_delegation_required` error at ang tuntuning hindi maaaring
  tumawag sa mga tool ng user ang mga service token ay patakaran ng server sa lab na ito.
- Mga setting ng fixture ang patakaran ng grupo ng IdP, mga allowance ng scope para sa bawat serbisyo, at ang
  pagpili ng authorization server na alisin ang `offline_access` .
- Isang ligtas na
  gawi ang muling pagpapahintulot gamit ang parehong mga scope matapos tanggihan ang refresh token; sumusunod ito sa naunang HINDI DAPAT. Hindi tinutukoy ng espesipikasyon
  kung ano ang susunod na gagawin ng kliyente.
- Mga pagpapatibay sa seguridad ang pagtanggi sa client ID na tumutugma sa isang user subject, pagtanggi sa mga assertion na na-replay, at paglilimita sa tagal ng assertion sa 300 segundo.
  Mga pagpapatibay sa seguridad.
  Mga pagpapatibay sa seguridad.
- `X-Fixture-User` ang kumakatawan sa isang browser session. Gumagamit ang mga totoong authorization server ng
  cookies at pahina ng pag-sign in.

Bumalik sa [Mga advanced na paksa](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->