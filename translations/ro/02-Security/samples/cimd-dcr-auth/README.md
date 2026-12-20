# Exemplu de autorizare CIMD

Această lecție vizează [specificația MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Laborator avansat opțional. Durată estimată:** 60–120 de minute, fără configurare,
descărcări, configurarea furnizorului și aprovizionarea resurselor cloud. Parcurge mai întâi lecția despre
[securitate](../../README.md), [autentificare simplă](../../../03-GettingStarted/11-simple-auth/README.md),
și [OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) .
Acest laborator necesită un furnizor extern de autorizare compatibil și un punct final public
HTTPS; testele locale nu.
Termenii [avansați](../../README.md#terms-for-the-advanced-references)
definesc JWT, PKCE și conceptele de autorizare asociate.

Acest exemplu TypeScript compară două modalități prin care un client OAuth poate obține o identitate
înainte de a accesa un server MCP protejat:

- **Documente de metadate ale ID-ului clientului (CIMD)** folosesc un URL HTTPS stabil drept
  `client_id`. Acesta este mecanismul preferat pentru clienți și servere
  de autorizare care nu au o relație preexistentă.
- **Înregistrare dinamică a clientului (DCR)** solicită serverului de autorizare să genereze
  un ID de client opac în timpul execuției. MCP `2026-07-28` păstrează DCR doar pentru
  compatibilitate cu versiunile anterioare.

Exemplul folosește SDK-ul TypeScript MCP v2 stabil și modelul fără stare
de solicitări `2026-07-28` pentru un server extern de autorizare OAuth 2.1/OpenID
Connect, precum Auth0. Serverul MCP este un server de resurse: validează tokenurile de acces, dar nu autentifică utilizatorii și nu emite
tokenuri.
nicio tokenuri.

**Țintă:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
server TypeScript/client/de bază **2.4.0**, adaptor Node **2.1.2**, și adaptorul
Express **2.0.2**. Serverul respinge traficul vechi; clienții de test fixează
revizia, în loc să activeze automat revenirea la versiunea veche. Respectă cerințele de
[autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
și [cele mai bune practici de securitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Obiective de învățare

După parcurgerea acestui exemplu, vei putea:

- Să explici de ce CIMD este preferat în locul DCR pentru clienții MCP noi.
- Să publici un document CIMD valid pentru un client nativ public.
- Să configurezi un server de resurse MCP pentru descoperire OAuth și validarea JWT.
- Să testezi CIMD și DCR cu același server MCP și același server de autorizare.
- Să impui un domeniu de aplicare OAuth în cadrul unui instrument MCP.
- Să identifici responsabilitățile clientului, ale serverului de resurse și ale
  serverului de autorizare.

## Arhitectură

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

Serverul de autorizare alege mecanismul de înregistrare și îl validează.
Serverul MCP vede doar revendicarea `client_id` verificată rezultată. Un URL HTTPS
cu o cale are forma unui identificator CIMD; aceasta nu dovedește că furnizorul a
validat un document de metadate. Un ID opac nu este suficient pentru a dovedi DCR, deoarece și un client
preînregistrat poate folosi un ID opac; setarea opțională
`DCR_CLIENT_ID_PREFIX` oferă un indiciu demonstrativ specific furnizorului.

## Prioritatea mecanismelor de înregistrare

Clienții MCP care acceptă toate mecanismele ar trebui să le folosească în următoarea ordine:

1. Folosește informațiile despre clientul preînregistrat dacă sunt deja disponibile.
2. Folosește CIMD când serverul de autorizare anunță
   `client_id_metadata_document_supported: true`.
3. Folosește DCR doar ca soluție de rezervă când serverul anunță
   `registration_endpoint`.
4. Solicită utilizatorului informațiile despre clientul preînregistrat dacă niciuna dintre opțiunile de mai sus nu este
   disponibilă.

## Structura proiectului

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Cerințe preliminare

- Node.js **26.14.0 LTS** sau o versiune mai recentă. Scripturile folosesc `--env-file` și `--import`.
- un server de autorizare OAuth 2.1/OpenID Connect care acceptă:
  - Fluxul codului de autorizare cu PKCE S256.
  - Metadatele resursei protejate OAuth și indicatorii de resursă.
  - Tokenuri de acces JWT și un punct final JWKS.
  - CIMD și DCR dacă dorești să compari mecanismul de rezervă vechi.
- MCP Inspector **2.18.0** sau un alt client MCP explicit modern `2026-07-28` .
- Un URL HTTPS public pentru documentul CIMD. Un tunel de dezvoltare este potrivit
  pentru laborator; în producție, folosește un domeniu stabil.

## Instalare și testare

Din rădăcina depozitului, accesează directorul exemplului:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

În PowerShell, folosește `cd 02-Security\samples\cimd-dcr-auth` în schimb. Apoi execută:

```bash
npm ci
npm run build
npm test
```

Testele folosesc chei de semnare locale temporare, un emitent de test cu adresă loopback și aceeași
aplicație HTTP și același verificator JWT folosite de `npm start`. Nu au nevoie de un cont la un
server de autorizare. O execuție reușită se încheie fără teste eșuate.
Testele acoperă:

- Structura documentului CIMD și restricțiile URL-urilor.
- Clasificarea corectă a ID-urilor de client de tip URL și opace.
- Gestionarea solicitărilor și răspunsurilor DCR.
- Respingerea punctelor finale DCR nesigure care nu folosesc loopback.
- Validarea semnăturii JWT, emitentului, audienței, expirării, ID-ului clientului și domeniului de aplicare.
- Descoperirea și ambele instrumente prin HTTP real, fără antete de negociere sau de sesiune.
- `resultType`indiciile de cache private, antetele HTTP obligatorii și erorile `-32022` .
- Verificări ale gazdei/și ale originii, parsarea Bearer, respingerea tokenurilor și escaladarea domeniului de aplicare HTTP `403` .
- Schimbul codului de autorizare S256 cu `resource` și acreditările indexate după emitent
  folosind clientul SDK oficial. Simularea consimțământului utilizatorului este asigurată de fixture; acesta nu este un test de autentificare interactivă prin browser sau la un furnizor real.
  Acesta nu este un test interactiv de autentificare prin browser sau la un furnizor real.
- Verificări RFC 9207 înainte de schimbul codului, inclusiv prezența unui `iss` fără
  anunțare și absența unui `iss` atunci când este anunțat suportul.
- O nouă înregistrare după selectarea unui alt server de autorizare.

Fixture-ul nu preia un URL CIMD public și nu implementează un server de autorizare de producție.
Găzduirea documentului HTTPS public și setările de consimțământ, validarea CIMD, politica tokenurilor de reîmprospătare și configurarea tabloului de bord ale furnizorului
trebuie în continuare verificate manual.
trebuie verificate manual.

### Integrarea cu Inspector

Setează `INSPECTOR_CLI` la calea absolută a punctului de intrare CLI Inspector instalat sau compilat din sursă
2.18.0, apoi execută:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Aceasta pornește servicii loopback izolate, execută Inspector propriu-zis cu
`--transport http --protocol-era modern --connect-timeout 15000`, listează
instrumentele, le apelează pe amândouă cu un JWT de test verificat și oprește toate serviciile.
Nu folosește starea OAuth salvată.

## Configurarea serverului de autorizare

Denumirile exacte ale opțiunilor diferă în funcție de furnizor. Configurează aceste capabilități:

1. Creează un server API sau de resurse al cărui identificator să coincidă exact cu URL-ul MCP
   inclusiv `/mcp`, de exemplu `http://127.0.0.1:3001/mcp`.
2. Folosește tokenuri de acces RS256 și include o revendicare `client_id` sau `azp` .
3. Adaugă permisiunea sau domeniul de aplicare `tool:greet` .
4. Activează fluxul codului de autorizare cu PKCE S256 pentru clienții nativi publici.
5. Activează Documentele de metadate ale ID-ului clientului.
6. Activează Înregistrarea dinamică a clientului doar pentru comparație.
7. Asigură-te că metadatele serverului de autorizare anunță:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` când DCR este activat
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` când răspunsurile
     includ RFC 9207 `iss`

### Exemplu Auth0

Pentru Auth0, activează înregistrarea prin documentul de metadate al ID-ului clientului, înregistrarea dinamică a aplicațiilor OIDC și compatibilitatea cu parametrul de resursă. Creează un API
al cărui identificator este URL-ul MCP exact și adaugă permisiunea
. `tool:greet` Permite utilizatorului de test și clienților terți să solicite acea permisiune.
Tablourile de bord ale furnizorilor și disponibilitatea funcțiilor se schimbă în timp. Consultă documentația

furnizorului înainte de a folosi aceste setări în afara laboratorului.
înainte de a folosi aceste setări în afara laboratorului.

## Configurarea exemplului

Creează `.env` din exemplu:

```powershell
Copy-Item .env.example .env
```

În shell-uri compatibile cu bash:

```bash
cp .env.example .env
```

Setează aceste valori:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Detalii importante:

- `AUTHORIZATION_SERVER_ISSUER` trebuie să coincidă exact cu `issuer` din metadatele serverului de autorizare descoperite,
  inclusiv orice bară oblică finală.
- `MCP_SERVER_URL` trebuie să coincidă cu audiența tokenului de acces.
- `CLIENT_METADATA_URL` trebuie să folosească HTTPS, să conțină o cale diferită de rădăcină și să fie URL-ul
  public care servește ruta de metadate. Șirurile de interogare și fragmentele sunt respinse, astfel încât ruta și
  să rămână identice. `client_id` să rămână identice.
- `OAUTH_REDIRECT_URIS` este o listă de permisiuni separate prin virgule. Valoarea implicită este adresa loopback de redirecționare a
  MCP Inspector.
- `DCR_CLIENT_ID_PREFIX` este opțională și specifică furnizorului. Las-o goală dacă
  furnizorul tău nu are un prefix DCR fiabil.

## Publicarea documentului CIMD

Pornește un tunel care redirecționează originea HTTPS publică spre `127.0.0.1:3001`.
Setează `CLIENT_METADATA_URL` la acea origine urmată de `/client-metadata.json`, apoi execută:

```bash
npm run build
npm start
```

Verifică ambele documente de descoperire:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Punctul final de stare returnează `{"status":"ok"}`; punctele finale de metadate returnează
JSON. Verifică `client_id` din metadatele clientului și identificatorul resursei
din metadatele resursei protejate în raport cu URL-urile configurate.

Valoarea `client_id` returnată de URL-ul public HTTPS al metadatelor trebuie să fie identică octet cu octet
cu acel URL. Serverul de autorizare trebuie să valideze documentul și URI-ul de redirecționare înainte de a emite un token.
înainte de a emite un token.

> [!NOTE]
> Exemplul găzduiește documentul clientului și serverul de resurse MCP într-un singur proces
> pentru a simplifica laboratorul. În producție, clientul MCP deține și găzduiește propriul document CIMD, independent de serverul de resurse.
> independent de serverul de resurse.

## Compararea CIMD și DCR

Pornește MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Folosește Streamable HTTP și conectează-te la `http://127.0.0.1:3001/mcp`.
Folosește Inspector 2.18.0 în modul de protocol **modern** ; nu selecta revenirea automată la versiunea
veche. Dacă registrul nu a publicat versiunea 2.18.0, folosește
[sursa oficială a versiunii](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
în loc să folosești o versiune mai veche de Inspector.

### CIMD (Preferat)

1. Introdu URL-ul public `CLIENT_METADATA_URL` ca ID OAuth al clientului.
2. Solicită `tool:greet` și orice domenii de identitate necesare furnizorului tău.
3. Finalizează autentificarea și acordă consimțământul.
4. Apelează `registration-info`. Raportează `mechanism: "cimd"`.
5. Apelează `greet` cu `{"name":"Ada"}`. Cu `tool:greet`, rezultatul text este
   `Hello, Ada.` Fără acel domeniu de aplicare, serverul provoacă solicitarea în mod corespunzător.

### DCR (Mecanism de rezervă pentru compatibilitate)

1. Șterge starea OAuth salvată de Inspector.
2. Lasă gol ID-ul OAuth al clientului, astfel încât Inspector să poată folosi valoarea anunțată
   `registration_endpoint`.
3. Finalizează autentificarea și acordă consimțământul.
4. Apelează `registration-info`.
5. Dacă `DCR_CLIENT_ID_PREFIX` se potrivește cu ID-urile generate de furnizor, instrumentul
   raportează `mechanism: "dcr"`; în caz contrar, raportează corect
   `opaque-client-id`.

Poți demonstra direct și solicitarea de înregistrare:

```bash
npm run build
npm run register:dcr
```

Ajutorul afișează ID-ul clientului returnat, dar nu afișează niciodată un secret de client.
Tratează orice secret returnat ca fiind sensibil și păstrează-l într-un depozit de secrete adecvat.

## Depanare

- **Variabilă de mediu lipsă:** Verifică `.env` în raport cu `.env.example` și repornește serverul. Nu partaja tokenuri sau secrete când ceri ajutor.
  Nu partaja tokenuri sau secrete când ceri ajutor.
- **Nepotrivire între emitent și audiență:** Compară emitentul configurat exact,
  inclusiv bara oblică finală, cu metadatele furnizorului. Audiența tokenului
  trebuie să coincidă cu `MCP_SERVER_URL`, inclusiv `/mcp`.
- **Domeniu de aplicare insuficient:** Solicită `tool:greet` de la furnizor și obține un
  token nou înainte de a apela `greet`.
- **CIMD nu este preluat:** Verifică dacă URL-ul public HTTPS al metadatelor este
  accesibil furnizorului și coincide exact cu valoarea returnată `client_id`.
  Suportul furnizorilor și setările de consimțământ diferă.
- **Pachetul Inspector nu este disponibil:** Folosește versiunea oficială din sursă indicată
  mai sus; suita de teste locale nu necesită Inspector.

Oprește serverul cu Ctrl+C și oprește tunelul de dezvoltare când ai terminat.

## Instrumente

| Instrument | Domeniu de aplicare obligatoriu | Scop |
| --- | --- | --- |
| `registration-info` | Client verificat | Raportează tipul ID-ului clientului |
| `greet` | `tool:greet` | Demonstrează autorizarea per instrument |

## Note de securitate

- Validează semnăturile JWT prin punctul final JWKS al serverului de autorizare.
- Solicită potrivirea exactă a emitentului și a audienței.
- Solicită revendicările de expirare și de ID al clientului.
- Nu accepta niciodată un token emis pentru o resursă diferită.
- Nu transmite niciodată tokenul MCP către un API din aval.
- Leagă acreditările DCR de emitentul care le-a creat.
- Indexează tokenurile și înregistrările după emitent; înregistrează din nou la schimbarea
  serverelor de autorizare. Înainte de a schimba un cod, compară orice valoare prezentă a
  `iss` exact cu emitentul înregistrat înainte de redirecționare, chiar dacă nu a fost
  anunțat. Respinge absența unui `iss` atunci când metadatele anunță suportul.
- Validați URI-urile de redirecționare CIMD prin potrivire exactă.
- Aplicați controale SSRF atunci când un server de autorizare preia URL-uri CIMD.
- Aplicați politica privind adresele rezolvate și redirecționările pentru preluările OAuth/CIMD, cu limite pentru
  dimensiunile răspunsurilor/și pentru timeout-uri, precum și cu restricții privind traficul de ieșire în rețea. Acest laborator local verifică
  schemele punctelor finale configurate și identitatea emitentului, nu o politică SSRF de uz general
  pentru metadate publice arbitrare.
- Folosiți HTTPS pentru punctele finale de autorizare și metadate în afara adreselor loopback
  de dezvoltare.
- Nu deduceți existența DCR dintr-un ID de client opac, decât dacă furnizorul documentează o
  convenție de identificare fiabilă.

## Comportamentul actual al protocolului

Fiecare cerere include versiunea de protocol rezervată, informațiile clientului și capabilitățile
în `_meta`. În plus, HTTP impune `MCP-Protocol-Version`, `Mcp-Method`,
și `Mcp-Name` pentru `tools/call`. SDK-ul furnizează și validează aceste câmpuri.
Folosiți `server/discover`, nu `initialize`; GET și DELETE returnează `405`.
Serverul validează `Host` și un `Origin`dacă este prezent, verifică fiecare JWT și
solicită `greet` cu `403 insufficient_scope` înainte de invocare, atunci când este necesar.
`registration-info` funcționează în continuare cu un token verificat care nu conține `tool:greet`.

SDK-ul emite `resultType: "complete"` și setează implicit lista de descoperire memorabilă în cache/listă
la `ttlMs: 0`, `cacheScope: "private"`. Acest exemplu anunță doar instrumente
: nu sunt implementate resurse, prompturi, abonamente sau interacțiuni MRTR.
Pentru îndrumări privind MRTR, gestionarea explicită a stării, izolarea sistemului de fișiere și înregistrarea fiecărei cereri
consultați [lista de verificare a modulului](../../README.md#secure-the-current-request-model).

### Note despre funcționalitățile vechi

[Roots, Sampling, Logging și DCR sunt depreciate, nu eliminate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Ajutorul DCR opțional compară mecanismele de înregistrare; acesta nu activează
servirea protocolului MCP vechi. Pentru clienții noi, preferați CIMD sau înregistrarea prealabilă.

## Referințe

- [Specificația de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Înregistrarea clientului MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Ghidul de autorizare al SDK-ului MCP TypeScript v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Înregistrarea dinamică a clienților OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Ciornă privind documentul cu metadatele ID-ului clientului OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Mulțumiri

Abordarea didactică prin prezentare comparativă a fost inspirată de
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Acest
exemplu este o implementare originală, independentă de furnizor, construită cu SDK-ul oficial
MCP TypeScript v2 pentru acest curriculum.

## Ce ați învățat

Serverul local validează tokenurile la fiecare cerere și impune `tool:greet`
pentru `greet`. CIMD și DCR sunt modalități de identificare sau înregistrare a unui client; niciuna
nu înlocuiește validarea tokenului sau autorizarea realizată de serverul de resurse.

## Continuați parcursul

**Anterior:** [Lecția despre securitate](../../README.md) și
[Lecția despre OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Următorul:** [Securitatea Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->