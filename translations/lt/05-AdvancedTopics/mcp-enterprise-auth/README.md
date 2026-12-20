# Kas išdavė šį prieigos raktą ir kam jis skirtas?

> Ši pamoka skirta [MCP specifikacijos versijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kiekvienas prieigos raktas atsako į du klausimus: kas jį išdavė ir kam jis skirtas. Šioje
praktinėje užduotyje išbandysite tris būdus gauti MCP serverio prieigos raktą greta vienas kito,
naudodami vietinius fiktyvius duomenis. Tada perskaitysite kiekvieno rakto išdavėją (`iss`), subjektą
(`sub`)ir auditoriją (`aud`)bei stebėsite, kaip serveriai atmeta raktus, kurie
neteisingai atsako bent į vieną iš šių klausimų.

Įsivaizduokite biurų pastatą. Lankytojo **ženklelis** reiškia naudotojo įgaliojimų perdavimą: registratūra
jį išduoda vienam svečiui, vienam aukštui, kai svečias prisijungia. O **pristatymo
transporto priemonės leidimas** reiškia kliento kredencialus: jis leidžia įvažiuoti transporto priemonei, bet už jos nestovi joks asmuo,
todėl jis negali atrakinti kieno nors kabineto. Dar yra darbuotojo **ženklelis,** kurį išdavė centrinė
įstaiga; tai Enterprise-Managed Authorization (EMA): centrinė įstaiga laiduoja už
darbuotoją, o vietinė registratūra tą patvirtinimą iškeičia į aukšto ženklelį. Niekas
nenaudoja centrinės įstaigos patvirtinimo tiesiogiai durims atrakinti.

Praktinėje užduotyje aptariami du stabilūs autorizavimo plėtiniai, vienas pakeitimas, kaip klientai
aptinka metaduomenis, ir patikros, neleidžiančios netinkamai naudoti prieigos raktų:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, stabilus)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, stabilus)
- [Autorizavimo serverio aptikimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  išdavėjams, kurių URL yra kelio dalis (SEP-2351)
- [Atnaujinimo raktai](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  kurių autorizavimo serveris gali atsisakyti išduoti (SEP-2207)
- Autorizavimo atsakymo išdavėjo patikros
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), ir kiekvienam išdavėjui atskirai saugomi kliento
  kredencialai

> [!IMPORTANT]
> Čia viskas yra mokomoji fiktyvi aplinka. Tapatybės teikėjas, autorizavimo
> serveriai ir MCP serveriai yra Python objektai, pasirašantys prieigos raktus vienkartiniais
> ES256 raktais ir naudodami fiksuotą laikrodį. Užklausos niekada nepalieka proceso. Nekopijuokite
> fiktyvios aplinkos į gamybinę sistemą. Vietoj to naudokite savo tapatybės teikėją ir MCP SDK.

## Mokymosi tikslai

- Nubraižyti tris srautus: naudotojo įgaliojimų perdavimą naudojant autorizavimo kodą ir PKCE,
  sistemos tarpusavio (M2M) komunikaciją naudojant kliento kredencialų plėtinį ir EMA
  tapatybės patvirtinimo teiginio pakeitimą prieigos raktu.
- Įvardyti kiekvieno srauto kiekvieno prieigos rakto išdavėją, subjektą ir auditoriją bei
  paaiškinti, kodėl ID token, ID-JAG ir prieigos raktas turi tris
  skirtingas auditorijas.
- Palyginti paslaugos tapatybę su naudotoju, kurio įgaliojimus perdavė įmonės
  tapatybės teikėjas (IdP).
- Nustatyti, kai autorizavimo serveris nenurodo plėtinio, ir grįžti
  prie pagrindinio srauto arba tvarkingai nutraukti veiksmą.
- Sudaryti metaduomenų URL išdavėjui, kurio URL yra kelio dalis, MCP reikalaujama tvarka.
- Tvarkyti atvejį, kai autorizavimo serveris atsisako išduoti atnaujinimo raktą,
  neprašant didesnės prieigos.
- Atskirti tris išdavėjo patikras: metaduomenų išdavėjo, autorizavimo atsakymo
  išdavėjo ir prieigos rakto išdavėjo.
- Saugoti kliento kredencialus, priskirtus autorizavimo serverio išdavėjui, ir registruoti
  rekomenduojama tvarka.

## Būtinosios žinios

Perskaitykite OAuth skyrius, esančius [MCP saugumo vadove](../../02-Security/README.md).
[Entra ID pamokoje](../mcp-security-entra/README.md) ir
[OAuth 2.0 demonstracijoje](../mcp-oauth2-demo/README.md) parodomas tikrasis tenantas ir Spring
autorizavimo serveris. Šiai praktinei užduočiai jų nereikia.

| Kalba | Vykdymo aplinka | Fiksuota SDK versija | Instrukcijos |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python sprendimas](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Nėra; TypeScript `6.0.3` naudojama komponavimui | [TypeScript sprendimas](solution/typescript/README.md) |
| HTTP | Bet kuri Markdown peržiūros programa | Nėra | [Užklausų žurnalai](#run-the-lab) |

Nereikia debesijos išteklių, paskyrų ar tinklo prieigos. TypeScript
versija vykdo pagrindinį kontraktą su tais pačiais vietiniais išdavėjais. Ji nekartoja
visų Python testų; žr. jos README.

Skirkite 60–90 minučių.

## Dalyviai

| Dalyvis | Identifikatorius | Vaidmuo |
| --- | --- | --- |
| Įmonės IdP | `https://idp.example.com` | Prijungia naudotojus ir išduoda ID token bei ID-JAG |
| MCP autorizavimo serveris, 1-asis tenantas | `https://auth.example.com/tenant1` | Išduoda prieigos raktus abiem MCP serveriams. Jo išdavėjo URL turi kelio dalį. |
| MCP autorizavimo serveris, 2-asis tenantas | `https://auth.example.com/tenant2` | Naudojamas tik tada, kai perkeliamos užrašų funkcijos |
| MCP serveris A | `https://mcp.example.com/notes` | Užrašų įrankiai: `list_my_notes`, `create_note`, `index_stats` |
| MCP serveris B | `https://mcp.example.com/reports` | Ataskaitų įrankis: `nightly_summary` |
| Naudotojai | `00u-alice` (finansai), `00u-bob` (pardavimai) | Įmonės politika finansų skyriui leidžia skaityti ir rašyti, o pardavimų skyriui – tik skaityti |

Klientai yra `notes-desktop` (darbalaukio programa, prie kurios naudotojas prisijungia,),
`notes-agent` (ir dirbtinio intelekto agentas, už kurį laiduoja įmonės IdP), taip pat dvi paslaugos
be naudotojo: `notes-indexer` ir `nightly-report-bot`.

## Trys būdai gauti prieigos raktą

### Naudotojo įgaliojimų perdavimas naudojant autorizavimo kodą ir PKCE

Tai pagrindinis MCP srautas. Alice naudoja darbalaukio programą. Programa nukreipia jos naršyklę
į MCP autorizavimo serverį su PKCE iššūkiu
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) ir `resource`
parametru ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) kuris nurodo
MCP serverį. Grąžinamas prieigos raktas yra apie Alice ir skirtas tam vienam
serveriui.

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

