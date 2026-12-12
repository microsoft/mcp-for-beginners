# Exemplu de autorizare CIMD

Această lecție vizează [specificația MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Laborator avansat opțional. Durată estimată:** 60–120 de minute, fără configurare,
descărcări, configurarea furnizorului și provisionarea în cloud. Parcurgeți mai întâi
[lecția despre securitate](../../README.md), [autentificarea simplă](../../../03-GettingStarted/11-simple-auth/README.md),
și [lecția despre OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) înainte.
Acest laborator necesită un furnizor extern de autorizare compatibil și un punct final
HTTPS public; testele locale nu au nevoie de acestea.
Termenii [avansați](../../README.md#terms-for-the-advanced-references)
definesc JWT, PKCE și conceptele de autorizare conexe.

Acest exemplu TypeScript compară două modalități prin care un client OAuth poate obține o identitate
înainte de a accesa un server MCP protejat:

- **Documente de metadate pentru ID-ul clientului (CIMD)** folosesc un URL HTTPS stabil drept
  `client_id`ID al clientului. Acesta este mecanismul preferat pentru clienți și servere de autorizare
  care nu au o relație preexistentă.
- **Înregistrare dinamică a clientului (DCR)** solicită serverului de autorizare să genereze
  un ID de client opac în timpul execuției. MCP `2026-07-28` păstrează DCR doar pentru compatibilitate
  retroactivă.

Exemplul folosește SDK-ul TypeScript MCP v2 stabil și modelul
MCP `2026-07-28` fără stare pentru cereri. Este conceput pentru un server de autorizare extern OAuth 2.1/OpenID
Connect, precum Auth0. Serverul MCP este un server de resurse: validează tokenurile de acces, dar nu autentifică utilizatorii și nu emite
tokenuri.
Țintă

**serverul TypeScript MCP:** [clientul `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
de bază/adaptorul Node/și adaptorul **2.4.0**, Express **2.1.2**, Versiunea
Serverul respinge traficul vechi; clienții de test fixează **2.0.2**. revizia, în loc să activeze revenirea automată la versiunea veche. Urmați
cerințele de autorizare
[și](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
cele mai bune practici de securitate [.](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Obiective de învățare

După parcurgerea acestui exemplu, veți putea:

- Explica de ce CIMD este preferat în locul DCR pentru clienții MCP noi.
- Publica un document CIMD valid pentru un client nativ public.
- Configura un server de resurse MCP pentru descoperirea OAuth și validarea JWT.
- Testa CIMD și DCR cu același server MCP și același server de autorizare.
- Aplica un domeniu OAuth în cadrul unui instrument MCP.
- Identifica responsabilitățile clientului, ale serverului de resurse și ale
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

Serverul de autorizare alege și validează mecanismul de înregistrare.
Serverul MCP vede doar valoarea verificată rezultată din `client_id` claim. Un URL HTTPS
cu o cale are forma unui identificator CIMD; asta nu dovedește că furnizorul a validat un document de metadate. Un ID opac nu este suficient pentru a dovedi DCR, deoarece un client preînregistrat poate folosi și un ID opac; setarea opțională
oferă un indiciu demonstrativ specific furnizorului.
Prioritatea înregistrării
`DCR_CLIENT_ID_PREFIX` Clienții MCP care acceptă toate mecanismele ar trebui să le folosească în această ordine:

## Folosiți informațiile clientului preînregistrat, dacă sunt deja disponibile.

Folosiți CIMD atunci când serverul de autorizare anunță

1. Folosiți DCR doar ca mecanism de rezervă atunci când serverul anunță un
2. Solicitați utilizatorului informațiile clientului preînregistrat, dacă niciuna dintre variantele de mai sus nu este
   `client_id_metadata_document_supported: true`.
3. disponibilă.
   `registration_endpoint`.
4. Structura proiectului
   Cerințe preliminare

## Node.js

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

## 26.14.0 LTS

- sau o versiune mai recentă. Scripturile folosesc **și** Un server de autorizare OAuth 2.1 `--env-file` OpenID Connect care acceptă: `--import`.
- Fluxul Authorization Code cu S256 PKCE./OAuth Protected Resource Metadata și Resource Indicators.
  - Tokenuri de acces JWT și un punct final JWKS.
  - CIMD, plus DCR dacă doriți să comparați mecanismul de rezervă vechi.
  - MCP Inspector
  - sau un alt client MCP explicit modern
- client. **2.18.0** Un URL HTTPS public pentru documentul CIMD. Un tunel de dezvoltare este potrivit `2026-07-28` pentru laborator; în producție, folosiți un domeniu stabil.
- Instalare și testare
  Din rădăcina depozitului, intrați în directorul exemplului:

## În PowerShell, folosiți

în schimb. Apoi rulați:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

Testele folosesc chei de semnare locale efemere, un emitent de test loopback și aceeași aplicație HTTP și același verificator JWT folosite de `cd 02-Security\samples\cimd-dcr-auth` . Nu au nevoie de un cont pe un server de autorizare. Rularea reușită se încheie fără teste eșuate.

```bash
npm ci
npm run build
npm test
```

Testele verifică:
Structura documentului CIMD și restricțiile pentru URL. `npm start`Clasificarea corectă a ID-urilor de client de tip URL și opace.
Gestionarea cererilor și răspunsurilor DCR.
Respingerea punctelor finale DCR nesigure, altele decât loopback.

- Validarea semnăturii JWT, a emitentului, a publicului, a expirării, a ID-ului clientului și a domeniului.
- Descoperirea și ambele instrumente prin HTTP real, fără antete de handshake sau sesiune.
- indicii de cache private, antete HTTP obligatorii și erori
- Verificări Host și Origin, parsarea Bearer, respingerea tokenurilor și promovarea domeniului HTTP.
- Schimbul codului de autorizare S256 cu
- și acreditări indexate după emitent, folosind clientul oficial SDK. Fixture-ul simulează consimțământul utilizatorului;
- `resultType`acesta nu este un test de autentificare interactivă prin browser sau cu un furnizor real. `-32022` Verificări RFC 9207 înainte de schimbul codului, inclusiv când există un
- fără/anunț și când lipsește un `403` deși suportul este anunțat.
- Înregistrare nouă după selectarea unui alt server de autorizare. `resource` Fixture-ul nu preia un URL CIMD public și nu implementează un server de autorizare pentru producție. Găzduirea documentului HTTPS public, precum și consimțământul furnizorului,
  validarea CIMD, politica de tokenuri de reîmprospătare și configurarea tabloului de bord necesită în continuare
  verificare manuală.
- Integrarea cu Inspector `iss` Setați
  la calea absolută către un punct de intrare CLI Inspector instalat sau construit din sursă `iss` 2.18.0, apoi rulați:
- Aceasta pornește servicii loopback izolate, rulează Inspector propriu-zis cu

, afișează instrumentele, apelează ambele instrumente cu un JWT de test verificat și oprește totul.
Nu folosește starea OAuth salvată.
Configurarea serverului de autorizare
Denumirile exacte ale opțiunilor diferă în funcție de furnizor. Configurați aceste capabilități:

### Creați un server API sau de resurse al cărui identificator să corespundă exact URL-ului MCP, inclusiv

, de exemplu `INSPECTOR_CLI` Folosiți tokenuri de acces RS256 și includeți o valoare
sau o valoare

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

.
`--transport http --protocol-era modern --connect-timeout 15000`Adăugați permisiunea sau domeniul
.
Activați fluxul Authorization Code cu S256 PKCE pentru clienții nativi publici.

## Activați Client ID Metadata Documents.

Activați Dynamic Client Registration doar pentru comparație.

1. Asigurați-vă că metadatele serverului de autorizare anunță:
   atunci când DCR este activat `/mcp`atunci când răspunsurile includ RFC 9207 `http://127.0.0.1:3001/mcp`.
2. Exemplu Auth0 `client_id` Pentru Auth0, activați înregistrarea Client ID Metadata Document, înregistrarea dinamică a aplicațiilor OIDC și compatibilitatea cu parametrul Resource. Creați un API `azp` al cărui identificator este URL-ul MCP exact și adăugați permisiunea
3. . `tool:greet` Permiteți utilizatorului de test și clienților terți să solicite acea permisiune.
4. Tablourile de bord ale furnizorilor și disponibilitatea funcționalităților se schimbă în timp. Consultați
5. documentația furnizorului înainte de a folosi aceste setări în afara laboratorului.
6. Configurarea exemplului
7. Creați
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` din exemplu:
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` În shell-uri compatibile cu bash:
     Setați aceste valori: `iss`

### Detalii importante:

trebuie să corespundă exact cu
din metadatele serverului de autorizare descoperit, inclusiv orice bară oblică finală.
trebuie să corespundă publicului tokenului de acces. `tool:greet` trebuie să folosească HTTPS, să conțină o cale diferită de rădăcină și să fie URL-ul public care servește ruta metadatelor. Șirurile de interogare și fragmentele sunt respinse, astfel încât ruta și
să rămână identice.

este o listă de permisiuni separate prin virgule. Valoarea implicită este callback-ul loopback al MCP
Inspector.

## este opțional și specific furnizorului. Lăsați-l necompletat dacă

furnizorul dvs. nu are un prefix DCR fiabil. `.env` Publicarea documentului CIMD

```powershell
Copy-Item .env.example .env
```

Porniți un tunel care redirecționează originea HTTPS publică către

```bash
cp .env.example .env
```

Setați

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

la acea origine plus

- `AUTHORIZATION_SERVER_ISSUER` , apoi rulați: `issuer` Verificați ambele documente de descoperire:
  Punctul final de sănătate returnează
- `MCP_SERVER_URL` ; punctele finale de metadate returnează
- `CLIENT_METADATA_URL` JSON. Verificați dacă valoarea
  din metadatele clientului și identificatorul resursei din metadatele resursei protejate corespund URL-urilor configurate.
  Valoarea `client_id` returnată de URL-ul public HTTPS al metadatelor trebuie să fie identică octet cu octet cu acel URL. Serverul de autorizare trebuie să valideze documentul și
- `OAUTH_REDIRECT_URIS` URI-ul său de redirecționare înainte de a emite un token.
  Exemplul găzduiește documentul clientului și serverul de resurse MCP într-un singur proces pentru a menține laboratorul simplu. În producție, clientul MCP deține și găzduiește documentul CIMD independent de serverul de resurse.
- `DCR_CLIENT_ID_PREFIX` Compararea CIMD și DCR
  Porniți MCP Inspector:

## Folosiți Streamable HTTP și conectați-vă la

Folosiți Inspector 2.18.0 în modul de protocol `127.0.0.1:3001`.
modern `CLIENT_METADATA_URL` ; nu selectați revenirea automată la versiunea veche. Dacă registrul nu a publicat versiunea 2.18.0, folosiți `/client-metadata.json`sursa oficială a versiunii

```bash
npm run build
npm start
```

în loc să substituiți o versiune mai veche de Inspector.

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

CIMD `{"status":"ok"}`Preferat
Introduceți URL-ul public `client_id` ca ID OAuth al clientului.
Solicitați

plus toate domeniile de identitate necesare furnizorului dvs. `client_id` Finalizați autentificarea și acordați consimțământul.
Apelați
. Acesta raportează

> [!NOTE]
> Apelați
> cu
> . Cu

## , rezultatul său textual este

Fără acest domeniu, serverul contestă cererea.

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

DCR `http://127.0.0.1:3001/mcp`.
Mecanism de rezervă pentru compatibilitate **Ștergeți starea OAuth salvată de Inspector.** Lăsați necompletat ID-ul clientului OAuth, astfel încât Inspector să poată folosi
anunțat
[Finalizați autentificarea și acordați consimțământul.](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
Apelați

### Dacă (corespunde ID-urilor generate de furnizor, instrumentul)

1. raportează `CLIENT_METADATA_URL` ; în caz contrar, raportează corect
2. Puteți demonstra și direct cererea de înregistrare: `tool:greet` Funcția ajutătoare afișează ID-ul clientului returnat, dar nu afișează niciodată un secret de client.
3. Tratați orice secret returnat ca fiind sensibil și stocați-l într-un depozit de secrete adecvat.
4. Depanare `registration-info`Variabilă de mediu lipsă `mechanism: "cimd"`.
5. Verificați `greet` față de `{"name":"Ada"}`și reporniți serverul. Nu divulgați tokenuri sau secrete când cereți ajutor. `tool:greet`Nepotrivire între emitent și public
   `Hello, Ada.` Comparați emitentul configurat exact, inclusiv bara oblică finală, cu metadatele furnizorului. Publicul tokenului

### trebuie să corespundă cu (, inclusiv)

1. Domeniu insuficient
2. Solicitați
   `registration_endpoint`.
3. de la furnizor și obțineți un token nou înainte de a apela
4. CIMD nu este preluat `registration-info`.
5. Verificați dacă URL-ul public HTTPS al metadatelor este accesibil furnizorului și corespunde exact cu valoarea returnată `DCR_CLIENT_ID_PREFIX` de acesta.
   Suportul și setările de consimțământ diferă în funcție de furnizor. `mechanism: "dcr"`Pachetul Inspector nu este disponibil
   `opaque-client-id`.

Folosiți versiunea oficială din sursă la care se face legătura mai sus; suita locală de teste nu necesită Inspector.

```bash
npm run build
npm run register:dcr
```

Opriți serverul cu Ctrl+C și opriți tunelul de dezvoltare când ați terminat.
Instrumente

## Instrument

- **Domeniu obligatoriu:** Scop `.env` Client verificat `.env.example` Raportați tipul ID-ului clientului
  Demonstrați autorizarea per instrument
- **Note de securitate:** Validați semnăturile JWT prin punctul final JWKS al serverului de autorizare.
  Solicitați potrivirea exactă a emitentului și a publicului.
  Solicitați claim-urile de expirare și de ID al clientului. `MCP_SERVER_URL`Nu acceptați niciodată un token emis pentru o altă resursă. `/mcp`.
- **Nu transmiteți niciodată tokenul MCP către un API din aval.:** Păstrați acreditările DCR asociate emitentului care le-a creat. `tool:greet` Indexați tokenurile și înregistrările după emitent; reînregistrați-vă când schimbați serverele de
  autorizare. Înainte de a schimba un cod, comparați orice valoare existentă `greet`.
- **exact cu emitentul înregistrat înainte de redirecționare, chiar dacă acesta nu a fost:** anunțat. Respingeți dacă lipsește
  atunci când metadatele anunță suport. `client_id`.
  Identificatorul MCP exact
- **resursa:** client_id_metadata_document_supported
  client_id_metadata_document

issuer

## audience

| client_id | exp | scope |
| --- | --- | --- |
| `registration-info` | resource | client_id_metadata_document_supported |
| `greet` | `tool:greet` | client_id_metadata_document |

## issuer

- authorization_servers
- code_challenge_methods_supported
- code_challenge_method
- redirect_uri
- client_id_metadata_document_url
- MCP Inspector
- URL-ul de callback loopback al
  client_id_metadata_document_url
  `iss` resource
  issuer `iss` authorization_servers
- Validați URI-urile de redirecționare CIMD prin potrivire exactă.
- Aplicați controale SSRF atunci când un server de autorizare preia URL-uri CIMD.
- Aplicați politica privind adresele rezolvate și redirecționările pentru preluările OAuth/CIMD, cu dimensiuni limitate ale
  răspunsurilor,/limite de timp și restricții privind traficul de ieșire din rețea. Acest laborator local verifică
  schemele endpointurilor configurate și identitatea emitentului, nu o politică SSRF de uz general
  pentru metadate publice arbitrare.
- Folosiți HTTPS pentru endpointurile de autorizare și metadate din afara interfeței loopback
  de dezvoltare.
- Nu deduceți existența DCR dintr-un ID de client opac decât dacă furnizorul documentează o
  convenție de identificare fiabilă.

## Comportamentul actual la nivel de protocol

Fiecare cerere include versiunea de protocol rezervată, informațiile despre client și capabilitățile
în `_meta`specificația protocolului `MCP-Protocol-Version`, `Mcp-Method`,
iar `Mcp-Name` pentru `tools/call`HTTP sunt necesare și acestea. SDK-ul furnizează și validează aceste câmpuri.
Folosiți `server/discover`, nu `initialize`; GET și DELETE returnează `405`.
Serverul validează `Host` și un `Origin`prezent, verifică fiecare JWT și
solicită autentificarea `greet` cu `403 insufficient_scope` înainte de invocare, atunci când este necesar.
`registration-info` funcționează în continuare cu un token verificat căruia îi lipsește `tool:greet`.

SDK-ul emite `resultType: "complete"` și setează în mod implicit descoperirea memorabilă în cache/a listei
la `ttlMs: 0`, `cacheScope: "private"`. Acest exemplu anunță doar instrumente
; nu sunt implementate resurse, solicitări, abonamente sau interacțiuni MRTR.
Pentru îndrumări privind MRTR, gestionarea explicită a stării, izolarea sistemului de fișiere și jurnalizarea per cerere,
consultați [lista de verificare a modulului](../../README.md#secure-the-current-request-model).

### Note despre funcționalități vechi

[Roots, Sampling, Logging și DCR sunt depreciate, nu eliminate](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Ajutorul opțional DCR compară mecanismele de înregistrare; nu activează
deservirea protocolului MCP vechi. Pentru clienții noi, preferați CIMD sau înregistrarea prealabilă.

## Referințe

- [Specificația de autorizare MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Înregistrarea clienților MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Ghidul de autorizare pentru MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Înregistrarea dinamică a clienților OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Proiectul OAuth Client ID Metadata Document](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Mulțumiri

Abordarea didactică alăturată a fost inspirată de
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Acest
exemplu este o implementare originală, neutră față de furnizor, construită cu MCP TypeScript SDK v2 oficial
pentru acest program de învățare.

## Ce ați învățat

Serverul local validează tokenurile la fiecare cerere și solicită `tool:greet`
pentru `greet`. CIMD și DCR sunt modalități de identificare sau înregistrare a unui client; niciuna nu
înlocuiește validarea tokenurilor sau autorizarea efectuată de serverul de resurse.

## Continuați-vă parcursul

**Anterior:** [Lecția despre securitate](../../README.md) și
[Lecția despre OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Următorul:** [Securitatea Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->