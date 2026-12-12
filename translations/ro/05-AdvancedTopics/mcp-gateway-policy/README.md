# Politica gateway-ului: autorizează cererea pe care gateway-ul o redirecționează efectiv

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Multe implementări MCP plasează un gateway în fața serverului. Gateway-ul direcționează,
limitează rata și autorizează traficul, adesea fără să analizeze JSON. Începând cu
2026-07-28, clienții HTTP copiază metoda JSON-RPC, numele instrumentului sau al resursei
și argumentele selectate ale instrumentului în antete HTTP, pentru ca gateway-urile să poată face asta
cu costuri reduse. Aceste antete sunt afirmații făcute de client, nu fapte. În acest laborator,
vei construi un gateway care demonstrează că antetele corespund corpului, autentifică
tokenul și apoi autorizează pe baza tokenului și a corpului pe care îl redirecționează, niciodată doar pe baza
unui antet.

Imaginează-ți recepția unei clădiri de birouri. Abțibildul de vizitator spune „Etajul 3,
întâlnire cu Sam”. Agentul de pază verifică dacă abțibildul corespunde rezervării din
registrul vizitatorilor, îți verifică actul de identitate și ia o decizie pe baza rezervării și a actului
de identitate. Dacă abțibildul nu corespunde rezervării, te trimite înapoi la recepție,
iar un abțibild, de unul singur, nu deschide niciodată o ușă.

## Obiective de învățare

- Verifică `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`și `Mcp-Param-*`
  față de corpul JSON-RPC și respinge o nepotrivire cu HTTP 400 și `-32020`.
- Adnotează un argument de instrument care nu este secret folosind `x-mcp-header`și recunoaște
  adnotările interzise de specificație.
- Păstrează autentificarea (semnătură, emitent, audiență, expirare) separată de
  autorizare (scopuri)și demonstrează că antetele proiectate nu acordă niciodată acces.
- Returnează o `403 insufficient_scope` provocare, apoi efectuează o escaladare limitată care
  solicită reuniunea scopurilor și gestionează situația în care utilizatorul refuză.
- Propagă `traceparent`, `tracestate`și `baggage` W3C prin hop-ul MCP către un
  furnizor din aval și elimină datele sensibile pe parcurs.
- Reîncearcă o scriere al cărei răspuns s-a pierdut cu un nou ID de cerere și aceeași
  cheie de operație, astfel încât scrierea să aibă loc o singură dată.

## Condiții preliminare