Kai `create_note` grąžina atsakymą `403 insufficient_scope`, programa vykdo
[papildomo patvirtinimo srautą](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
ir prašo visų leidimų, kurių prašė anksčiau, bei tų, kuriuos nurodo
iššūkis (SEP-2350). Žr. [01-ąjį užklausų žurnalą](transcripts/01-user-delegation.md).

### Sistemos tarpusavio komunikacija naudojant kliento kredencialų plėtinį

Naktinis procesas neturi naudotojo. Savo tapatybę jis įrodo pasirašytu kliento
patvirtinimo teiginiu ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) ir naudoja
šį `client_credentials` srautą. Nėra nei naršyklės, nei sutikimo lango.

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

Žr. [02-ąjį užklausų žurnalą](transcripts/02-client-credentials.md). Jame taip pat parodyta
`notes-indexer`, antroji paslauga, kuri autentifikuojasi kliento paslaptimi.

### Įmonės valdoma autorizacija

Alice jau prisijungė prie dirbtinio intelekto agento naudodama savo įmonės IdP, todėl agentas
turi jos ID token. Agentas prašo IdP pakeisti šį ID token į
Identity Assertion JWT Authorization Grant ((ID-JAG)) naudodamas tokenų mainus
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Tada jis pateikia
ID-JAG MCP autorizavimo serveriui naudodamas JWT nešiklio suteikimą. Alice nemato
sutikimo lango, o IdP politika nustato, ką agentas gali daryti.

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

Žr. [03-iąjį užklausų žurnalą](transcripts/03-enterprise-managed-authorization.md). Paskutinėje
užklausoje ID-JAG siunčiamas tiesiai MCP serveriui, kuris jį atmeta.

## Perskaitykite kiekvieno prieigos rakto išdavėją ir auditoriją

### ID-JAG mainų išdavėjai ir auditorijos

Trys prieigos raktai, du išdavėjai, trys auditorijos. Kiekvienas prieigos raktas galioja tik
kitame žingsnyje. Žymos yra tikrosios fiktyvios aplinkos teiginių reikšmės, o testas
palygina jas su perduodamuose prieigos raktuose esančiomis reikšmėmis.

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

- Šio **ID token**'auditorija yra SSO kliento. Jis įrodo, kad (`notes-agent-sso`)Alice prisijungė prie agento. Kitur jis netinka.
  Jis niekur kitur netinka.
