# Kdo vydal tento token a pro koho je určen?

> Tato lekce se zaměřuje na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Každý přístupový token odpovídá na dvě otázky: kdo ho vydal a pro koho je určen. V
této laboratoři spustíte vedle sebe tři způsoby získání tokenu pro server MCP
vůči místním testovacím datům. Pak u každého tokenu přečtete jeho vydavatele (`iss`), subjekt
(`sub`), a cílovou skupinu (`aud`), a uvidíte, jak servery odmítají tokeny, které
odpovídají na kteroukoli otázku nesprávně.

Představte si kancelářskou budovu. **Odznak návštěvníka** představuje delegování uživatele: recepce
ho vytiskne pro jednoho hosta, na jedno patro, poté co se host přihlásí. **Dodávková
průjezdní** karta představuje přihlašovací údaje klienta: umožní vjezd vozidlu, ale za ním nestojí žádná osoba
, takže nemůže otevřít ničí kancelář. **Zaměstnanecký odznak** vydaný centrálou
je Enterprise-Managed Authorization (EMA): centrála se zaručuje za
zaměstnance a místní recepce vymění tento dopis za průkaz do patra. Nikdo
nepoužívá dopis centrály k přímému otevření dveří.

Laboratoř pokrývá dvě stabilní rozšíření autorizace, jednu změnu způsobu, jakým klienti
vyhledávají metadata, a kontroly bránící zneužití tokenů:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabilní)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabilní)
- [Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  pro vydavatele s cestou (SEP-2351)
- [Refresh tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  které autorizační server může odmítnout vydat (SEP-2207)
- Kontroly vydavatele v odpovědi autorizace
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), a přihlašovací údaje klienta
  uchovávané pro každého vydavatele

> [!IMPORTANT]
> Vše zde jsou výuková testovací data. Poskytovatel identity, autorizační
> servery a servery MCP jsou objekty Pythonu, které podepisují tokeny jednorázovými
> klíči ES256 a pevně nastavenými hodinami. Požadavky nikdy neopustí proces. Nekopírujte tato
> testovací data do produkce. Místo toho použijte svého poskytovatele identity a MCP SDK.

## Cíle výuky

- Nakreslete tři postupy: delegování uživatele pomocí autorizačního kódu a PKCE,
  komunikaci mezi stroji (M2M) pomocí rozšíření přihlašovacích údajů klienta a výměnu
  identity assertion za přístupový token.
- Uveďte vydavatele, subjekt a cílovou skupinu každého tokenu v každém postupu a
  vysvětlete, proč mají ID token, ID-JAG a přístupový token tři
  různé cílové skupiny.
- Rozlište identitu služby od uživatele delegovaného prostřednictvím podnikového
  poskytovatele identity (IdP).
- Rozpoznejte, když autorizační server neoznamuje rozšíření, a vraťte se
  k základnímu postupu nebo korektně selžte.
- Sestavte adresy URL metadat pro vydavatele s cestou v pořadí vyžadovaném MCP.
- Ošetřete situaci, kdy autorizační server odmítne vydat obnovovací token,
  aniž byste žádali o vyšší přístupová oprávnění.
- Rozlište tři kontroly vydavatele: vydavatele v metadatech, vydavatele v odpovědi
  autorizace a vydavatele přístupového tokenu.
- Uchovávejte přihlašovací údaje klienta podle vydavatele autorizačního serveru a registrujte je v
  doporučeném pořadí.

## Předpoklady

Přečtěte si části o OAuth v dokumentaci [Zabezpečení MCP](../../02-Security/README.md).
[Lekce Entra ID](../mcp-security-entra/README.md) a
[Ukázka OAuth 2.0](../mcp-oauth2-demo/README.md) představují skutečného tenanta a server autorizace Spring. Tato
laboratoř nepotřebuje ani jedno.

| Jazyk | Runtime | Připnutá SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Řešení v Pythonu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Žádné; TypeScript `6.0.3` pro sestavení | [Řešení v TypeScriptu](solution/typescript/README.md) |
| HTTP | Libovolný prohlížeč Markdownu | Žádné | [Přepisy](#run-the-lab) |

Nejsou potřeba žádné cloudové prostředky, účty ani přístup k síti. Port TypeScriptu
implementuje základní kontrakt se stejnými místními vydavateli. Neopakuje
všechny testy v Pythonu; viz README.

Vyhraďte si 60 až 90 minut.

## Seznamte se se zúčastněnými stranami

| Strana | Identifikátor | Role |
| --- | --- | --- |
| Podnikový IdP | `https://idp.example.com` | Přihlašuje uživatele a vydává ID tokeny a ID-JAG |
| Autorizační server MCP, tenant 1 | `https://auth.example.com/tenant1` | Vydává přístupové tokeny pro oba servery MCP. Jeho vydavatel obsahuje cestu. |
| Autorizační server MCP, tenant 2 | `https://auth.example.com/tenant2` | Používá se pouze při přesunu serveru poznámek |
| Server MCP A | `https://mcp.example.com/notes` | Nástroje pro poznámky: `list_my_notes`, `create_note`, `index_stats` |
| Server MCP B | `https://mcp.example.com/reports` | Nástroj pro sestavy: `nightly_summary` |
| Uživatelé | `00u-alice` (finance), `00u-bob` (sales) | Podniková zásada umožňuje financím čtení a zápis, prodejnímu oddělení pouze čtení |

Klienti jsou `notes-desktop` (desktopová aplikace, do které se uživatel přihlásí),
`notes-agent` (AI agent, za kterého se zaručuje podnikový IdP), a dvě služby
bez uživatele: `notes-indexer` a `nightly-report-bot`.

## Tři způsoby získání přístupového tokenu

### Delegování uživatele pomocí autorizačního kódu a PKCE

Toto je základní postup MCP. Alice používá desktopovou aplikaci. Aplikace odešle její prohlížeč
k autorizačnímu serveru MCP s výzvou PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) a `resource`
parametr ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) určující
server MCP. Vrácený přístupový token se vztahuje k Alici a je určen pro tento jediný
server.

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

