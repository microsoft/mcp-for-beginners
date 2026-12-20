# Politica gatewayului: autorizează cererea pe care gatewayul o redirecționează efectiv

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Multe implementări MCP au un gateway în fața serverului. Gatewayul rutează,
limitează rata și autorizează traficul, adesea fără să analizeze JSON. Începând cu
2026-07-28, clienții HTTP copiază metoda JSON-RPC, numele instrumentului sau al resursei
și argumentele selectate ale instrumentului în antete HTTP, astfel încât gatewayurile să poată face acest lucru
cu cost redus. Aceste antete sunt afirmații făcute de client, nu fapte. În acest laborator,
construiți un gateway care verifică dacă antetele corespund corpului, autentifică
tokenul și apoi autorizează pe baza tokenului și a corpului pe care îl redirecționează, niciodată doar pe baza
unui antet.

Gândiți-vă la recepția unei clădiri de birouri. Ecusonul vizitatorului spune „Etajul 3,
întâlnire cu Sam”. Agentul de securitate verifică dacă ecusonul corespunde rezervării din
registrul vizitatorilor, vă verifică actul de identitate și ia decizia pe baza rezervării și a actului
de identitate. Dacă ecusonul nu corespunde rezervării, sunteți trimis înapoi la recepție,
iar ecusonul singur nu deschide niciodată o ușă.

## Obiective de învățare

- Verificați `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`și `Mcp-Param-*`
  în raport cu corpul JSON-RPC și respingeți nepotrivirile cu HTTP 400 și `-32020`.
- Adnotați un argument nesensibil al unui instrument cu `x-mcp-header`și recunoașteți
  adnotările interzise de specificație.
- Păstrați autentificarea (semnătură, emitent, public-țintă, expirare) separată de
  autorizare (scopuri), și demonstrați că antetele proiectate nu acordă niciodată acces.
- Returnați o `403 insufficient_scope` provocare, apoi efectuați o escaladare limitată care
  solicită reuniunea scopurilor și gestionează refuzul utilizatorului.
- Transmiteți contextul W3C `traceparent`, `tracestate`și `baggage` de-a lungul saltului MCP către un
  furnizor din aval și eliminați datele sensibile pe parcurs.
- Reîncercați o scriere al cărei răspuns s-a pierdut folosind un ID de cerere nou și aceeași
  cheie de operațiune, astfel încât scrierea să aibă loc o singură dată.

## Condiții preliminare