- Šio **ID-JAG**'auditorija yra MCP autorizavimo serverio išdavėjo identifikatorius. EMA
  specifikacijoje nurodoma, kad tokenų mainų `audience` "**MUST** reikšmė turi būti išteklių autorizavimo serverio išdavėjo
  identifikatorius, o `resource`(jei nurodytas)
  "**MUST** reikšmė turi būti MCP serverio išteklių identifikatorius
  ([EMA 4 skyrius](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Šio **prieigos rakto**'auditorija yra MCP serveris. Autorizavimo serveris
  "**MUST**" apriboti jį „MCP serveriu, nurodytu ID-JAG `resource` teiginyje
  “ (EMA 5.1 skyrius).

MCP serveris priima tik `at+jwt` prieigos
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) raktus iš savo
autorizavimo serverio, kurių auditorija yra pats serveris. Todėl jis niekada nepriima
ID-JAG, nors Alice yra abiejų prieigos raktų subjektas.

### Kliento kredencialų kontrakto išdavėjai ir auditorijos

M2M atveju klientas išduoda savo patvirtinimo teiginį, o naudotojo visai nėra.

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

Kliento kredencialų plėtinys nurodo, kad patvirtinimo teiginio `iss` ir `sub` reikšmės yra
kliento ID, o jo `aud` reikšmė yra autorizavimo serverio išdavėjo identifikatorius „kaip
vienintelė galima reikšmė“, o ne tokeno galinio punkto URL
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Fiktyvi aplinka atmeta patvirtinimo teiginį, skirtą tokeno galiniam punktui, ir
atmeta pakartotinai panaudotą patvirtinimo teiginį.

### Visi praktinės užduoties prieigos raktai

| Prieigos raktas | Išdavėjas (`iss`) | Subjektas (`sub`) | Auditorija (`aud`) | Veikia už | Tikrino |
| --- | --- | --- | --- | --- | --- |
| Naudotojo įgaliojimų perdavimo prieigos raktas | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, per `notes-desktop` | MCP serverį A |
| Kliento patvirtinimo teiginys | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Niekas. Jis įrodo kliento tapatybę. | MCP autorizavimo serveris |
| Kliento kredencialų prieigos raktas | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Pati paslauga | MCP serveris B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, prisijungianti prie agento | Agentas |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, per `notes-agent` | MCP autorizavimo serverį |
| EMA prieigos raktas | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, per `notes-agent` | MCP serverį A |

Serveriui B skirtas prieigos raktas atmetamas serveryje A, taip pat kaip ir prieigos raktas, kurio auditorijoje nurodyti abu
serveriai, prieigos raktas iš 2-ojo tenanto, prieigos raktas, kuriame nurodytas šakninis išdavėjas
`https://auth.example.com`ir pasibaigusio galiojimo prieigos raktas. Kiekvienas jų
`401 invalid_token`.

## Paslaugos tapatybė ir naudotojo įgaliojimų perdavimas

Abu plėtiniai veikia be naršyklės, todėl juos lengva supainioti. Skirtumas tas,
apie ką yra prieigos raktas. Šiuo atveju `notes-indexer` naudojami kliento kredencialai, o
`notes-agent` naudojama EMA tam pačiam užrašų serveriui.

| Klausimas | Kliento kredencialai (paslaugos tapatybė) | Įmonės valdoma autorizacija (naudotojo įgaliojimų perdavimas) |
| --- | --- | --- |
| Plėtinys | `io.modelcontextprotocol/oauth-client-credentials` (Stabilus) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stabilus) |
| Kas pradeda procesą | Suplanuota užduotis, kai nėra prisijungusio naudotojo | Alice per dirbtinio intelekto agentą, prie kurio ji prisijungė |
| Kas laiduoja už skambinantįjį | Pats klientas, naudodamas paslaptį arba pasirašytą patvirtinimo teiginį | Įmonės IdP, pateikdamas ID-JAG apie Alice |
| MCP autorizavimo serverio suteikimas | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Naršyklės peradresavimas | Nėra | Nėra. Agentas niekada neapsilanko MCP autorizavimo serverio autorizavimo galiniame punkte. |
| Prieigos raktas `sub` | `notes-indexer`klientas | `00u-alice`naudotojas |
| Prieigos raktas `client_id` | `notes-indexer` | `notes-agent` |
| Prieigos raktas `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Kas nustato didžiausią leidimų apimtį | Autorizavimo serverio klientui suteikta apimtis (`notes:read`) | IdP politika, taikoma naudotojo grupei, tada autorizavimo serveris |
| `list_my_notes` (veikia naudotojo vardu) | 403 `user_delegation_required` | 200, veikiantis naudotojo vardu `00u-alice` |
| `index_stats` (paslaugos įrankis) | 200, naudotojo nėra: paslauga veikia pati | 200, veikia kaip `00u-alice` |
| Atnaujinimo žetonas | Nėra. Paprašykite naujo žetono naudodami tuos pačius kredencialus. | Nėra. Gaukite naują ID-JAG iš IdP. |

Kliento kredencialų žetono reikšmė `sub` lygi `client_id`. Užrašų serveris
tai laiko „naudotojo nėra“ atveju ir atsisako įrankių, kurie veikia kito vardu. Tai serverio
politika šioje laboratorijoje, o ne plėtinio taisyklė. Jūsų serveris nusprendžia, kuriuos
įrankius gali iškviesti paslauga. Niekada neleiskite, kad kliento ID, sutampantis su naudotojo
subjektu, veiktų kaip tas naudotojas; šioje laboratorijoje autorizavimo serveris atsisako
registruoti tokio kliento.

EMA atveju politika veikia taip pat. Bobas dirba pardavimų skyriuje, todėl IdP jam suteikia
`notes:read` tik. Kai `create_note` prašo `notes:write`, agentas bando gauti daugiau teisių,
tačiau IdP vis tiek leidžia tik skaityti, todėl agentas sustoja su
`403 insufficient_scope` užuot bandęs dar kartą.

## Derėkitės dėl plėtinio ir naudokite atsarginį variantą, jei jo nėra

Plėtiniai pasirenkami: „Plėtiniai pasirenkami ir pagal numatytuosius nustatymus niekada neaktyvūs“
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Kiekviena pusė nurodo, ką palaiko:

- Klientas įtraukia plėtinį į kiekvienos užklausos
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`.
  transkriptuose jis pateikiamas kiekvienoje `tools/call`.