Když `create_note` vrátí `403 insufficient_scope`, aplikace spustí postup
[pro zvýšení oprávnění](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
a požádá o sjednocení toho, o co požádala předtím, a toho, co výzva
uvádí (SEP-2350). Viz [přepis 01](transcripts/01-user-delegation.md).

### Komunikace mezi stroji pomocí rozšíření přihlašovacích údajů klienta

Noční úloha nemá uživatele. Prokazuje vlastní identitu podepsaným tvrzením klienta
assertion ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) a používá
rozšíření `client_credentials` grantu. Neexistuje prohlížeč ani obrazovka souhlasu.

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

Viz [přepis 02](transcripts/02-client-credentials.md). Ukazuje také
`notes-indexer`, druhou službu ověřující se tajným klíčem klienta.

### Podniková spravovaná autorizace

Alice se už přihlásila k AI agentovi prostřednictvím IdP své společnosti, takže agent
má její ID token. Agent požádá IdP, aby tento ID token vyměnil za
JWT autorizační grant s tokenem identity (ID-JAG) pomocí výměny tokenu
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Poté předá
ID-JAG autorizačnímu serveru MCP pomocí grantu nosiče JWT. Alice neuvidí
obrazovku souhlasu a zásady IdP určují, co agent smí dělat.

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

Viz [přepis 03](transcripts/03-enterprise-managed-authorization.md). Jeho
poslední požadavek posílá ID-JAG přímo serveru MCP, který jej odmítne.

## Přečtěte si vydavatele a cílovou skupinu každého tokenu

### Vydavatelé a cílové skupiny při výměně ID-JAG

Tři tokeny, dva vydavatelé, tři cílové skupiny. Každý token platí pouze pro
další krok. Popisky jsou skutečné hodnoty claimů z testovacích dat a test
je porovnává s tokeny přenášenými po síti.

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

- Člen **ID token**'má jako cílovou skupinu klienta SSO (`notes-agent-sso`). Prokazuje, že
  se Alice přihlásila k agentovi. Nikde jinde není použitelný.