Parcurge [Salutul MCP protejat prin OAuth](../mcp-oauth2-demo/README.md),
[Direcționarea cererilor de instrumente MCP](../mcp-routing/README.md)și
[Cererile fără stare și identificatorii expliciți](../../03-GettingStarted/17-stateless-core/README.md).
Exemplul de autorizare [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
prezintă verificările antetelor și RFC 9207 pe care se bazează acest laborator.

| Limbaj | Runtime | SDK fixat la versiune | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluție Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` și `@modelcontextprotocol/client` 2.4.0 | [Soluție TypeScript](solution/typescript/README.md) |

Nu ai nevoie de un abonament cloud, de un furnizor real de identitate sau de acreditări
de producție. Totul rulează pe `127.0.0.1` cu un emitent local a cărui cheie de semnare
este publică intenționat, așa că nu o reutiliza niciodată. Politica Azure API Management
de la finalul acestei lecții este o opțiune suplimentară, netestată.

## Fluxul cererii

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

| Componentă | Python | TypeScript | Rol |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Validează, autentifică și autorizează, înregistrează o span și redirecționează octeții exacți pe care i-a verificat. |
| Server MCP | `server.py` | `src/server.ts` | Expune `get_forecast(region)` și `book_slot(operation_key, region, slot)`, reverifică scopurile și apelează furnizorul. |
| Client gazdă | `client.py` | `src/client.ts` | Copiază antetele, escaladează scopurile, propagă contextul de urmărire și reîncearcă în siguranță cererile cu răspunsuri pierdute. |
| Emitentul laboratorului | `tokens.py` | `src/tokens.ts` | Emite și verifică tokenuri HS256 și simulează consimțământul și schimbul de coduri. |

## Rulează laboratorul

Din [`solution/python`](solution/python/README.md), instalează SDK-ul fixat la versiune și
rulează clientul gazdă. Acesta pornește furnizorul, serverul MCP și gateway-ul
pe porturi loopback libere.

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

| Rezultat | Ce demonstrează |
| --- | --- |
| `tools/list` | Niciun instrument nu este exclus, așa că ambele `x-mcp-header` adnotări sunt valide. |
| `same_trace` | Span-ul serverului are același ID de urmă ca cel al gazdei. |
| `provider hop` | Gazda a trimis `tenant=contoso,user.email=alice@example.com`. Doar membrul `tenant` de pe lista de permisiuni a ajuns la furnizor. |
| `step-up consent` | Tokenul avea `forecast:read`. `book_slot` Provocarea a solicitat `slots:book`, iar clientul a cerut reuniunea ambelor. |
| `book_slot` | Gateway-ul a eliminat primul răspuns după confirmarea rezervării. Reîncercarea a folosit un nou ID de cerere și aceeași cheie de operație, astfel încât depozitul de date a redat rezervarea în loc să creeze una nouă. |

Soluția TypeScript conține doar teste. Din
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Verifică antetele de rutare în raport cu corpul

Un client Streamable HTTP trimite aceste antete la fiecare POST. Un gateway poate
să le citească fără să analizeze JSON, așa că trebuie mai întâi să verifice că sunt adevărate.

| Antet | Sursa din corp | Obligatoriu pentru |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Fiecare cerere |
| `Mcp-Method` | `method` | Fiecare cerere |
| `Mcp-Name` | `params.name` | `tools/call` și `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

O metodă care nu numește nimic, precum `tools/list` sau `server/discover`, nu are
`Mcp-Name`, iar gateway-ul o acceptă:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Pornește de la o cerere validă și schimbă un singur lucru; gateway-ul o respinge
înainte de a redirecționa ceva. Acestea sunt aceleași cazuri negative pe care
[exemplul de securitate 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
le trimite serverului său:

| Modificare adusă unei cereri valide | Rezultat | Test Python |
| --- | --- | --- |
| Elimină `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Trimite `Mcp-Method: tools/list` cu `tools/call` corp | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Trimite `tools/call` fără `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Trimite `resources/read` cu `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Elimină `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Trimite `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` cu `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Cererea validă `tools/list` de mai sus, fără `Mcp-Name`, este
`test_tools_list_without_mcp_name_passes`.

Pentru `resources/read`, `Mcp-Name` transportă URI-ul, de exemplu
`Mcp-Name: forecast://regions`. O valoare care nu poate fi transmisă ca ASCII simplu folosește
marcajul `=?base64?...?=` , iar gateway-ul o decodifică înainte de comparație.

Gateway-ul își execută verificările într-o ordine fixă, iar fiecare eșec oprește
cererea înainte ca ceva să fie redirecționat:

1. Respinge o cerere din browser `Origin` (403), un corp care nu este JSON (415)sau un corp mai mare de
   64 KB (413).
2. Autentifică tokenul bearer (401).
3. Analizează o singură cerere JSON-RPC (`-32700` sau `-32600`).
4. Respinge un antet de rutare repetat, un `MCP-Protocol-Version`
   (`-32020`)lipsă sau o versiune pe care gateway-ul nu o acceptă (`-32022`).
5. Verifică `Mcp-Method` și `Mcp-Name` în raport cu corpul (`-32020`).
6. Caută instrumentul sau metoda în politica gateway-ului. Orice element care nu este listat este
   403 `access_denied`.
7. Verifică fiecare antet `Mcp-Param-*` în raport cu argumentele instrumentului (`-32020`).
8. Verifică scopurile (403 `insufficient_scope`).
9. Înregistrează un span al gateway-ului și redirecționează octeții validați.

Un antet care nu corespunde corpului primește HTTP 400 și o eroare JSON-RPC,
de exemplu:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Copiază un argument care nu este secret folosind `Mcp-Param-Region`

Un server poate solicita clienților să copieze un argument al instrumentului într-un `Mcp-Param-{Name}`
antet. Regiunea pentru prognoză nu este secretă, așa că serverul Python o adnotează:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` apoi returnează această schemă de proprietăți, iar clientul trimite
`Mcp-Param-Region: north` la fiecare apel:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Specificația consideră adnotarea nevalidă dacă valoarea ei este goală, nu este
un token RFC 9110 sau se repetă o altă adnotare fără diferențierea dintre majuscule și minuscule. Este
de asemenea nevalidă pentru o `number`, `object`sau un `array` parametru, precum și pentru o proprietate
accesată prin `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
sau `$ref`. Clienții trebuie să elimine instrumentele cu adnotări nevalide din lista lor de
instrumente. SDK-ul Python merge mai departe și refuză să înregistreze instrumentul.

> [!IMPORTANT]
> Proxy-urile, echilibratoarele de încărcare și jurnalele pot vedea valorile antetelor. Nu adnota niciodată o
> parolă, o cheie API, un token sau date cu caracter personal. Specificația spune că serverele
> **NU AR TREBUI** să facă acest lucru.

Gateway-ul redirecționează și un antet `Mcp-Param-*` pe care nu îl recunoaște, conform cerințelor
specificației, însă acel antet nu schimbă niciodată o decizie de politică.

## Autentifică, apoi autorizează pe baza corpului

Gateway-ul efectuează două verificări separate, iar câte un test acoperă fiecare eșec
în mod independent.

**Autentificarea** răspunde la întrebarea „Cine face apelul?”. Gateway-ul verifică
semnătura, `iss`, `aud`și `exp`. Un token de la un alt emitent eșuează chiar
și când conține toate scopurile, iar un token emis pentru altă resursă eșuează
deoarece audiența trebuie să fie URL-ul acestui gateway. Ambele primesc 401 `invalid_token`.
O cerere fără token primește 401 fără cod de eroare, plus `scope` și
`resource_metadata` astfel încât clientul să știe de unde să înceapă:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autorizarea** răspunde la întrebarea „Are acest apelant permisiunea să facă ce solicită corpul?”. Gateway-ul
citește numele instrumentului din corp (după ce confirmă că antetele corespund acestuia) și
caută scopul necesar. `slots:admin` implică `slots:book`, deoarece
serverele trebuie să țină cont de ierarhiile scopurilor. Lipsa unui scop generează o singură
provocare care enumeră toate scopurile necesare operației:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Antetele proiectate nu autorizează niciodată. O cerere ale cărei antete indică
`get_forecast` în timp ce corpul apelează `book_slot` eșuează la verificarea antetelor înainte să
ruleze orice logică privind scopurile. Identitatea apelantului provine doar din `sub`
revendicarea tokenului. Gateway-ul ignoră `clientInfo` și redirecționează doar o listă de permisiuni de
antete, așa că un antet precum `X-User: admin` nu ajunge niciodată la server.

Serverul MCP validează din nou același token și reverifică scopurile, astfel încât o cerere
care ocolește gateway-ul nu poate face mai mult decât permite tokenul. Când
serverul apelează furnizorul, folosește propriile acreditări, niciodată tokenul utilizatorului.

## Escaladează când lipsește un scop

Când gazda primește `403 insufficient_scope`, aceasta:

1. Citește `scope` din provocare.
2. Solicită reuniunea scopurilor solicitate anterior și a celor indicate în provocare.
   În Python, `union_scopes()` din `mcp.client.auth.utils` face acest lucru.
3. Rulează fluxul de consimțământ. Emitentul laboratorului apelează o funcție de răspuns la consimțământ pe care un test o poate configura
   să aprobe, să refuze sau să acorde doar unele scopuri.
4. Validează `iss` în răspunsul de autorizare în raport cu emitentul înregistrat
   înainte de a schimba codul (RFC 9207).
5. Reîncearcă o singură dată cererea inițială cu noul token și un nou ID de cerere.

Clientul permite o singură autorizare suplimentară pentru fiecare server și operație. Dacă utilizatorul
refuză, clientul generează `StepUpDeclined`, păstrează tokenul existent și
nu mai solicită autorizarea pentru operația respectivă. Apelurile permise deja de tokenul vechi
continuă să funcționeze. Dacă emitentul acordă doar o parte dintre domeniile de aplicare, reîncercarea
eșuează din nou, iar clientul se oprește în loc să intre într-o buclă.

> [!NOTE]
> Emitentul de laborator nu oferă redirecționare prin browser, PKCE, descoperire sau înregistrarea
> clientului. Afișează doar logica de consimțământ, uniune, `iss`și reîncercare. Folosește
> exemplul de autorizare [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> sau un furnizor real de identitate pentru fluxul complet al codului de autorizare.

## Păstrarea unei urme pe parcursul saltului MCP

Gazda introduce contextul de urmărire W3C în `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Fiecare salt pornește un interval copil cu același ID de urmă și un ID de interval nou:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Intervalele gateway-ului și serverului sunt intervale surori, deoarece gateway-ul redirecționează
corpul neschimbat, astfel încât `_meta.traceparent` indică în continuare intervalul gazdei. Pentru ca
gateway-ul să fie părintele serverului, ar trebui să rescrie corpul pe care tocmai l-a
validat.

Pe saltul către furnizor, serverul trimite urma în antetele HTTP standard. El
redirecționează `tracestate` doar atunci când este `traceparent` analizat și păstrează numai cheile de bagaj permise.
Elimină proprietățile membrilor separate prin punct și virgulă
deoarece lista de permisiuni pentru chei nu autorizează acele proprietăți. Astfel, elimină
`user.email` atât ca membru separat, cât și ca proprietate pe `tenant`. Un
`traceparent` malformat nu face apelul să eșueze. Serverul începe o urmă nouă și elimină
`tracestate`, conform cerințelor W3C Trace Context.

## Reîncearcă o cerere cu răspuns pierdut fără un al doilea efect secundar

La 2026-07-28, un flux de răspuns defect pierde cererea aflată în curs. Nu există
o `Last-Event-ID` retransmitere. Clientul trebuie să trimită din nou cererea cu un nou
ID de cerere, așadar aplicația ta trebuie să facă reîncercarea sigură.

Gateway-ul de test redirecționează un apel `book_slot` , permite confirmarea rezervării și
apoi returnează un flux de evenimente gol. Clientul nu vede niciun răspuns și generează
`ResponseLost`. Apoi trimite aceleași argumente, inclusiv aceeași
`operation_key`, cu un ID JSON-RPC nou. Magazinul de rezervări este indexat după apelant
și cheia operației, așa că returnează prima rezervare cu `replayed: true`
în loc să facă o altă rezervare. Un test corespunzător arată că o cheie nouă ar crea două rezervări,
iar altul arată că reutilizarea unei chei cu argumente diferite eșuează.

> [!TIP]
> Generează cheia operației o singură dată pentru fiecare intenție a utilizatorului, înainte de prima
> încercare, și reutilizeaz-o la fiecare reîncercare a acelei intenții.

## Cerințe normative și practici de laborator

| Regulă | Nivel | Sursă | Dovezi din laborator |
| --- | --- | --- | --- |
| Trimite `Mcp-Method` la fiecare cerere și `Mcp-Name` la `tools/call`, `resources/read`, și `prompts/get` | OBLIGATORIU | [Antete standard ale cererii](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Teste de rutare |
| Respinge cu 400 un antet de rutare absent sau care nu corespunde și `-32020` | TREBUIE | [Validare pe server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Teste de rutare |
| Un intermediar care se bazează pe antete oglindite respinge o versiune absentă sau mai veche | AR TREBUI | [Validare pe server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Teste de versiune |
| Serverele POT adnota parametri; clienții oglindesc adnotările și elimină instrumentele cu adnotări nevalide | POATE / TREBUIE | [Antete personalizate din parametrii instrumentului](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` de testare |
| Nu adnota parametrii sensibili | NU AR TREBUI | [Instrumente: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` este singura valoare adnotată |
| Validează valorile antetelor în raport cu corpul; redirecționează antetele `Mcp-Param-*` nerecunoscute | TREBUIE | [Comportamentul serverului pentru antete personalizate](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` teste |
| Validează antetul `Origin` și respinge-l cu 403 dacă este nevalid | TREBUIE | [Securitate și endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Test de origine |
| Validează audiența tokenului; returnează 401 pentru un token nevalid sau expirat | TREBUIE | [Gestionarea tokenurilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Teste de autentificare |
| Nu transmite tokenul clientului către un API upstream | NU TREBUIE | [Considerații de securitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Testarea acreditărilor furnizorului |
| Returnează 403 cu `insufficient_scope`, `scope`, și `resource_metadata`, enumerând toate domeniile de aplicare necesare într-o singură provocare | AR TREBUI | [Erori de execuție pentru domeniu de aplicare insuficient](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Teste pentru domenii de aplicare |
| Ține cont de ierarhiile domeniilor de aplicare | TREBUIE | [Fluxul de autorizare suplimentară](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` test |
| Solicită uniunea domeniilor de aplicare, reîncearcă de cel mult câteva ori și urmărește încercările | AR TREBUI | [Fluxul de autorizare suplimentară](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Teste de autorizare suplimentară |
| Validează un `iss` prezent înainte de a schimba codul | TREBUIE | [Validarea răspunsului de autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Teste RFC 9207 |
| Când este prezent, `traceparent`, `tracestate`, iar `baggage` trebuie să respecte formatele W3C | TREBUIE | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Teste de urmărire |
| Retrimite o cerere dintr-un flux defect cu un ID de cerere nou | TREBUIE | [Elementul 9 din jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Teste pentru răspunsuri pierdute |
| Respinge instrumentele necunoscute, permite doar antetele redirecționate dintr-o listă, filtrează bagajul și folosește o cheie de operație | Practică | Acest laborator | Toate grupurile de teste |

## Maparea verificărilor la Azure API Management (opțional)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) prezintă aceleași verificări sub forma unei politici Azure API
Management, urmând
[Configurarea limitei APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Folosește `validate-jwt` pentru autentificare, analizează corpul cu
`preserveContent: true`, compară `Mcp-Method`, `Mcp-Name`, și
`Mcp-Param-Region` cu corpul, verifică domeniile de aplicare din tokenul validat și
redirecționează cererea cu `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` este o opțiune neobligatorie, netestată. Nu a fost implementată sau rulată. Testeaz-o
> într-o instanță non-producție de API Management înainte de a te baza pe ea. Testele
> Python și TypeScript definesc comportamentul de referință.

## Diferențe între SDK-uri pe care le vei observa

- **Adnotări nevalide:** Python generează `InvalidSignature` la înregistrarea
  instrumentului. TypeScript 2.4.0 înregistrează un avertisment și îl înregistrează oricum, astfel încât testul
  TypeScript verifică propriul scaner de adnotări al gateway-ului.
- **Verificări de rutare:** Metoda `classify_inbound_request()` Python verifică `Mcp-Name`.
  SDK-ul TypeScript păstrează intern verificările de prezență și de nume, așa că
  `src/gateway.ts` le efectuează el însuși.
- **Provocare pentru token lipsă:** Ambele gateway-uri de laborator nu trimit niciun cod de eroare când lipsește
  tokenul, conform recomandării din secțiunea 3.1 a RFC 6750. Propriul
  cod `requireBearerAuth` al SDK-ului TypeScript adaugă `invalid_token`.
- **Topologie:** Python rulează gateway-ul, serverul și furnizorul ca trei ascultătoare
  loopback. TypeScript rulează doar gateway-ul pe loopback și apelează
  serverul și furnizorul în proces.

## Verificarea comportamentului

Python are 44 de teste în `test_gateway.py`, iar TypeScript are 27 de teste în
`test/gateway.test.ts`. Testele sunt offline și folosesc porturi loopback efemere.

| Criteriu | Test Python | Test TypeScript |
| --- | --- | --- |
| O cerere validă fără `Mcp-Name` reușește | `test_tools_list_without_mcp_name_passes` | „tools/list fără Mcp-Name reușește” |
| `Mcp-Name` este URI-ul pe `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Neimplementat |
| Lipsa sau neconcordanța `Mcp-Method` primește 400 și `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „Mcp-Method lipsă este respins cu 400 și -32020”, „Mcp-Method care nu corespunde corpului este respins” |
| Lipsa sau neconcordanța `Mcp-Name` este respins și nu este redirecționat | `test_missing_mcp_name_on_tools_call_rejected` | „Mcp-Name care nu corespunde corpului este respins și nu este redirecționat”, „un apel tools/fără Mcp-Name este respins și nu este redirecționat” |
| Versiunea protocolului este verificată | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „versiunea de protocol lipsă produce -32020, iar una mai veche produce -32022” |
| Antetele repetate, `Origin`, și GET sunt respinse | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | „un antet de rutare repetat este respins” |
| O adnotare `Mcp-Param-Region` validă este oglindită și validată | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „schema listată conține x-mcp-header, iar clientul SDK o oglindește” |
| O adnotare nevalidă este respinsă | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | „adnotări x-mcp-header valide și nevalide” |
| O neconcordanță între antetul/și corp sau un antet `Mcp-Param` lipsă este respinsă | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | „un antet Region care nu corespunde corpului este respins și nu este redirecționat”, „un antet Region lipsă este respins” |
| Un antet `Mcp-Param` nerecunoscut este redirecționat și nu acordă nimic | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Neimplementat |
| Autentificare: token lipsă, emitent, audiență, expirare, semnătură | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „un token lipsă primește 401 cu metadate de resursă și fără cod de eroare”, „un token de la emitentul greșit primește 401 chiar și cu toate domeniile de aplicare”, „un token pentru altă resursă primește 401”, „un token expirat primește 401” |
| Autorizare: domenii de aplicare, separate de emitent | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „un domeniu de aplicare lipsă primește 403 insufficient_scope cu domeniul de aplicare care trebuie solicitat” |
| Antetele proiectate și `clientInfo` nu autorizează | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „antetele proiectate nu autorizează: antetele indică un instrument permis, corpul indică altul”, „identitatea provine din token, nu din clientInfo sau dintr-un antet” |
| Serverul verifică din nou domeniile de aplicare | `test_server_rechecks_scope_when_gateway_bypassed` | „serverul verifică din nou domeniile de aplicare când gateway-ul este ocolit” |
| Autorizare suplimentară: provocare, consimțământ, uniune, o reîncercare | `test_step_up_challenge_consent_union_and_single_retry` | „provocare, consimțământ, uniunea domeniilor de aplicare și o reîncercare” |
| Refuzul autorizării suplimentare păstrează accesul existent și nu intră în buclă | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „un refuz păstrează accesul existent și nu intră în buclă” |
| Reîncercările pentru autorizarea suplimentară sunt limitate | `test_step_up_bounded_when_issuer_grants_subset` | „reîncercările sunt limitate când emitentul acordă doar un subset” |
| RFC 9207 `iss` este verificat înainte de schimbul codului | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „RFC 9207: o valoare iss greșită sau absentă oprește procesul înainte de schimbul tokenului” |
| Același ID de urmă și legături corecte către părintele furnizorului | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „același ID de urmă, ID-uri de interval noi, tracestate păstrat, bagaj sensibil eliminat” |
| `tracestate` păstrat, bagaj sensibil eliminat, tokenul utilizatorului netransmis | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „același ID de urmă, ID-uri de interval noi, tracestate păstrat, bagaj sensibil eliminat” |
| Un `traceparent` malformat pornește o urmă nouă | `test_malformed_traceparent_starts_new_trace_not_rejected` | „un traceparent malformat pornește o urmă nouă în loc să facă apelul să eșueze” |
| Răspuns pierdut: ID nou, aceeași cheie, un singur efect secundar, fără `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „ID de cerere nou, aceeași cheie de operație, o singură rezervare” |
| Un răspuns pierdut, fără reîncercări rămase, generează `ResponseLost` | `test_fresh_key_retry_would_double_book` | „un răspuns pierdut este raportat ca ResponseLost când se epuizează reîncercările” |
| O cheie nouă înregistrează de două ori, iar reutilizarea unei chei cu argumente noi eșuează | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Neportat |
| Rezultatul demonstrativ documentat corespunde | `test_documented_demo_output` | Nu se aplică |

## Ce nu acoperă acest laborator

- Un furnizor de identitate real, redirecționări ale browserului, PKCE, descoperirea serverului de autorizare,
  înregistrarea clienților și tokenuri de reîmprospătare.
- Un SDK OpenTelemetry și un exportator. Laboratorul înregistrează span-uri în memorie, astfel încât testele
  să le poată verifica.
- Memorarea în cache a răspunsurilor la gateway. Verificați valoarea fiecărui rezultat `cacheScope` înainte ca un
  intermediar partajat să îl memoreze în cache.
- Extensia Tasks, limitarea ratei și gestionarea cheilor în producție.

## Proveniența surselor

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, și
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (respinge un `x-mcp-header` invalid la înregistrare) și
  `src/mcp/client/auth/utils.py` (`union_scopes` și
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) și
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Modelele din laborator urmează `02-Security/samples/cimd-dcr-auth` din acest
  depozit, fără a-l modifica.
- [Transport HTTP cu fluxuri](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  și [jurnalul de modificări din 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), și
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Reveniți la lecțiile [Subiecte avansate](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->