Parcurgeți [Salutul MCP protejat prin OAuth](../mcp-oauth2-demo/README.md),
[Rutarea cererilor către instrumentele MCP](../mcp-routing/README.md)și
[Cereri fără stare și handle-uri explicite](../../03-GettingStarted/17-stateless-core/README.md).
Exemplul de autorizare [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
introduce verificările de antet și RFC 9207 pe care se bazează acest laborator.

| Limbaj | Runtime | SDK fixat la o versiune | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluție Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` și `@modelcontextprotocol/client` 2.4.0 | [Soluție TypeScript](solution/typescript/README.md) |

Nu aveți nevoie de un abonament cloud, de un furnizor real de identitate sau de acreditări
de producție. Totul rulează pe `127.0.0.1` cu un emitent local a cărui cheie de semnare
este publică în mod intenționat, așa că nu o reutilizați niciodată. Politica Azure API Management
de la finalul acestei lecții este un exercițiu opțional, netestat.

## Cum circulă cererea

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Fiecare soluție are aceleași patru componente:

| Componentă | Python | TypeScript | Ce face |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Validează, autentifică, autorizează, înregistrează un span și redirecționează exact octeții pe care i-a verificat. |
| Server MCP | `server.py` | `src/server.ts` | Expune `get_forecast(region)` și `book_slot(operation_key, region, slot)`, reverifică scopurile și apelează furnizorul. |
| Client gazdă | `client.py` | `src/client.ts` | Copiază antetele, escaladează scopurile, propagă contextul de trasare și reîncearcă în siguranță cererile cu răspunsuri pierdute. |
| Emitentul laboratorului | `tokens.py` | `src/tokens.ts` | Emite și verifică tokenuri HS256 și execută un flux simulat de consimțământ și schimb de coduri. |

## Rulați laboratorul

Din [`solution/python`](solution/python/README.md), instalați SDK-ul fixat la o versiune și
rulați clientul gazdă. Acesta pornește furnizorul, serverul MCP și gatewayul
pe porturi de loopback libere.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Rezultatul așteptat:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Rezultat | Ce indică |
| --- | --- |
| `tools/list` | Niciunul dintre instrumente nu este exclus, așadar `x-mcp-header` adnotările sunt valide. |
| `same_trace` | Spanul serverului are același ID de trasare ca cel al gazdei. |
| `provider hop` | Gazda a trimis `tenant=contoso,user.email=alice@example.com`. Doar `tenant` membrul permis a ajuns la furnizor. |
| `step-up consent` | Tokenul avea `forecast:read`. `book_slot` Provocarea a solicitat `slots:book`, iar clientul a cerut reuniunea ambelor. |
| `book_slot` | Gatewayul a eliminat primul răspuns după confirmarea rezervării. Reîncercarea a folosit un ID de cerere nou și aceeași cheie de operațiune, astfel încât stocarea a redat rezervarea în loc să creeze una nouă. |

Soluția TypeScript conține doar teste. Din
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Verificați antetele de rutare în raport cu corpul

Un client Streamable HTTP trimite aceste antete la fiecare POST. Un gateway le poate
citi fără să analizeze JSON, așa că trebuie mai întâi să verifice că sunt adevărate.

| Antet | Sursa din corp | Necesar pentru |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Fiecare cerere |
| `Mcp-Method` | `method` | Fiecare cerere |
| `Mcp-Name` | `params.name` | `tools/call` și `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

O metodă care nu specifică nimic, precum `tools/list` sau `server/discover`, nu are
`Mcp-Name`, iar gatewayul o acceptă:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Porniți de la o cerere validă și modificați un singur lucru; gatewayul o respinge
înainte să redirecționeze ceva. Acestea sunt aceleași cazuri negative pe care
[exemplul de securitate 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
le trimite serverului său:

| Modificare aplicată unei cereri valide | Rezultat | Test Python |
| --- | --- | --- |
| Eliminați `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Trimiteți `Mcp-Method: tools/list` cu un `tools/call` corp | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Trimiteți `tools/call` fără `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Trimiteți `resources/read` cu `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Eliminați `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Trimiteți `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` cu `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Cererea validă `tools/list` de mai sus, fără `Mcp-Name`, este
`test_tools_list_without_mcp_name_passes`.

Pentru `resources/read`, `Mcp-Name` conține URI-ul, de exemplu
`Mcp-Name: forecast://regions`. O valoare care nu poate fi transmisă ca ASCII simplu folosește
marcajul `=?base64?...?=` , iar gatewayul o decodifică înainte de comparație.

Gatewayul execută verificările într-o ordine fixă, iar fiecare eșec oprește
cererea înainte ca ceva să fie redirecționat:

1. Respingeți o cerere din browser `Origin` (403), un corp care nu este JSON (415)sau un corp mai mare de
   64 KB (413).
2. Autentificați tokenul bearer (401).
3. Analizați o singură cerere JSON-RPC (`-32700` sau `-32600`).
4. Respingeți un antet de rutare repetat, un `MCP-Protocol-Version`
   (`-32020`)lipsă sau o versiune pe care gatewayul nu o acceptă (`-32022`).
5. Verificați `Mcp-Method` și `Mcp-Name` în raport cu corpul (`-32020`).
6. Căutați instrumentul sau metoda în politica gatewayului. Orice element care nu este listat este respins
   403 `access_denied`.
7. Verificați fiecare antet `Mcp-Param-*` în raport cu argumentele instrumentului (`-32020`).
8. Verificați scopurile (403 `insufficient_scope`).
9. Înregistrați un span al gatewayului și redirecționați octeții validați.

Un antet care nu corespunde corpului primește HTTP 400 și o eroare JSON-RPC,
de exemplu:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Copiați un argument nesensibil folosind `Mcp-Param-Region`

Un server poate solicita clienților să copieze un argument al unui instrument într-un `Mcp-Param-{Name}`
antet. Regiunea pentru prognoză nu este secretă, așa că serverul Python o adnotează:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` apoi returnează această schemă de proprietate, iar clientul trimite
`Mcp-Param-Region: north` la fiecare apel:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Conform specificației, o adnotare este invalidă dacă valoarea ei este goală, nu este
un token RFC 9110 sau este duplicată de un alt caz de adnotare, fără diferențierea între majuscule și minuscule. De asemenea, este invalidă pentru
un `number`, `object`sau `array` parametru, ori pentru o proprietate
accesată prin `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
sau `$ref`. Clienții trebuie să elimine din lista de instrumente orice instrument cu o adnotare invalidă.
SDK-ul Python merge mai departe și refuză să înregistreze instrumentul.

> [!IMPORTANT]
> Proxy-urile, echilibratoarele de sarcină și jurnalele pot vedea valorile antetelor. Nu adnotați niciodată o
> parolă, o cheie API, un token sau date cu caracter personal. Specificația spune că serverele
> **NU AR TREBUI** să facă acest lucru.

Gatewayul transmite și un antet `Mcp-Param-*` pe care nu îl recunoaște, așa cum impune
specificația, dar acel antet nu modifică niciodată o decizie de politică.

## Autentificați, apoi autorizați pe baza corpului

Gatewayul execută două verificări separate, iar câte un test acoperă fiecare eșec
în mod independent.

**Autentificarea** răspunde la întrebarea „Cine apelează?”. Gatewayul verifică
semnătura, `iss`, `aud`și `exp`. Un token de la un alt emitent eșuează chiar
dacă include toate scopurile, iar un token emis pentru o altă resursă eșuează
deoarece publicul-țintă trebuie să fie URL-ul acestui gateway. Ambele primesc 401 `invalid_token`.
O cerere fără token primește 401 fără cod de eroare, plus `scope` și
`resource_metadata` astfel încât clientul să știe de unde să înceapă:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autorizarea** răspunde la întrebarea „Are voie acest apelant să facă ceea ce cere corpul?”. Gatewayul
citește numele instrumentului din corp (după ce confirmă că antetele corespund) și
caută scopul necesar. `slots:admin` implică `slots:book`, deoarece
serverele trebuie să țină cont de ierarhiile scopurilor. Lipsa unui scop produce o singură
provocare care enumeră toate scopurile necesare operațiunii:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Antetele proiectate nu autorizează niciodată. O cerere ale cărei antete indică
`get_forecast` în timp ce corpul apelează `book_slot` eșuează la verificarea antetelor înainte ca
orice logică privind scopurile să ruleze. Identitatea apelantului provine doar din revendicarea `sub`
tokenului. Gatewayul ignoră `clientInfo` și transmite doar o listă permisă de
antete, așa că un antet precum `X-User: admin` nu ajunge niciodată la server.

Serverul MCP validează din nou același token și reverifică scopurile, astfel încât o cerere
care ocolește gatewayul tot nu poate face mai mult decât permite tokenul său. Când
serverul apelează furnizorul, folosește propria acreditare, niciodată tokenul utilizatorului.

## Escaladați când lipsește un scop

Când gazda primește `403 insufficient_scope`, aceasta:

1. Citește `scope` din provocare.
2. Solicită reuniunea scopurilor cerute anterior cu scopurile
   din provocare. În Python, `union_scopes()` din `mcp.client.auth.utils` face acest lucru.
3. Execută fluxul de consimțământ. Emitentul laboratorului apelează o funcție de consimțământ pe care un test o poate configura
   să aprobe, să refuze sau să acorde doar unele scopuri.
4. Validează `iss` din răspunsul de autorizare față de emitentul înregistrat
   înainte de a valorifica codul (RFC 9207).
5. Reîncearcă o dată solicitarea inițială cu noul token și un nou ID de solicitare.

Clientul permite o singură autorizare suplimentară pentru fiecare server și operație. Dacă utilizatorul
refuză, clientul generează `StepUpDeclined`, păstrează tokenul existent și
nu mai solicită autorizare pentru operația respectivă. Apelurile deja permise de tokenul vechi
continuă să funcționeze. Dacă emitentul acordă doar o parte dintre domeniile de acces, reîncercarea
eșuează din nou, iar clientul se oprește în loc să intre într-o buclă.

> [!NOTE]
> Emitentul de laborator nu are redirecționare în browser, PKCE, descoperire sau înregistrare
> a clientului. Acesta arată doar logica de consimțământ, reuniune `iss`și reîncercare. Folosiți
> exemplul de autorizare [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> sau un furnizor real de identitate pentru fluxul complet de autorizare cu cod.

## Păstrarea unei urme pe parcursul hopului MCP

Gazda include contextul de urmărire W3C în `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Fiecare hop pornește un span copil cu același ID de urmă și un nou ID de span:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Spanurile gateway-ului și ale serverului sunt frați, deoarece gateway-ul redirecționează
corpul nemodificat, astfel încât `_meta.traceparent` indică în continuare spanul gazdei. Pentru ca
gateway-ul să fie părintele serverului, ar trebui să rescrie corpul pe care tocmai l-a
validat.

Pe hopul către furnizor, serverul trimite urma în antetele HTTP standard. Acesta
redirecționează `tracestate` doar dacă este `traceparent` analizat și păstrează doar cheile baggage aflate pe lista de permisiuni.
Elimină proprietățile membrilor delimitate prin punct și virgulă
deoarece lista de permisiuni pentru chei nu autorizează acele proprietăți. Astfel sunt eliminate
`user.email` atât ca membru separat, cât și ca proprietate a `tenant`. Un
`traceparent` malformat nu duce la eșuarea apelului. Serverul pornește o urmă nouă și elimină
`tracestate`, conform cerințelor W3C Trace Context.

## Reîncercarea unei solicitări cu răspuns pierdut fără un al doilea efect secundar

La 2026-07-28, un flux de răspuns defect pierde solicitarea aflată în curs. Nu există
redare `Last-Event-ID` din nou. Clientul trebuie să trimită solicitarea din nou cu un nou
ID de solicitare, așa că aplicația trebuie să facă reîncercarea sigură.

Gateway-ul de test redirecționează un apel `book_slot` , permite finalizarea rezervării, iar
apoi returnează un flux de evenimente gol. Clientul nu vede niciun răspuns și generează
`ResponseLost`. Apoi trimite aceleași argumente, inclusiv același
`operation_key`, cu un nou ID JSON-RPC. Magazinul de rezervări este indexat după apelant
și cheia operației, așa că returnează prima rezervare cu `replayed: true`
în loc să facă o altă rezervare. Un test corespunzător arată că o cheie nouă ar face două rezervări,
iar altul arată că reutilizarea unei chei cu argumente diferite eșuează.

> [!TIP]
> Generați cheia operației o singură dată pentru fiecare intenție a utilizatorului, înainte de prima
> încercare, și reutilizați-o pentru fiecare reîncercare a acelei intenții.

## Cerințe normative și practică de laborator

| Regulă | Nivel | Sursă | Dovezi din laborator |
| --- | --- | --- | --- |
| Trimiteți `Mcp-Method` la fiecare solicitare și `Mcp-Name` pe `tools/call`, `resources/read`, iar `prompts/get` | OBLIGATORIU | [Antete de solicitare standard](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Teste de rutare |
| Respingeți un antet de rutare lipsă sau necorespunzător cu 400 și `-32020` | TREBUIE | [Validare pe server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Teste de rutare |
| Un intermediar care se bazează pe antete oglindite respinge o versiune absentă sau mai veche | AR TREBUI | [Validare pe server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Teste de versiune |
| Serverele pot adnota parametri; clienții oglindesc adnotările și elimină instrumentele cu adnotări nevalide | POATE / TREBUIE | [Antete personalizate din parametrii instrumentului](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` de testare |
| Nu adnotați parametrii sensibili | NU AR TREBUI | [Instrumente: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` este singura valoare adnotată |
| Validați valorile antetelor în raport cu corpul; redirecționați antetele `Mcp-Param-*` nerecunoscute | TREBUIE | [Comportamentul serverului pentru antete personalizate](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` de testare |
| Validați antetul `Origin` și respingeți-l pe cel nevalid cu 403 | TREBUIE | [Securitate și endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Test de origine |
| Validați publicul tokenului; returnați 401 pentru un token nevalid sau expirat | TREBUIE | [Gestionarea tokenurilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Teste de autentificare |
| Nu transmiteți tokenul clientului către un API din amonte | NU TREBUIE | [Considerații de securitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Testul acreditărilor furnizorului |
| Returnați 403 cu `insufficient_scope`, `scope`, și `resource_metadata`, enumerând toate domeniile de acces necesare într-o singură provocare | AR TREBUI | [Erori de execuție pentru domenii de acces insuficiente](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Teste pentru domenii de acces |
| Țineți cont de ierarhiile domeniilor de acces | TREBUIE | [Flux de autorizare suplimentară](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` de testare |
| Solicitați reuniunea domeniilor de acces, reîncercați de cel mult câteva ori și urmăriți încercările | AR TREBUI | [Flux de autorizare suplimentară](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Teste de autorizare suplimentară |
| Validați un `iss` prezent înainte de a valorifica codul | TREBUIE | [Validarea răspunsului de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Teste RFC 9207 |
| Când este prezent, `traceparent`, `tracestate`, iar `baggage` respectă formatele W3C | TREBUIE | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Teste de urmărire |
| Emiteți din nou o solicitare dintr-un flux defect, cu un nou ID de solicitare | TREBUIE | [Element 9 din jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Teste pentru răspunsuri pierdute |
| Respingeți instrumentele necunoscute, permiteți doar antetele redirecționate aflate pe lista de permisiuni, filtrați baggage și folosiți o cheie de operație | Practică | Acest laborator | Toate grupurile de teste |

## Maparea verificărilor la Azure API Management (opțional)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) prezintă aceleași verificări sub forma unei politici Azure API
Management, urmând
[Configurarea limitei APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Folosește `validate-jwt` pentru autentificare, analizează corpul cu
`preserveContent: true`, compară `Mcp-Method`, `Mcp-Name`și
`Mcp-Param-Region` cu corpul, verifică domeniile de acces din tokenul validat și
redirecționează solicitarea cu `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` Este un exercițiu opțional netestat. Nu a fost implementat sau rulat. Testați
> această soluție într-o instanță API Management non-producție înainte de a vă baza pe ea. Testele
> Python și TypeScript reprezintă comportamentul de referință.

## Diferențe între SDK-uri pe care le veți observa

- **Adnotări nevalide:** Python generează `InvalidSignature` la înregistrarea
  instrumentului. TypeScript 2.4.0 înregistrează un avertisment și îl înregistrează oricum, așa că testul
  TypeScript verifică propriul analizor de adnotări al gateway-ului.
- **Verificări de rutare:** Funcția Python `classify_inbound_request()` verifică `Mcp-Name`.
  SDK-ul TypeScript păstrează intern verificările de prezență și nume, așa că
  `src/gateway.ts` le efectuează pe cont propriu.
- **Provocare pentru token lipsă:** Ambele gateway-uri de laborator nu trimit niciun cod de eroare când lipsește
  tokenul, conform recomandării din secțiunea 3.1 a RFC 6750. Metoda proprie
  a SDK-ului TypeScript `requireBearerAuth` adaugă `invalid_token`.
- **Topologie:** Python rulează gateway-ul, serverul și furnizorul ca trei ascultătoare
  loopback. TypeScript rulează doar gateway-ul pe loopback și apelează
  serverul și furnizorul în proces.

## Verificarea comportamentului

Python are 44 de teste în `test_gateway.py`, iar TypeScript are 27 de teste în
`test/gateway.test.ts`. Sunt offline și folosesc porturi loopback efemere.

| Criteriu | Test Python | Test TypeScript |
| --- | --- | --- |
| O solicitare validă fără `Mcp-Name` reușește | `test_tools_list_without_mcp_name_passes` | „tools/lista fără Mcp-Name reușește” |
| `Mcp-Name` este URI-ul pe `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Netestat în portare |
| Lipsă sau necorespunzător `Mcp-Method` primește 400 și `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „lipsa Mcp-Method este respinsă cu 400 și -32020”, „Mcp-Method care nu corespunde corpului este respins” |
| Lipsă sau necorespunzător `Mcp-Name` este respins și nu este redirecționat | `test_missing_mcp_name_on_tools_call_rejected` | „Mcp-Name care nu corespunde corpului este respins și nu este redirecționat”, „un apel tools/fără Mcp-Name este respins și nu este redirecționat” |
| Versiunea protocolului este verificată | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „versiunea de protocol lipsă produce -32020, iar o versiune mai veche produce -32022” |
| Antete repetate, `Origin`și GET sunt respinse | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | „un antet de rutare repetat este respins” |
| O adnotare `Mcp-Param-Region` validă este oglindită și validată | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „schema listată conține x-mcp-header, iar clientul SDK o oglindește” |
| O adnotare nevalidă este respinsă | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | „adnotări x-mcp-header valide și nevalide” |
| O nepotrivire între antet și/corp sau un antet `Mcp-Param` lipsă este respinsă | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | „un antet Region care nu corespunde corpului este respins și nu este redirecționat”, „un antet Region lipsă este respins” |
| Un antet `Mcp-Param` nerecunoscut este redirecționat și nu acordă nimic | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Netestat în portare |
| Autentificare: token lipsă, emitent, public, expirare, semnătură | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „un token lipsă primește 401 cu metadate despre resursă și fără cod de eroare”, „un token de la emitentul greșit primește 401 chiar și cu toate domeniile de acces”, „un token pentru altă resursă primește 401”, „un token expirat primește 401” |
| Autorizare: domenii de acces, separate de emitent | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „un domeniu de acces lipsă primește 403 insufficient_scope cu domeniul de acces care trebuie solicitat” |
| Antetele proiectate și `clientInfo` nu autorizează | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „antetele proiectate nu autorizează: antetele indică un instrument permis, iar corpul indică altul”, „identitatea provine din token, nu din clientInfo sau dintr-un antet” |
| Serverul verifică din nou domeniile de acces | `test_server_rechecks_scope_when_gateway_bypassed` | „serverul verifică din nou domeniile de acces când gateway-ul este ocolit” |
| Autorizare suplimentară: provocare, consimțământ, reuniune, o reîncercare | `test_step_up_challenge_consent_union_and_single_retry` | „provocare, consimțământ, reuniunea domeniilor de acces și o reîncercare” |
| Refuzul autorizării suplimentare păstrează accesul existent și nu intră în buclă | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „un refuz păstrează accesul existent și nu intră în buclă” |
| Reîncercările pentru autorizare suplimentară sunt limitate | `test_step_up_bounded_when_issuer_grants_subset` | „numărul reîncercărilor este limitat când emitentul acordă doar un subset” |
| RFC 9207 `iss` este verificat înainte de schimbul de coduri | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „RFC 9207: un iss greșit sau lipsă oprește procesul înainte de schimbul de tokenuri” |
| Același ID de urmă și legături părinte corecte către furnizor | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „același ID de urmă, ID-uri noi de span, tracestate păstrat, baggage sensibil eliminat” |
| `tracestate` păstrat, baggage sensibil eliminat, tokenul utilizatorului netransmis | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „același ID de urmă, ID-uri noi de span, tracestate păstrat, baggage sensibil eliminat” |
| Un `traceparent` malformat pornește o urmă nouă | `test_malformed_traceparent_starts_new_trace_not_rejected` | „un traceparent malformat pornește o urmă nouă în loc să ducă la eșuarea apelului” |
| Răspuns pierdut: ID nou, aceeași cheie, un singur efect secundar, fără `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „ID nou de solicitare, aceeași cheie de operație, o singură rezervare” |
| Un răspuns pierdut, fără încercări de reîncercare rămase, generează `ResponseLost` | `test_fresh_key_retry_would_double_book` | „un răspuns pierdut este semnalat ca ResponseLost când se epuizează încercările de reîncercare” |
| O cheie nouă permite două rezervări, iar reutilizarea unei chei cu argumente noi eșuează | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Neimplementat |
| Rezultatul demo-ului documentat corespunde | `test_documented_demo_output` | Nu se aplică |

## Ce nu acoperă acest laborator

- Un furnizor real de identitate, redirecționări în browser, PKCE, descoperirea
  serverului de autorizare, înregistrarea clientului și tokenuri de reîmprospătare.
- Un SDK și un exporter OpenTelemetry. Laboratorul înregistrează span-uri în memorie, astfel încât testele
  să le poată verifica.
- Memorarea în cache a răspunsurilor la gateway. Verificați pentru fiecare rezultat `cacheScope` înainte ca un
  intermediar partajat să îl memoreze în cache.
- Extensia Tasks, limitarea ratei și gestionarea cheilor în producție.

## Proveniența surselor

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, și
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (respinge o valoare nevalidă `x-mcp-header` la înregistrare) și
  `src/mcp/client/auth/utils.py` (`union_scopes` și
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) și
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Modelele din laborator urmează `02-Security/samples/cimd-dcr-auth` în acest
  depozit, fără a-l modifica.
- [Transportul Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  și [jurnalul modificărilor din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), și
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Reveniți la lecțiile despre [subiecte avansate](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->