- Člen **ID-JAG**'má jako cílovou skupinu vydavatele autorizačního serveru MCP. Specifikace EMA
  stanoví, že výměna tokenu `audience` "**MUSÍ** být identifikátorem vydavatele
  Resource Authorization Server“ a `resource`, pokud je nastavena,
  "**MUSÍ** být identifikátorem prostředku serveru MCP“
  ([oddíl 4 EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Člen **přístupový token**'má jako cílovou skupinu server MCP. Autorizační server
  "**MUSÍ**" omezit jej „na server MCP identifikovaný `resource` claimem
  v ID-JAG“ (oddíl 5.1 EMA).

Server MCP přijímá pouze `at+jwt` tokeny
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) od vlastního
autorizačního serveru, přičemž cílovou skupinou je on sám. Proto nikdy nepřijímá
ID-JAG, přestože Alice je subjektem obou.

### Vydavatelé a cílové skupiny v kontraktu přihlašovacích údajů klienta

V M2M klient vydává vlastní tvrzení a nikde není žádný uživatel.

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

Rozšíření přihlašovacích údajů klienta říká, že `iss` a `sub` jsou
ID klienta a jeho `aud` je identifikátor vydavatele autorizačního serveru „jako
jediná hodnota“, nikoli URL koncového bodu tokenu
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Testovací prostředí odmítá tvrzení adresované koncovému bodu tokenu a také
odmítá opakovaně použitá tvrzení.

### Každý token v laboratoři

| Token | Vydavatel (`iss`) | Subjekt (`sub`) | Cílová skupina (`aud`) | Jedná jménem | Ověřuje |
| --- | --- | --- | --- | --- | --- |
| Přístupový token delegování uživatele | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice prostřednictvím `notes-desktop` | serveru MCP A |
| Tvrzení klienta | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Nikdo. Prokazuje identitu klienta. | Autorizační server MCP |
| Přístupový token přihlašovacích údajů klienta | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Samotná služba | server MCP B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice při přihlášení k agentovi | Agent |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice prostřednictvím `notes-agent` | autorizačního serveru MCP |
| Přístupový token EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice prostřednictvím `notes-agent` | serveru MCP A |

Token určený pro server B je odmítnut serverem A, stejně jako token, který má v cílové skupině oba
servery, token od tenanta 2, token uvádějící kořenového vydavatele
`https://auth.example.com`, a token s prošlou platností. Každý z nich vrací
`401 invalid_token`.

## Identita služby versus delegování uživatele

Obě rozšíření vynechávají prohlížeč, takže je snadné si je splést. Rozdíl spočívá v
tom, koho se token týká. Zde `notes-indexer` používá přihlašovací údaje klienta a
`notes-agent` používá EMA vůči stejnému serveru poznámek.

| Otázka | Přihlašovací údaje klienta (identita služby) | Podniková spravovaná autorizace (delegování uživatele) |
| --- | --- | --- |
| Rozšíření | `io.modelcontextprotocol/oauth-client-credentials` (Stabilní) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabilní) |
| Kdo zahajuje | Naplánovaná úloha, bez přítomnosti uživatele | Alice prostřednictvím AI agenta, ke kterému se přihlásila |
| Kdo se zaručuje za volajícího | Sám klient, tajným klíčem nebo podepsaným tvrzením | Podnikový IdP pomocí ID-JAG o Alici |
| Grant na autorizačním serveru MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Přesměrování prohlížeče | Žádné | Žádné. Agent nikdy nenavštíví autorizační koncový bod autorizačního serveru MCP. |
| Přístupový token `sub` | `notes-indexer`, klient | `00u-alice`, uživatel |
| Přístupový token `client_id` | `notes-indexer` | `notes-agent` |
| Přístupový token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Kdo omezuje rozsahy oprávnění | Povolení autorizačního serveru pro daného klienta (`notes:read`) | Zásady IdP pro skupinu uživatele a poté autorizační server |
| `list_my_notes` (jedná jménem uživatele) | 403 `user_delegation_required` | 200, jedná jménem `00u-alice` |
| `index_stats` (nástroj služby) | 200, žádný uživatel: služba jedná sama za sebe | 200, jednající jménem `00u-alice` |
| Obnovovací token | Žádný. Vyžádejte si nový token se stejnými přihlašovacími údaji. | Žádný. Získejte od IdP nový ID-JAG. |

Token s přihlašovacími údaji klienta má `sub` rovno `client_id`. Server s poznámkami
to považuje za „žádného uživatele“ a odmítá nástroje, které jednají jeho jménem. To je zásada serveru
v tomto laboratorním cvičení, nikoli pravidlo rozšíření. Váš server rozhoduje, které
nástroje může služba volat. Nikdy nedovolte, aby ID klienta, které náhodou odpovídá
předmětu uživatele, jednalo jako tento uživatel; autorizační server v tomto cvičení odmítá
zaregistrovat takového klienta.

Zásady fungují stejně i přes EMA. Bob pracuje v prodeji, takže mu IdP udělí
`notes:read` pouze. Když `create_note` požádá o `notes:write`, agent přejde
výš, IdP stále povoluje jen čtení a agent skončí s
`403 insufficient_scope` místo opakování pokusu.

## Vyjednání rozšíření a záložní postup, když chybí