- EMA atveju klientas MCP autorizavimo serverio metaduomenyse ieško
  `urn:ietf:params:oauth:grant-profile:id-jag` skiltyje
  `authorization_grant_profiles_supported` (EMA 6 skirsnyje), o IdP
  metaduomenyse ieško `urn:ietf:params:oauth:token-type:id-jag` skiltyje
  `identity_chaining_requested_token_types_supported`.
- Kliento kredencialų atveju autorizavimo serveris pateikia `client_credentials`
  skiltyje `grant_types_supported`. MCP serveris taip pat gali skelbti plėtinį savo
  galimybėse; plėtinys tai vadina pasirenkamu, bet `server/discover` rekomenduojamu
  .

Kai viena pusė nepalaiko plėtinio, „jį palaikanti pusė turi
arba grįžti prie pagrindinio protokolo veikimo, arba, jei plėtinys privalomas, atmesti užklausą ir pateikti
atitinkamą klaidą“
([Sklandus veikimo suprastėjimas](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Laboratorijoje išbandomi abu atvejai:

| Situacija | Kliento veiksmai | Prieiga suteikta |
| --- | --- | --- |
| Autorizavimo serveris neskelbia ID-JAG profilio, o agentas turi atsarginį variantą | Naudoja pagrindinį autorizavimo kodo srautą. Jis niekada nesikreipia į IdP. | Tą patį `notes:read` ko būtų prašęs |
| Tas pats, bet agentui būtina EMA | Pateikia klaidą `ExtensionUnavailable` prieš išsiųsdamas bet kokią žetono užklausą | Nieko |
| Autorizavimo serveris nepalaiko `client_credentials` | Pateikia klaidą `ExtensionUnavailable`. Kredencialai nesiunčiami. | Nieko |
| MCP serveris neskelbia kliento kredencialų plėtinio | Vis tiek veikia: tai nusprendžia autorizavimo serverio metaduomenys | `reports:read` tik |

Grįžti prie atsarginio varianto niekada nereiškia prašyti daugiau. Atsarginį variantą naudojantis klientas prašo tų
apimčių, kurias nurodė MCP serveris, o ne tų, kurias galbūt būtų leidęs plėtinys. Žr.
[04 transkriptą](transcripts/04-extension-not-advertised.md).

## Raskite leidėjo metaduomenis, kai URL yra kelio dalis

1-ojo nuomininko leidėjo URL turi kelio dalį: `https://auth.example.com/tenant1`. Yra du
būdai įterpti `/.well-known/` pavadinimą į tokį URL:

- **Įterpimas į kelią** įterpia gerai žinomą pavadinimą tarp pagrindinio kompiuterio ir kelio.
- **Pridėjimas prie kelio** prideda gerai žinomą pavadinimą po kelio.

Kai leidėjo URL turi kelio komponentų, „klientai **PRIVALO** bandyti galinius taškus tokia
prioriteto tvarka“
([Autorizavimo serverio aptikimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. OAuth 2.0 autorizavimo serverio metaduomenys, įterpiant į kelią:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. OpenID Connect aptikimas, įterpiant į kelią:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. OpenID Connect aptikimas, pridedant prie kelio:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Jei leidėjo URL neturi kelio, kaip antai IdP, klientas bando
`/.well-known/oauth-authorization-server` ir tada
`/.well-known/openid-configuration` šaknyje.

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

Bandomoji aplinka gali pateikti 1-ojo nuomininko metaduomenis bet kuriuo iš trijų URL. Ji taip pat
pateikia klaidinantį dokumentą pagrindinio kompiuterio šaknyje, kuriame leidėjas nurodytas kaip `https://auth.example.com`
ir siūloma `notes:admin` apimtis. Klientas sustoja ties pirmuoju `200`, niekada
neužklausia šakninio URL ir atmeta bet kokį dokumentą, kurio `issuer` nėra tiksliai toks pats kaip
ieškotas leidėjas. Specifikacijoje nurodyta, kad jei leidėjai skiriasi,
„klientas **NEPRIVALO** naudoti metaduomenų“. MCP Python SDK sudaro tokį patį
sąrašą, o bandymas juos palygina. Žr.
[05 transkriptą](transcripts/05-pathful-issuer-discovery.md), kuriame pirmieji du
URL pateikia `404`.

## Nesitikėkite, kad gausite atnaujinimo žetoną

Taisyklės, taikomos [atnaujinimo žetonams](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) suteikia klientams leidimą, bet ne garantiją. Klientas "**GALI** pridėti
`offline_access` prie `scope` parametro“, kai autorizavimo serveris pateikia
jį `scopes_supported`, tačiau jis "**PRIVALO NE** manyti, kad atnaujinimo žetonai bus
išduoti; AS pasilieka teisę tai nuspręsti“. MCP serveriai "**TURĖTŲ NE**" pateikti
`offline_access` savo apsaugoto ištekliaus metaduomenyse.

1-asis nuomininkas pateikia `offline_access` ir `refresh_token` suteikimo tipą, tačiau šiame
scenarijuje atsisako išduoti atnaujinimo žetoną. Jis suteikia `notes:read` ir praleidžia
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

Klientas nebando dar kartą su papildomomis apimtimis ir nesiunčia atnaujinimo
užklausos, kai neturi žetono. Pasibaigus prieigos žetono galiojimo laikui, jis iš naujo autorizuojasi
naudodamas tiksliai tas pačias apimtis, kurių prašė pirmą kartą. Žr.
[06 transkriptą](transcripts/06-refresh-token-declined.md).

Visoje laboratorijoje galioja dvi susijusios taisyklės:

- Atnaujinimas niekada neišplečia apimties. Atnaujinimo užklausa, kuria prašoma daugiau nei
  suteikta iš pradžių, atmetama `invalid_scope`
  ([RFC 6749 6 skirsnis](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  atnaujinimo žetonas negali būti naudojamas kitam ištekliui, o kiekvieną pasuktą atnaujinimo
  žetoną galima panaudoti tik vieną kartą. Norint didesnės apimties, visada reikia dar kartą paprašyti naudotojo.
- EMA prieigos žetonai neturi atnaujinimo žetono. Autorizavimo serveris
  „TURĖTŲ negrąžinti atnaujinimo žetono“ ID-JAG atveju, o klientas gauna naują
  ID-JAG, kai baigiasi prieigos žetono galiojimo laikas
  ([ID-JAG 4.4.3 skirsnis](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Patikrinkite tris skirtingus leidėjus

„Leidėjas“ tikrinamas trijose atskirose patikrose, ir kiekviena jų sustabdo skirtingą
ataką:

| Patikra | Ką palyginti | Su kuo | Taisyklė | Neatitikimo atveju |
| --- | --- | --- | --- | --- |
| Metaduomenų leidėjas | `issuer` metaduomenų dokumente | su leidėju, iš kurio sudarėte URL | [RFC 8414 3.3 skirsnis](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Nenaudoti metaduomenų |
| Autorizavimo atsakymo leidėjas | `iss` grįžtant į programą per peradresavimą | su leidėju, pas kurį nukreipėte naudotoją | [RFC 9207 2.4 skirsnis](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Neišpirkti kodo ir nerodyti klaidos |
| Prieigos žetono leidėjas | `iss` žetono teiginyje | su paties MCP serverio autorizavimo serveriu | [RFC 9068 4 skirsnis](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Antroji patikra sustabdo sumaišymo ataką, kai kenkėjiškas autorizavimo serveris
apgauna jūsų programą, kad ši nusiųstų jam kito serverio kodą. MCP klientai "**PRIVALO**
taikyti RFC 9207 2.4 skirsnyje aprašytą tikrinimą prieš perduodami
autorizavimo kodą bet kuriam žetono galiniam taškui“, o palyginimas atliekamas paprastu eilučių
palyginimu, nekeičiant raidžių registro ir nenormalizuojant galinio pasvirojo brūkšnio
([Autorizavimo atsakymo tikrinimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` atsakyme | Kliento veiksmai |
| --- | --- | --- |
| `true` | Yra | Palyginti su įrašytu leidėju |
| `true` | Nėra | Atmesti atsakymą |
| `false` arba jo nėra | Yra | Palyginti su įrašytu leidėju |
| `false` arba jo nėra | Nėra | Tęsti |

Laboratorijos bandymais patikrinama kiekviena tos lentelės eilutė su MCP Python SDK
`validate_authorization_response_iss`ir patvirtinama, kad neatitikimo atveju
klientas sustoja dar prieš bet kokią žetono užklausą. TypeScript pavyzdyje, pateiktame skiltyje
[MCP sauga](../../02-Security/samples/cimd-dcr-auth/README.md) atliekami tokie patys
patikrinimai faile
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
„leidėjų neatitikimas turi sustabdyti veiksmą prieš keičiant kodą į žetoną“.

> [!WARNING]
> Žetono subjektas nepasako, kas jį išdavė. Ir ID-JAG, ir prieigos
> žetonas susiję su `00u-alice`. Visada tikrinkite `iss`, `aud`, taip pat `typ`
> ir pasitikėkite tik tais leidėjais, kuriuos sukonfigūravote.

## Registruokitės kiekviename autorizavimo serveryje tik vieną kartą

Klientai, palaikantys visas parinktis, "**TURĖTŲ**" registruotis tokia tvarka
([Kliento registracija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Iš anksto užregistruota kliento informacija tam autorizavimo serveriui.
2. Kliento ID metaduomenų dokumentas (CIMD), jei autorizavimo serveris nustato
   `client_id_metadata_document_supported`.
3. Dinaminę kliento registraciją (DCR), kuri yra nebenaudojama, bet palikta
   atgaliniam suderinamumui.
4. Paklauskite naudotojo.

Kredencialai priklauso juos išdavusiam autorizavimo serveriui. Klientai
"**PRIVALO** susieti šiuos kredencialus su konkrečiu juos išdavusiu autorizavimo serveriu,
naudodami autorizavimo serverio `issuer` identifikatorių, ir
"**PRIVALO NE** pakartotinai naudoti kito autorizavimo serverio kliento kredencialų“
(tame pačiame puslapyje, skiltyje „Autorizavimo serverio susiejimas“).

Skiltyje [07 transkriptas](transcripts/07-client-registration.md), užrašų serveris
perkeliamas iš 1-ojo nuomininko į 2-ąjį. Trys darbalaukio klientai turi `notes-desktop`,
1-ojo nuomininko išduotus kredencialus, todėl nė vienas jų nesiunčia 2-ajam nuomininkui:

- CIMD klientas naudoja savo HTTPS kliento ID, tinkantį bet kuriam CIMD palaikančiam
  autorizavimo serveriui. Jis niekada nesikreipia į registracijos galinį tašką.
- DCR klientas, nenurodantis `application_type` , atmetamas, nes OIDC
  tai laiko `web` , o `web` programa negali naudoti grįžtamojo ciklo sąsajos peradresavimo URI. DCR
  klientai "**PRIVALO** nurodyti tinkamą `application_type`".
- DCR klientas, siunčiantis `application_type: "native"` , sėkmingai užregistruojamas ir išsaugo
  naują kliento ID, susietą su 2-ojo nuomininko leidėju.

DCR taip pat negali sukurti paslaugos tapatybės. Šioje
laboratorijoje autorizavimo serveris registruoja tik viešuosius klientus su `authorization_code` ir
`refresh_token` suteikimo tipais, o CIMD dokumentas negali sau suteikti
`client_credentials`.

## Siųskite užklausos metaduomenis, kuriuos serveris gali patikrinti

Kiekvienoje transkriptų MCP užklausoje yra `Mcp-Method` ir `Mcp-Name`
antraštės kartu su JSON-RPC turiniu
([Srautinis HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Bandomasis MCP serveris patikrina žetoną, tada atmeta užklausą, kurios antraštės
nesutampa su jos turiniu, pateikdamas HTTP `400` ir JSON-RPC klaidą `-32020`, prieš tai, kai
paleidžia įrankį. Klientas
taip pat kiekvienoje užklausoje siunčia savo protokolo versiją ir kliento informaciją `_meta` kiekvienoje
užklausoje, nes sesija jų neįsimena.

## Paleiskite laboratoriją

Vadovaukitės [Python sprendimu](solution/python/README.md) ir atlikite sąranką, tada paleiskite
demonstraciją naudodami `solution/python`:

```powershell
python -W error demo.py
```

Demonstracijoje vykdomi aštuoni scenarijai ir išvedama viena JSON ataskaita. Įrašytuose HTTP
transkriptuose matomos tos pačios per tinklą siunčiamos užklausos:

| Transkriptas | Į ką atkreipti dėmesį |
| --- | --- |
| [01 Naudotojo delegavimas](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` peradresavime, teisių išplėtimas iki `notes:read notes:write` |
| [02 Kliento kredencialai](transcripts/02-client-credentials.md) | Kliento tvirtinimas, `sub` yra lygu `client_id`, `403 user_delegation_required` |
| [03 Įmonės valdomas autorizavimas](transcripts/03-enterprise-managed-authorization.md) | Žetonų apsikeitimas `audience`, JWT nešėjo suteikimo tipas, MCP serveris atmeta ID-JAG |
| [04 Plėtinys nepaskelbtas](transcripts/04-extension-not-advertised.md) | Nėra užklausos IdP, grįžtama prie autorizavimo kodo srauto |
| [05 Leidėjo su kelio dalimi aptikimas](transcripts/05-pathful-issuer-discovery.md) | Du `404` atsakymai, tada metaduomenys trečiuoju URL |
| [06 Atnaujinimo žetonas atmestas](transcripts/06-refresh-token-declined.md) | `offline_access` paprašytos, `notes:read` suteiktos, pakartotinis autorizavimas |
| [07 Kliento registracija](transcripts/07-client-registration.md) | CIMD, atmesta DCR užklausa, tada `application_type` `native` |

### Tikėtinas rezultatas

Ataskaita čia sutrumpinta: kai kurie raktai praleisti, o kiekviena parodyta reikšmė
tiksliai atitinka demonstracinį pavyzdį. Testas patikrina šį bloką pagal `demo.py`.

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

## Patikrinkite veikimą

Iš `solution/python`, vykdykite:

```powershell
python -W error -m pytest -q
```

Tikimasi 33 sėkmingų testų. Kiekvienas testas baigiasi auditu, kuris nuskaito užklausų
žurnalą, patikrina kiekvieną išduotą arba priimtą žetoną ir palygina jį su
konfigūracijoje nustatytomis ribomis: kiekvieno MCP serverio apibrėžtomis apimtimis, kiekvienos
tarnybos leidimais ir kiekvienos grupės IdP politika. Atnaujinimas taip pat tikrinamas
pagal suteikimą, iš kurio jis kilo. Todėl joks testas negali būti sėkmingas, jei kuris nors srautas tyliai
išplečia prieigą, o metatestas įrodo, kad auditas aptinka kiekvieną išplėtimo rūšį.

| Kriterijus | Testas |
| --- | --- |
| ID-JAG apsikeitimo diagramoje nurodyti išdavėjai ir auditorijos atitinka tikruosius žetonus | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Kliento prisijungimo duomenų sutarties diagramoje nurodyti išdavėjai ir auditorijos atitinka tikruosius žetonus | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Tarnybos tapatybės ir naudotojo delegavimo lentelė atitinka testinius duomenis | `test_c2_service_identity_versus_user_delegation_table` |
| Tik vietiniai metaduomenys, išjungus lizdus | `test_c3_all_metadata_comes_from_local_fixtures` |
| Išdavėjo kelias: įterpimas, tada pridėjimas, SEP-2351 nustatyta tvarka | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Autorizavimo serveris atmeta atnaujinimo žetoną, o klientas iš naujo autorizuojamas su tomis pačiomis apimtimis | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Naudotojo delegavimas su PKCE ir `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Trys skirtingos auditorijos, o MCP serveris niekada nepriima ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Atmetamas netinkamos auditorijos žetonas | `test_wrong_audience_token_rejected` |
| Atsarginis veikimas, kai EMA nepaskelbta | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Kliento prisijungimo duomenys nepalaikomi | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` neatitikimas atmetamas prieš žetono užklausą | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Trys išdavėjo patikros yra atskiros | `test_three_issuer_checks_are_distinct` |
| Atnaujinant apimtis niekada neišplečiama | `test_refresh_never_broadens_scope` |
| EMA atnaujina naudodama naują ID-JAG, o ne atnaujinimo žetoną | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Autorizavimo serveris atmeta netinkamus ID-JAG: neteisingą `aud`, `resource`, `client_id`, `typ`, arba pasirašymo raktą, pasibaigusį galiojimą, trūkstamą subjektą arba apimtį, viršijančią ID-JAG apimtį | `test_as_rejects_id_jag_claim_violations` |
| IdP žetonų apsikeitimo metu taiko grupių politiką ir auditorijos taisykles | `test_idp_enforces_policy_on_token_exchange` |
| Kliento prisijungimo duomenys neviršija kiekvienos tarnybos leidžiamų ribų | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Abu žetonų galiniai taškai atmeta kelis kliento autentifikavimo būdus su HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` ir `Mcp-Name` turi atitikti užklausos turinį | `test_mcp_request_headers_must_match_body` |
| Pagal išdavėją susieti prisijungimo duomenys | `test_credentials_keyed_by_issuer_after_server_moves` |
| Registravimo tvarka, CIMD ir DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK teikėjai veikia su testiniais duomenimis | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Auditas aptinka išplėtimą | `test_audit_detects_each_kind_of_broadening` |
| Transkriptai ir šis README atitinka testinius duomenis | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

„ [TypeScript“ versija](solution/typescript/README.md) vykdo testus su
tuo pačiu auditu. Iš `solution/typescript`, paleiskite `npm ci`, `npm run build`, ir
`npm test`. Jie apima tris auditorijas, netinkamos auditorijos atmetimą,
atsarginį veikimą ir jo tvarkingą nesėkmę, RFC 9207 `iss` atmestą
atnaujinimo žetoną, išdavėjo kelio aptikimą ir pagal išdavėją susietus prisijungimo duomenis.

## Išbandykite su tikra nuomininko aplinka

Norėdami pakartoti laboratorinį bandymą su tikru tapatybės teikėju, pirmiausia patikrinkite jo paskelbtus
metaduomenis. Ieškokite `authorization_grant_profiles_supported` MCP
autorizavimo serveryje ir `identity_chaining_requested_token_types_supported`
IdP. Jei kurio nors trūksta, teikėjas nepalaiko EMA, todėl jūsų
klientas turėtų naudoti atsarginį variantą, kaip 04 transkripte. Tada palyginkite iškoduotus žetonus
su lentele, pateikta skiltyje [Kiekvienas laboratorinio bandymo žetonas](#every-token-in-the-lab).

> [!NOTE]
> Šis laboratorinis bandymas nebuvo atliktas su Microsoft Entra ID, Okta ar kitu
> priglobtu IdP. Ar konkretus teikėjas išduoda ID-JAG ir su kokiais teiginiais,
> **NEPATIKRINTA** šiame dokumente. Skiltyje [„Entra ID“ pamoka](../mcp-security-entra/README.md)
> parodyta veikianti naudotojo delegavimo sąranka su tikra nuomininko aplinka.

## Ko šis laboratorinis bandymas nepatvirtina

Tai nepateko į atliktus testus, o kiekvienas punktas pažymėtas kaip **NEPATIKRINTA**:

- Tikro tapatybės teikėjo, įskaitant Microsoft Entra ID ir Okta, veikimas.
- Tikras tinklo ryšys ir TLS. Visos užklausos yra funkcijų iškvietimai tame pačiame procese.
- Python laboratorinio bandymo dalys, kurių TypeScript versijoje nėra, pavyzdžiui,
  SDK teikėjų testai ir CIMD bei DCR registracija. Jos išvardytos README faile.
- Šio README Markdown sintaksės tikrinimas ir Mermaid atvaizdavimas.
- Visiška MCP serverio atitiktis. Testinis serveris pateikia tik `tools/call` atsakymą.
  Jo galimybių objektas yra toks, kokį pateiktų `server/discover` rezultatas,
  tačiau jis neteikia `server/discover` metodo.
- SAML tvirtinimai arba IdP atnaujinimo žetonai kaip žetonų apsikeitimo subjektas.
- Gamybinis raktų valdymas. Testiniai duomenys paleidžiant sugeneruoja vienkartinius raktus.

## Ryšys su kitomis pamokomis

- [MCP sauga](../../02-Security/README.md) pristato OAuth, skirtą MCP, ir pateikia
  TypeScript CIMD ir DCR pavyzdį.
- [Entra ID](../mcp-security-entra/README.md) išduoda bendruosius Entra prieigos
  žetonus naudotojo delegavimui. ID-JAG apsikeitimas nerodomas.
- [OAuth 2.0 demonstracija](../mcp-oauth2-demo/README.md) paleidžia Spring autorizavimo
  serverį su `client_credentials`. Ji sukurta anksčiau, nei buvo apibrėžta kliento prisijungimo duomenų
  plėtinio sutartis, pavyzdžiui, kliento tvirtinimo auditorija.

## Šaltinių kilmė

Patikrinta 2026-12-03 pagal toliau nurodytus paskelbtus puslapius. Abu autorizavimo
plėtiniai nurodyti kaip **stabilūs** skiltyje
[Plėtinių apžvalga](https://modelcontextprotocol.io/extensions/overview).

### Norminiai šaltiniai

| Tema | Šaltinis | Būsena |
| --- | --- | --- |
| EMA: žetonų apsikeitimas `audience` ir `resource` (MUST), prieigos žetono auditorija (MUST), aptikimas per `authorization_grant_profiles_supported` | [EMA apžvalga](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA specifikacija 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) 4, 5.1 ir 6 skyriai | SEP-990, stabili |
| ID-JAG formatas, `typ` `oauth-id-jag+jwt`, atnaujinimo žetono nėra (SHOULD NOT), IdP metaduomenys | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) 4.4.1, 4.4.3 ir 7 skyriai | IETF interneto juodraštis |
| Kliento prisijungimo duomenys: tvirtinimas `iss`, `sub`, ir `aud` (tik išdavėjas), kliento galimybė nurodoma `_meta`, serverio skelbimas pasirenkamas | [OAuth kliento prisijungimo duomenys](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [specifikacija 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, stabili |
| Plėtiniai pasirenkami; jei nepalaikomi, naudokite atsarginį variantą arba atmeskite | [Plėtinių apžvalga](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Galiojanti |
| Išdavėjo kelio aptikimo tvarka (MUST), tikslūs išdavėjo metaduomenys (MUST) | [Autorizavimo serverio aptikimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), atnaujinimo žetonas nelaikomas savaime suprantamu (MUST NOT), išteklių metaduomenyse nėra (SHOULD NOT) | [Atnaujinimo žetonai](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Laipsniško prieigos išplėtimo užklausai pateikiama apimčių sąjunga | [Laipsniško prieigos išplėtimo autorizavimo eiga](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Autorizavimo atsakymo `iss` tikrinimas (MUST), nenormalizuoti (MUST NOT) | [Autorizavimo atsakymo tikrinimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Registravimo tvarka (SHOULD), `application_type` (MUST), prisijungimo duomenys susieti su išdavėju (MUST) | [Kliento registracija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR nebenaudojamas |
| Atnaujinimas negali išplėsti apimties | [RFC 6749 6 skyrius](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Metaduomenų URL ir išdavėjo atitiktis | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) 3.1 ir 3.3 skyriai | RFC |
| Prieigos žetonas `typ` `at+jwt` ir `iss` ir `aud` patikros | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) 4 skyrius | RFC |
| Žetonų apsikeitimas, JWT nešėjo suteikimas ir kliento tvirtinimai, PKCE, išteklių indikatoriai, apsaugoto ištekliaus metaduomenys | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Laboratorinio bandymo praktika, ne specifikacija

- Šioje laboratorijoje taikoma serverio politika: `user_delegation_required` klaida ir taisyklė, kad tarnybų žetonais negalima
  iškviesti naudotojo įrankių.
- IdP grupių politika, kiekvienai tarnybai leidžiamos apimtys ir
  autorizavimo serverio sprendimas atsisakyti `offline_access` yra testinių duomenų nustatymai.
- Pakartotinis autorizavimas tomis pačiomis apimtimis po atmesto atnaujinimo žetono yra saugi
  praktika, išplaukianti iš anksčiau nurodyto MUST NOT. Specifikacijoje nenurodyta,
  ką klientas turėtų daryti toliau.
- Atsisakymas priimti kliento ID, sutampantį su naudotojo subjektu, pakartotinai panaudotų
  tvirtinimų atmetimas ir tvirtinimo galiojimo trukmės apribojimas iki 300 sekundžių yra saugumo stiprinimo
  pasirinkimai.
- `X-Fixture-User` atstoja naršyklės seansą. Tikri autorizavimo serveriai
  naudoja slapukus ir prisijungimo puslapį.

Grįžti į [Išplėstinės temos](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->