Rozšíření jsou volitelná: „Rozšíření jsou volitelná a ve výchozím nastavení nikdy nejsou aktivní“
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Každá strana uvede, co podporuje:

- Klient uvádí rozšíření v každém požadavku v
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. Přepisy
  ukazují rozšíření v každém `tools/call`.
- U EMA klient kontroluje metadata autorizačního serveru MCP, zda obsahují
  `urn:ietf:params:oauth:grant-profile:id-jag` v části
  `authorization_grant_profiles_supported` (části 6 EMA), a metadata IdP, zda obsahují
  v metadatech `urn:ietf:params:oauth:token-type:id-jag` v
  `identity_chaining_requested_token_types_supported`.
- U přihlašovacích údajů klienta autorizační server uvádí `client_credentials`
  v `grant_types_supported`. Server MCP může rozšíření také inzerovat ve svých
  schopnostech `server/discover` , které rozšíření označuje za volitelné, ale
  doporučené.

Když některá ze stran rozšíření nepodporuje, „podporující strana musí
buď přejít zpět k chování základního protokolu, nebo požadavek odmítnout s
příslušnou chybou, pokud je rozšíření povinné“
([Bezproblémové omezení funkcí](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratorní cvičení testuje oba výsledky:

| Situace | Co udělá klient | Přístup udělen |
| --- | --- | --- |
| Autorizační server neinzeruje profil ID-JAG a agent má záložní postup | Použije základní tok autorizačního kódu. Nikdy nevolá IdP. | Stejné `notes:read` o co by požádal |
| Stejné, ale agent vyžaduje EMA | Vyvolá `ExtensionUnavailable` ještě před odesláním jakéhokoli požadavku na token | Nic |
| Autorizační server nepodporuje `client_credentials` | Vyvolá `ExtensionUnavailable`. Nepošlou se žádné přihlašovací údaje. | Nic |
| Server MCP neinzeruje rozšíření pro přihlašovací údaje klienta | Stále funguje: rozhodují metadata autorizačního serveru | `reports:read` pouze |

Návrat k záložnímu postupu nikdy neznamená žádat o více. Klient používající záložní postup požaduje
rozsahy oprávnění určené serverem MCP, nikoli cokoli, co by rozšíření mohlo povolit. Viz
[přepis 04](transcripts/04-extension-not-advertised.md).

## Vyhledání metadat vydavatele s cestou

Vydavatel tenanta 1 má cestu: `https://auth.example.com/tenant1`. Existují dva
způsoby, jak vložit `/.well-known/` název do takové adresy URL:

- **Vložení do cesty** umístí známý název mezi hostitele a cestu.
- **Připojení k cestě** přidá známý název za cestu.

U adres URL vydavatele s komponentami cesty „klienti **MUSÍ** zkoušet koncové body v následujícím
pořadí priorit“
([Vyhledávání autorizačního serveru](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadata autorizačního serveru OAuth 2.0 s vložením do cesty:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Vyhledávání OpenID Connect s vložením do cesty:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Vyhledávání OpenID Connect s připojením k cestě:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

U vydavatele bez cesty, jako je IdP, klient zkouší
`/.well-known/oauth-authorization-server` a poté
`/.well-known/openid-configuration` v kořenové cestě.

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

Testovací přípravek může poskytovat metadata tenanta 1 na kterékoli ze tří adres URL. Také
poskytuje na kořeni hostitele návnadu, která uvádí vydavatele `https://auth.example.com`
a nabízí rozsah oprávnění `notes:admin` . Klient skončí u prvního `200`, nikdy
nepožádá o kořenovou adresu URL a odmítne každý dokument, jehož `issuer` není přesně
vydavatel, kterého vyhledal. Specifikace říká, že pokud se vydavatelé liší,
„klient **NESMÍ** metadata použít“. MCP Python SDK sestaví stejný
seznam a test tyto dva seznamy porovná. Viz
[přepis 05](transcripts/05-pathful-issuer-discovery.md), kde první dvě
adresy URL vracejí `404`.

## Nespoléhejte na obnovovací token

Pravidla pro [obnovovací tokeny](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) udělují klientům oprávnění, nikoli záruku. Klient "**MŮŽE** přidat
`offline_access` do parametru `scope` když autorizační server uvádí
je v `scopes_supported`, a "**NESMÍ** předpokládat, že obnovovací tokeny budou
vydány; AS si ponechává právo rozhodnout“. Servery MCP "**BY NEMĚLY**" uvádět
`offline_access` ve svých metadatech chráněného prostředku.

Tenant 1 uvádí `offline_access` a grant `refresh_token` , ale v tomto
scénáři se rozhodne žádný nevydat. Udělí `notes:read` a vynechá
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

Klient neopakuje požadavek s dalšími rozsahy oprávnění a neposílá požadavek
na obnovu, pro který nemá token. Po vypršení platnosti přístupového tokenu provede autorizaci znovu
přesně se stejnými rozsahy oprávnění, o jaké požádal poprvé. Viz
[přepis 06](transcripts/06-refresh-token-declined.md).

V celém laboratorním cvičení platí dvě související pravidla:

- Obnova nikdy nerozšiřuje rozsah oprávnění. Požadavek na obnovu, který žádá o více než
  původní grant, je odmítnut `invalid_scope`
  ([v části 6 RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  obnovovací token nelze přesunout k jinému prostředku a každý otočený obnovovací
  token lze použít jen jednou. O větší rozsah oprávnění je vždy nutné znovu požádat uživatele.
- Přístupové tokeny EMA se nevydávají s obnovovacím tokenem. Autorizační server
  „BY NEMĚL vracet obnovovací token“ pro ID-JAG a klient získá nové
  ID-JAG po vypršení platnosti přístupového tokenu
  ([část 4.4.3 ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Kontrola tří různých vydavatelů

„Vydavatel“ se objevuje ve třech samostatných kontrolách a každá z nich zastavuje jiný
útok:

| Kontrola | Porovnání | S | Pravidlo | Při neshodě |
| --- | --- | --- | --- | --- |
| Vydavatel metadat | `issuer` v dokumentu metadat | Vydavatel použitý k sestavení adresy URL | [část 3.3 RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Metadata nepoužívejte |
| Vydavatel v autorizační odpovědi | `iss` v přesměrování zpět do vaší aplikace | Vydavatel, ke kterému jste uživatele přesměrovali | [část 2.4 RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Nevyměňujte autorizační kód a nezobrazujte chybu |
| Vydavatel přístupového tokenu | `iss` claim v tokenu | Vlastní autorizační server serveru MCP | [část 4 RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Druhá kontrola zastavuje útok záměny, při němž škodlivý autorizační server
přiměje vaši aplikaci, aby mu odeslala kód jiného serveru. Klienti MCP "**MUSÍ**
provést validaci podle části 2.4 RFC 9207 před odesláním
autorizačního kódu na jakýkoli koncový bod tokenu“ a porovnávat pomocí prostého porovnání řetězců
, bez převodu velikosti písmen nebo normalizace koncového lomítka
([Ověření autorizační odpovědi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` v odpovědi | Akce klienta |
| --- | --- | --- |
| `true` | Přítomen | Porovnat se zaznamenaným vydavatelem |
| `true` | Chybí | Odmítnout odpověď |
| `false` nebo chybí | Přítomen | Porovnat se zaznamenaným vydavatelem |
| `false` nebo chybí | Chybí | Pokračovat |

Testy laboratorního cvičení ověřují každý řádek této tabulky v MCP Python SDK
`validate_authorization_response_iss`a kontrolují, zda neshoda zastaví
klienta před jakýmkoli požadavkem na token. Ukázka v TypeScriptu v
[zabezpečení MCP](../../02-Security/samples/cimd-dcr-auth/README.md) obsahuje stejné
kontroly v
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
„nesoulad vydavatele musí zastavit proces před výměnou tokenu“.

> [!WARNING]
> Předmět tokenu neříká, kdo ho vydal. ID-JAG i přístupový
> token se vztahují k `00u-alice`. Vždy kontrolujte `iss`, `aud`a `typ`
> společně a důvěřujte pouze vydavatelům, které jste nakonfigurovali.

## Registrace jednou pro každý autorizační server

Klienti podporující všechny možnosti "**BY MĚLI**" provádět registraci v tomto pořadí
([Registrace klienta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Předem zaregistrované informace o klientovi pro daný autorizační server.
2. Dokument metadat ID klienta (CIMD), pokud autorizační server nastaví
   `client_id_metadata_document_supported`.
3. Dynamická registrace klienta (DCR), která je zastaralá a zachována kvůli
   zpětné kompatibilitě.
4. Zeptejte se uživatele.

Přihlašovací údaje patří autorizačnímu serveru, který je vydal. Klienti
"**MUSÍ** přiřadit tyto přihlašovací údaje ke konkrétnímu autorizačnímu serveru, který je
vydal, a identifikovat je pomocí jeho `issuer` identifikátoru“ a
"**NESMÍ** znovu použít přihlašovací údaje klienta z jiného autorizačního serveru“
(na stejné stránce, Vazba na autorizační server).

V [přepisu 07](transcripts/07-client-registration.md), server s poznámkami
přechází z tenanta 1 na tenanta 2. Tři desktopoví klienti mají `notes-desktop`,
vydané tenantem 1, takže je žádný z nich nepošle tenantovi 2:

- Klient CIMD používá své HTTPS ID klienta, které funguje u libovolného autorizačního
  serveru podporujícího CIMD. Nikdy nevolá koncový bod registrace.
- Klient DCR, který vynechá `application_type` , je odmítnut, protože OIDC
  to považuje za `web` a aplikace `web` nemůže použít URI přesměrování se zpětnou smyčkou. Klienti DCR
  musí "**MUSÍ** uvést vhodné `application_type`".
- Klient DCR, který odešle `application_type: "native"` , uspěje a uloží
  nové ID klienta pod vydavatele tenanta 2.

Ani DCR nedokáže vytvořit identitu služby. Autorizační server v tomto
laboratorním cvičení registruje pouze veřejné klienty s granty `authorization_code` a
`refresh_token` , přičemž dokument CIMD si nemůže sám udělit
`client_credentials`.

## Odesílání metadat požadavku, které server může ověřit

Každý požadavek MCP v přepisech obsahuje `Mcp-Method` a `Mcp-Name`
hlavičky spolu s tělem JSON-RPC
([Proudové HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Testovací server MCP ověří token a poté odmítne požadavek, jehož hlavičky
neodpovídají tělu, pomocí HTTP `400` a chyby JSON-RPC `-32020`, ještě než
spustí jakýkoli nástroj. Klient
také odesílá verzi protokolu a informace o klientovi v `_meta` u každého
požadavku, protože si je žádná relace nepamatuje.

## Spuštění laboratorního cvičení

Postupujte podle [řešení v Pythonu](solution/python/README.md) a vše nastavte; poté spusťte
ukázku pomocí `solution/python`:

```powershell
python -W error demo.py
```

Ukázka spustí osm scénářů a vypíše jeden JSON přehled. Uložené HTTP
přepisy zobrazují stejné požadavky na přenosové vrstvě:

| Přepis | Na co se zaměřit |
| --- | --- |
| [01 Delegování uživatelem](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` v přesměrování, přechod na vyšší úroveň k `notes:read notes:write` |
| [02 Přihlašovací údaje klienta](transcripts/02-client-credentials.md) | Afirmace klienta, `sub` se rovná `client_id`, `403 user_delegation_required` |
| [03 Autorizace spravovaná podnikem](transcripts/03-enterprise-managed-authorization.md) | Výměna tokenu `audience`, grant JWT bearer, ID-JAG odmítnut serverem MCP |
| [04 Rozšíření není inzerováno](transcripts/04-extension-not-advertised.md) | Žádný požadavek IdP, návrat k toku autorizačního kódu |
| [05 Vyhledávání vydavatele s cestou](transcripts/05-pathful-issuer-discovery.md) | Dvě `404` odpovědi, poté metadata na třetí adrese URL |
| [06 Zamítnutí obnovovacího tokenu](transcripts/06-refresh-token-declined.md) | `offline_access` požadováno, `notes:read` uděleno, opětovná autorizace |
| [07 Registrace klienta](transcripts/07-client-registration.md) | CIMD, zamítnutý požadavek DCR a poté `application_type` `native` |

### Očekávaný výstup

Zpráva je zde zkrácena: některé klíče jsou vynechány a každá uvedená hodnota
přesně odpovídá ukázce. Test ověřuje tento blok oproti `demo.py`.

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

## Ověření chování

Spusťte `solution/python`:

```powershell
python -W error -m pytest -q
```

Očekávejte 33 úspěšných testů. Každý test končí auditem, který přečte protokol
požadavků, ověří každý vydaný nebo přijatý token a porovná jej s
limity z konfigurace: rozsahy, které definuje každý server MCP, limity každé
služby a zásady IdP pro každou skupinu. Ověřuje se také obnovení
oproti oprávnění, ze kterého vychází. Žádný test tedy nemůže projít, pokud některý tok potají
rozšíří přístup, a metatest dokazuje, že audit zachytí každý typ rozšíření.

| Kritérium | Test |
| --- | --- |
| Vydavatelé a cílové skupiny v diagramu výměny ID-JAG odpovídají skutečným tokenům | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Vydavatelé a cílové skupiny v diagramu kontraktu přihlašovacích údajů klienta odpovídají skutečným tokenům | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tabulka identity služby a delegování uživatele odpovídá testovacím datům | `test_c2_service_identity_versus_user_delegation_table` |
| Pouze místní metadata, sokety jsou vypnuté | `test_c3_all_metadata_comes_from_local_fixtures` |
| Vydavatel s cestou: vložení a poté připojení v pořadí SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Autorizační server zamítne obnovovací token a klient se znovu autorizuje se stejnými rozsahy | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegování uživatele s PKCE a `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Tři různé cílové skupiny a server MCP nikdy nepřijímá ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Token s nesprávnou cílovou skupinou je odmítnut | `test_wrong_audience_token_rejected` |
| Náhradní řešení, když EMA není inzerováno | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Přihlašovací údaje klienta nejsou podporovány | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` neshoda je odmítnuta před požadavkem na token | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Tři kontroly vydavatele jsou odlišné | `test_three_issuer_checks_are_distinct` |
| Obnovení nikdy nerozšíří rozsah | `test_refresh_never_broadens_scope` |
| EMA obnoví token pomocí nového ID-JAG, nikoli obnovovacího tokenu | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Autorizační server odmítá chybné ID-JAG: nesprávný `aud`, `resource`, `client_id`, `typ`, podpisový klíč, vypršená platnost, chybějící předmět nebo rozsah přesahující ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP uplatňuje zásady skupiny a pravidla cílové skupiny při výměně tokenu | `test_idp_enforces_policy_on_token_exchange` |
| Přihlašovací údaje klienta zůstávají v rámci limitů jednotlivých služeb | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Oba koncové body tokenů odmítnou více metod ověřování klienta s HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` a `Mcp-Name` musí odpovídat tělu požadavku | `test_mcp_request_headers_must_match_body` |
| Přihlašovací údaje přiřazené podle vydavatele | `test_credentials_keyed_by_issuer_after_server_moves` |
| Pořadí registrace, CIMD a DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Poskytovatelé SDK Python pro MCP fungují s testovacími daty | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Audit zachytí rozšíření | `test_audit_detects_each_kind_of_broadening` |
| Záznamy a tento soubor README odpovídají testovacím datům | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Port [TypeScript](solution/typescript/README.md) spouští testy se
stejným auditem. Spusťte `solution/typescript`: `npm ci`, `npm run build`a
`npm test`. Pokrývají tři cílové skupiny, odmítnutí nesprávné cílové skupiny,
náhradní řešení a jeho správné selhání, `iss` neshoda RFC 9207, zamítnutý
obnovovací token, zjišťování s cestou a přihlašovací údaje přiřazené podle vydavatele.

## Vyzkoušejte to se skutečným tenantem

Chcete-li laboratoř zopakovat se skutečným poskytovatelem identity, nejprve zkontrolujte jeho zveřejněná
metadata. Hledejte `authorization_grant_profiles_supported` na autorizačním serveru MCP a
na IdP. Pokud některé chybí, poskytovatel nepodporuje EMA a váš `identity_chaining_requested_token_types_supported`
klient by měl použít náhradní řešení jako v záznamu 04. Poté porovnejte dekódované tokeny
s tabulkou v
Každý token v laboratoři [Tato laboratoř nebyla spuštěna proti Microsoft Entra ID, Okta ani žádnému jinému](#every-token-in-the-lab).

> [!NOTE]
> hostovanému IdP. Zda daný poskytovatel vydává ID-JAG a s jakými deklaracemi, je
> zde
> **NEOVĚŘENO** . Lekce [Entra ID](../mcp-security-entra/README.md)
> ukazuje funkční nastavení delegování uživatele se skutečným tenantem.

## Co tato laboratoř neověřuje

Tyto oblasti přesahují rámec provedených testů a každá je označena jako **NEOVĚŘENO**:

- Chování skutečných poskytovatelů identity, včetně Microsoft Entra ID a Okta.
- Skutečná síťová komunikace a TLS. Všechny požadavky jsou volání funkcí v rámci procesu.
- Části laboratoře Python, které port TypeScript neopakuje, například
  testy poskytovatelů SDK a registrace CIMD a DCR. Jsou uvedeny v souboru README.
- Kontrola syntaxe Markdownu a vykreslování Mermaid v tomto souboru README.
- Úplná shoda serveru MCP. Testovací server odpovídá pouze na `tools/call` .
  Jeho objekt capabilities je takový, jaký by obsahoval výsledek `server/discover` ,
  ale neposkytuje metodu `server/discover` .
- Aserce SAML ani obnovovací tokeny IdP jako předmět výměny tokenu.
- Správa produkčních klíčů. Testovací data při spuštění generují jednorázové klíče.

## Souvislost s ostatními lekcemi

- [Zabezpečení MCP](../../02-Security/README.md) představuje OAuth pro MCP a obsahuje
  ukázku CIMD a DCR v TypeScriptu.
- [Entra ID](../mcp-security-entra/README.md) vydává obecné přístupové tokeny Entra
  pro delegování uživatele. Nezobrazuje výměnu ID-JAG.
- [Ukázka OAuth 2.0](../mcp-oauth2-demo/README.md) spouští autorizační server Spring
  s `client_credentials`. Předchází kontraktu rozšíření
  pro přihlašovací údaje klienta, například cílové skupině aserce klienta.

## Původ zdrojů

Ověřeno 2026-12-03 oproti níže uvedeným zveřejněným stránkám. Obě autorizační
rozšíření jsou uvedena jako **Stabilní** v
[přehledu rozšíření](https://modelcontextprotocol.io/extensions/overview).

### Normativní zdroje

| Téma | Zdroj | Stav |
| --- | --- | --- |
| EMA: výměna tokenu `audience` a `resource` (MUST), cílová skupina přístupového tokenu (MUST), zjišťování prostřednictvím `authorization_grant_profiles_supported` | [Přehled EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Specifikace EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) oddíly 4, 5.1, 6 | SEP-990, stabilní |
| Formát ID-JAG, `typ` `oauth-id-jag+jwt`, žádný obnovovací token (SHOULD NOT), metadata IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) oddíly 4.4.1, 4.4.3, 7 | Internetový návrh IETF |
| Přihlašovací údaje klienta: aserce `iss`, `sub`a `aud` (pouze vydavatel), možnost klienta v `_meta`, volitelné oznámení serveru | [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specifikace 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabilní |
| Rozšíření jsou volitelná; při nepodporovaném rozšíření použijte náhradní řešení nebo požadavek odmítněte | [Přehled rozšíření](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Aktuální |
| Pořadí zjišťování vydavatele s cestou (MUST), přesný vydavatel metadat (MUST) | [Zjišťování autorizačního serveru](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), nepředpokládá se obnovovací token (MUST NOT), nepatří do metadat prostředku (SHOULD NOT) | [Obnovovací tokeny](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Požadavek na zvýšení oprávnění žádá sjednocení rozsahů | [Tok autorizace se zvýšením oprávnění](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Odpověď autorizace `iss` ověření (MUST), žádná normalizace (MUST NOT) | [Ověřování odpovědi autorizace](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Pořadí registrace (SHOULD), `application_type` (MUST), přihlašovací údaje přiřazené podle vydavatele (MUST) | [Registrace klienta](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR je zastaralé |
| Obnovení nemůže rozšířit rozsah | [RFC 6749, oddíl 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Adresy URL metadat a shoda vydavatele | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) oddíly 3.1 a 3.3 | RFC |
| Přístupový token `typ` `at+jwt` a `iss` a `aud` kontroly | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) oddíl 4 | RFC |
| Výměna tokenů, grant JWT bearer a aserce klienta, PKCE, indikátory prostředků, metadata chráněných prostředků | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Postupy laboratoře, nikoli specifikace

- Chyba `user_delegation_required` a pravidlo, že servisní tokeny nemohou
  volat uživatelské nástroje, jsou zásadami serveru této laboratoře.
- Zásady skupin IdP, povolené rozsahy jednotlivých služeb a volba autorizačního serveru
  odebrat `offline_access` jsou nastavení testovacích dat.
- Opětovná autorizace se stejnými rozsahy po zamítnutí obnovovacího tokenu je bezpečný
  postup vyplývající z výše uvedeného pravidla MUST NOT. Specifikace nepředepisuje,
  jak má klient dále postupovat.
- Odmítnutí ID klienta, které odpovídá předmětu uživatele, odmítnutí opakovaně použitých
  aserci a omezení platnosti aserce na 300 sekund jsou opatření ke zvýšení
  zabezpečení.
- `X-Fixture-User` zastupuje relaci prohlížeče. Skutečné autorizační servery
  používají soubory cookie a přihlašovací stránku.

Návrat k [Pokročilým tématům](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->