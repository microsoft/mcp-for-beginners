# Politika prehoda: pooblastite zahtevo, ki jo prehod dejansko posreduje

> Ta lekcija obravnava [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Številne uvedbe MCP postavijo prehod pred strežnik. Prehod usmerja,
omejuje hitrost in pooblašča promet, pogosto brez razčlenjevanja JSON-a. Od
2026-07-28 odjemalci HTTP kopirajo metodo JSON-RPC, ime orodja ali vira
in izbrane argumente orodja v glave HTTP, da lahko prehodi to počnejo
z malo stroški. Te glave so trditve odjemalca, ne dejstva. V tej vaji
zgradite prehod, ki dokaže, da se glave ujemajo s telesom, overi
žeton in nato odobri dostop na podlagi žetona in telesa, ki ga posreduje, nikoli zgolj na podlagi
glave.

Predstavljajte si vhodno recepcijo poslovne stavbe. Na vaši nalepki za obiskovalce piše »3. nadstropje,
sestanek s Samom.« Varovalo preveri, ali se nalepka ujema z rezervacijo v
evidenci obiskovalcev, preveri vašo osebno izkaznico in se odloči na podlagi rezervacije in
osebne izkaznice. Če se nalepka ne ujema z rezervacijo, vas pošlje nazaj na recepcijo,
sama nalepka pa nikoli ne odpre vrat.

## Cilji učenja

- Preverite `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, in `Mcp-Param-*`
  glede na telo JSON-RPC ter ob neujemanjih zavrnite zahtevo z odgovorom HTTP 400 in `-32020`.
- Označite neobčutljiv argument orodja z `x-mcp-header`in prepoznajte
  oznake, ki jih specifikacija prepoveduje.
- Overjanje naj bo (podpis, izdajatelj, ciljna skupina, potek veljavnosti) ločeno od
  pooblaščanja (obsegi), in dokažite, da preslikane glave nikoli ne omogočijo dostopa.
- Vrnite `403 insufficient_scope` izziv, nato izvedite omejen postopek za pridobitev višjih pravic, ki
  zahteva združitev obsegov in obravnava uporabnika, ki zahtevo zavrne.
- Prenesite kontekst sledenja W3C `traceparent`, `tracestate`, in `baggage` prek skoka MCP do
  ponudnika v nadaljnji verigi ter na poti odstranite občutljive podatke.
- Ponovite zapisovalno zahtevo, katere odgovor se je izgubil, z novim ID-jem zahteve in istim
  ključem operacije, da se zapis izvede samo enkrat.

## Predpogoji

Dokončajte lekcije [Pozdrav MCP, zaščiten z OAuth](../mcp-oauth2-demo/README.md),
[Usmerjanje zahtev za orodja MCP](../mcp-routing/README.md), in
[Brezstanjne zahteve in eksplicitni ročaji](../../03-GettingStarted/17-stateless-core/README.md).
Primer [avtorizacije CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
predstavlja preverjanje glave in RFC 9207, na katerih temelji ta vaja.

| Jezik | Okolje izvajanja | Zaklenjeni SDK | Navodila |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rešitev v Pythonu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` in `@modelcontextprotocol/client` 2.4.0 | [Rešitev v TypeScriptu](solution/typescript/README.md) |

Ne potrebujete naročnine na oblak, pravega ponudnika identitete ali produkcijskih
poverilnic. Vse se izvaja na `127.0.0.1` z lokalnim izdajateljem, katerega podpisni
ključ je namenoma javen, zato ga nikoli ne uporabite znova. Pravilnik Azure API Management
na koncu te lekcije je neobvezna izbirna vsebina, ki ni bila preizkušena.

## Potek zahteve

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

Vsaka rešitev ima iste štiri dele:

| Del | Python | TypeScript | Kaj počne |
| --- | --- | --- | --- |
| Prehod | `gateway.py` | `src/gateway.ts` | Preverja, overja in pooblašča, zabeleži razpon ter posreduje natančne bajte, ki jih je preveril. |
| Strežnik MCP | `server.py` | `src/server.ts` | Izpostavi `get_forecast(region)` in `book_slot(operation_key, region, slot)`, znova preveri obsege in pokliče ponudnika. |
| Odjemalec gostitelja | `client.py` | `src/client.ts` | Zrcali glave, pridobi višje obsege, posreduje kontekst sledenja in varno ponavlja zahteve ob izgubljenih odgovorih. |
| Izdajatelj za vajo | `tokens.py` | `src/tokens.ts` | Izdaja in preverja žetone HS256 ter izvaja ponarejeno soglasje in izmenjavo kode. |

## Zaženite vajo

V imeniku [`solution/python`](solution/python/README.md)namestite zaklenjeni SDK in
zaženite odjemalca gostitelja. Zažene ponudnika, strežnik MCP in prehod
na prostih lokalnih vratih povratne zanke.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Pričakovani izpis:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Izpis | Kaj prikazuje |
| --- | --- |
| `tools/list` | Nobeno orodje ni izključeno, zato sta obe `x-mcp-header` oznaki veljavni. |
| `same_trace` | Razpon strežnika ima isti ID sledenja kot gostiteljev. |
| `provider hop` | Gostitelj je poslal `tenant=contoso,user.email=alice@example.com`. Samo dovoljeni `tenant` član je dosegel ponudnika. |
| `step-up consent` | Žeton je imel `forecast:read`. `book_slot` Izziv je zahteval `slots:book`, odjemalec pa je zahteval združitev obeh. |
| `book_slot` | Prehod je zavrgel prvi odgovor, potem ko je bila rezervacija potrjena. Pri ponovnem poskusu je uporabil nov ID zahteve in isti ključ operacije, zato je shramba vrnila obstoječo rezervacijo namesto ustvarjanja druge. |

Rešitev v TypeScriptu vsebuje samo preizkuse. Iz imenika
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Preverite usmerjevalne glave glede na telo

Odjemalec Streamable HTTP pošlje te glave pri vsakem POST-u. Prehod jih lahko
prebere brez razčlenjevanja JSON-a, zato mora najprej dokazati, da so resnične.

| Glava | Vir v telesu | Obvezno pri |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Vsaki zahtevi |
| `Mcp-Method` | `method` | Vsaki zahtevi |
| `Mcp-Name` | `params.name` | `tools/call` in `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Metoda, ki ne poimenuje ničesar, na primer `tools/list` ali `server/discover`, nima
`Mcp-Name`, zato jo prehod sprejme:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Izhajajte iz veljavne zahteve in spremenite eno stvar; prehod jo zavrne
pred posredovanjem. To so isti negativni primeri, ki jih
[varnostni primer 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
pošlje svojemu strežniku:

| Sprememba veljavne zahteve | Rezultat | Preizkus v Pythonu |
| --- | --- | --- |
| Odstranite `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Pošljite `Mcp-Method: tools/list` z `tools/call` telesom | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Pošljite `tools/call` brez `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Pošljite `resources/read` z `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Odstranite `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Pošljite `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` z `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Zgornja veljavna `tools/list` zahteva, brez `Mcp-Name`, je
`test_tools_list_without_mcp_name_passes`.

Za `resources/read`, `Mcp-Name` vrednost vsebuje URI, na primer
`Mcp-Name: forecast://regions`. Vrednost, ki je ni mogoče prenesti kot navaden ASCII, uporablja
sentinel `=?base64?...?=` , prehod pa jo dekodira pred primerjavo.

Prehod izvaja preverjanja v določenem vrstnem redu in vsaka napaka ustavi
zahtevo, preden se kar koli posreduje naprej:

1. Zavrnite zahtevo iz brskalnika `Origin` (403), telo, ki ni JSON (415), ali telo, večje od
   64 KB (413).
2. Overite nosilniški žeton (401).
3. Razčlenite eno zahtevo JSON-RPC (`-32700` ali `-32600`).
4. Zavrnite podvojeno usmerjevalno glavo, manjkajočo `MCP-Protocol-Version`
   (`-32020`)ali različico, ki je prehod ne podpira (`-32022`).
5. Preverite `Mcp-Method` in `Mcp-Name` glede na telo (`-32020`).
6. V pravilniku prehoda poiščite orodje ali metodo. Vse, česar ni na seznamu, je zavrnjeno
   403 `access_denied`.
7. Preverite vsako `Mcp-Param-*` glavo glede na argumente orodja (`-32020`).
8. Preverite obsege (403 `insufficient_scope`).
9. Zabeležite razpon prehoda in posredujte preverjene bajte.

Če se glava ne ujema s telesom, vrnite HTTP 400 in napako JSON-RPC,
na primer:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Zrcalite neobčutljiv argument z `Mcp-Param-Region`

Strežnik lahko od odjemalcev zahteva, da kopirajo argument orodja v `Mcp-Param-{Name}`
glavo. Regija za vremensko napoved ni skrivnost, zato jo strežnik Python označi:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` nato vrne to shemo lastnosti, odjemalec pa pošlje
`Mcp-Param-Region: north` pri vsakem klicu:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Po specifikaciji je oznaka neveljavna, če je njena vrednost prazna, ni
žeton RFC 9110 ali če se ponovi druga oznaka, pri čemer se ne razlikujejo velike in male črke. Prav tako je neveljavna pri
parametru `number`, `object`ali `array` na lastnosti
ki je dosegljiva prek `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
ali `$ref`. Odjemalci morajo orodje z neveljavno oznako odstraniti s svojega
seznama orodij. SDK za Python gre še dlje in zavrne registracijo orodja.

> [!IMPORTANT]
> Posredniki, izravnalniki obremenitve in dnevniki lahko vidijo vrednosti glav. Nikoli ne označujte
> gesla, ključa API, žetona ali osebnih podatkov. Specifikacija pravi, da strežniki
> **NE BI SMELI** tega početi.

Prehod posreduje tudi glavo `Mcp-Param-*` , ki je ne prepozna, kot zahteva
specifikacija, vendar ta glava nikoli ne vpliva na odločitev pravilnika.

## Najprej overite, nato pooblastite na podlagi telesa

Prehod izvede dve ločeni preverjanji, preizkus pa pokriva vsako napako posebej.
zase.

**Overjanje** odgovarja na vprašanje »Kdo kliče?« Prehod preveri
podpis, `iss`, `aud`in `exp`. Žeton drugega izdajatelja ne uspe niti
če vsebuje vse obsege, žeton, izdan za drug vir, pa ne uspe, ker mora biti ciljna skupina URL tega prehoda. Oboje povzroči odgovor 401
. `invalid_token`.
Zahteva brez žetona vrne 401 brez kode napake ter `scope` in
`resource_metadata` , da odjemalec ve, kje začeti:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Pooblaščanje** odgovarja na vprašanje »Ali lahko ta klicatelj stori, kar zahteva telo?« Prehod
prebere ime orodja iz telesa (potem ko potrdi, da se glave ujemajo z njim) in
poišče zahtevani obseg. `slots:admin` vključuje `slots:book`, saj
morajo strežniki upoštevati hierarhije obsegov. Če obseg manjka, se vrne en sam
izziv, v katerem so navedeni vsi obsegi, ki jih operacija potrebuje:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Preslikane glave ne omogočajo pooblastitve. Zahteva, katere glave poimenujejo
`get_forecast` , medtem ko telo kliče `book_slot` , ne uspe pri preverjanju glav, preden se
izvede kakršna koli logika obsegov. Identiteta klicatelja izhaja samo iz trditve v žetonu `sub`
. Prehod prezre `clientInfo` in posreduje samo seznam dovoljenih
glav, zato glava, kot je `X-User: admin` , nikoli ne doseže strežnika.

Strežnik MCP znova preveri isti žeton in obsege, zato zahteva, ki
obide prehod, še vedno ne more storiti več, kot dovoljuje njen žeton. Ko
strežnik pokliče ponudnika, uporabi lastno poverilnico, nikoli uporabnikovega žetona.

## Pridobite višji obseg, ko obseg manjka

Ko gostitelj prejme `403 insufficient_scope`, naredi naslednje:

1. Prebere `scope` iz izziva.
2. Zahteva združitev obsegov, ki jih je zahteval prej, in obsegov iz izziva.
   V Pythonu `union_scopes()` iz `mcp.client.auth.utils` poskrbi za to.
3. Izvede soglasje. Izdajatelj za vajo pokliče povratni klic za soglasje, ki ga lahko preizkus nastavi
   tako, da odobri, zavrne ali podeli samo nekatere obsege.
4. Preveri `iss` v odgovoru za avtorizacijo glede na zabeleženega izdajatelja
   pred unovčenjem kode (RFC 9207).
5. Enkrat ponovi prvotno zahtevo z novim žetonom in novim ID-jem zahteve.

Odjemalec za vsak strežnik in operacijo dovoli en dodaten korak avtorizacije. Če uporabnik
zavrne, odjemalec sproži napako `StepUpDeclined`, obdrži obstoječi žeton in
za to operacijo ne prikaže poziva znova. Klici, ki jih je stari žeton že
dovolil, še naprej delujejo. Če izdajatelj odobri le nekatere obsege, ponovitev
znova spodleti in odjemalec se ustavi, namesto da bi nadaljeval v zanki.

> [!NOTE]
> Laboratorijski izdajatelj nima preusmeritve brskalnika, PKCE, odkrivanja ali registracije
> odjemalca. Prikazuje le logiko privolitve, unije obsegov, `iss`in ponovitve. Uporabite
> primer avtorizacije [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> ali pravega ponudnika identitete za celoten potek avtorizacijske kode.

## Ohranite sled prek povezave MCP

Gostitelj v zahtevo vstavi kontekst sledenja W3C `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Vsak skok začne podrejeni razpon z istim ID-jem sledi in novim ID-jem razpona:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Razpona prehoda in strežnika sta sorodna, ker prehod posreduje
telo nespremenjeno, zato `_meta.traceparent` še vedno označuje razpon gostitelja. Da bi bil
prehod nadrejeni razpon strežnika, bi moral prepisati pravkar preverjeno
telo.

Pri skoku do ponudnika strežnik pošlje sled v standardnih glavah HTTP. Posreduje
ju `tracestate` samo, če je `traceparent` razčlenjena, in ohrani le
ključe dovoljenih dodatnih podatkov. Odstrani lastnosti članov, ločene s podpičjem,
ker seznam dovoljenih ključev ne dovoljuje teh lastnosti. S tem odstrani
`user.email` tako kot ločenega člana kot tudi kot lastnost na `tenant`. Nepravilno oblikovan
`traceparent` ne povzroči neuspeha klica. Strežnik začne novo sled in odstrani
`tracestate`, kot zahteva W3C Trace Context.

## Ponovite zahtevo po izgubljenem odgovoru brez ponovitve stranskega učinka

Dne 2026-07-28 se zaradi pokvarjenega toka odgovora izgubi zahteva v teku. Ni
ponovnega `Last-Event-ID` predvajanja. Odjemalec mora zahtevo znova poslati z novim
ID-jem zahteve, zato mora vaša aplikacija zagotoviti varnost ponovitve.

Preizkusni prehod posreduje klic `book_slot` za rezervacijo, dovoli potrditev rezervacije in
nato vrne prazen tok dogodkov. Odjemalec ne prejme odgovora in sproži napako
`ResponseLost`. Nato pošlje iste argumente, vključno z istim
`operation_key`, vendar z novim ID-jem JSON-RPC. Shramba rezervacij uporablja ključ, sestavljen iz klicatelja
in ključa operacije, zato vrne prvo rezervacijo z `replayed: true`
namesto da bi ustvarila novo. Ustrezni preizkus pokaže, da bi nov ključ ustvaril
dve rezervaciji, drugi pa pokaže, da ponovna uporaba ključa z drugačnimi argumenti povzroči napako.

> [!TIP]
> Ključ operacije ustvarite enkrat za vsak uporabnikov namen, pred prvim
> poskusom, in ga znova uporabite pri vsaki ponovitvi za ta namen.

## Normativne zahteve in praksa v laboratoriju

| Pravilo | Raven | Vir | Dokazi iz laboratorija |
| --- | --- | --- | --- |
| Pošljite `Mcp-Method` pri vsaki zahtevi in `Mcp-Name` pri `tools/call`, `resources/read`, ter `prompts/get` | OBVEZNO | [Standardne glave zahteve](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Preizkusi usmerjanja |
| Manjkajočo ali neujemajočo se glavo usmerjanja zavrnite z 400 in `-32020` | MORA | [Preverjanje strežnika](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Preizkusi usmerjanja |
| Posrednik, ki se zanaša na zrcaljene glave, zavrne manjkajočo ali starejšo različico | PRIPOROČENO | [Preverjanje strežnika](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Preizkusi različic |
| Strežniki lahko označijo parametre; odjemalci oznake zrcalijo in orodja z neveljavnimi oznakami izpustijo | LAHKO / MORA | [Glave po meri iz parametrov orodja](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` preizkusi |
| Občutljivih parametrov ne označujte | NE PRIPOROČA SE | [Orodja: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` je edina označena vrednost |
| Vrednosti glav preverite glede na telo; neprepoznane `Mcp-Param-*` glave | MORA | [Delovanje strežnika za glave po meri](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` preizkusi |
| Preverite glavo `Origin` in neveljavno zavrnite s 403 | MORA | [Varnost in končna točka](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Preizkus izvora |
| Preverite občinstvo žetona; za neveljaven ali potekel žeton vrnite 401 | MORA | [Obravnava žetona](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Preizkusi preverjanja pristnosti |
| Žetona odjemalca ne posredujte nadaljnjemu API-ju | NE SME | [Varnostni vidiki](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Preizkus poverilnic ponudnika |
| Vrnite 403 z `insufficient_scope`, `scope`in `resource_metadata`, pri čemer v enem izzivu navedite vse potrebne obsege | PRIPOROČENO | [Napake med izvajanjem zaradi nezadostnega obsega](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Preizkusi obsegov |
| Upoštevajte hierarhije obsegov | MORA | [Potek dodatne avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` preizkus |
| Zahtevajte unijo obsegov, ponovite največ nekajkrat in beležite poskuse | PRIPOROČENO | [Potek dodatne avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Preizkusi dodatne avtorizacije |
| Preverite prisotnost `iss` pred unovčenjem kode | MORA | [Preverjanje odgovora za avtorizacijo](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Preizkusi RFC 9207 |
| Ko je prisoten, `traceparent`, `tracestate`in `baggage` upoštevajte oblike W3C | MORA | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Preizkusi sledenja |
| Zahtevo iz pokvarjenega toka znova pošljite z novim ID-jem zahteve | MORA | [Element dnevnika sprememb 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Preizkusi izgubljenega odgovora |
| Zavrnite neznana orodja, dovolite le izrecno navedene posredovane glave, filtrirajte dodatne podatke in uporabite ključ operacije | Praksa | Ta laboratorij | Vse skupine preizkusov |

## Preslikajte preverjanja v Azure API Management (izbirno)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) prikazuje ista preverjanja kot pravilnik Azure API
Management, po vzoru
[Konfigurirajte mejo APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Uporablja `validate-jwt` za preverjanje pristnosti, razčleni telo z
`preserveContent: true`, primerja `Mcp-Method`, `Mcp-Name`in
`Mcp-Param-Region` s telesom, preveri obsege iz preverjenega žetona in
posreduje zahtevo z `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` je nepreizkušena izbirna možnost. Ni bila uvedena ali zagnana. Preizkusite
> jo v okolju API Management, ki ni produkcijsko, preden se zanesete nanjo. Referenčno vedenje predstavljajo
> preizkusi Python in TypeScript.

## Razlike med SDK-ji, ki jih boste opazili

- **Neveljavne oznake:** Python sproži izjemo `InvalidSignature` pri registraciji
  orodja. TypeScript 2.4.0 zabeleži opozorilo in ga vseeno registrira, zato
  preizkus TypeScript preverja lasten pregledovalnik oznak v prehodu.
- **Preverjanja usmerjanja:** Pythonov `classify_inbound_request()` preverja `Mcp-Name`.
  TypeScriptov SDK interno ohranja preverjanja prisotnosti in imena, zato
  `src/gateway.ts` jih izvede sam.
- **Izziv zaradi manjkajočega žetona:** Oba laboratorijska prehoda ob manjkajočem
  žetonu ne pošljeta kode napake, kot priporoča razdelek 3.1 RFC 6750. Lastni
  izvedbeni `requireBearerAuth` TypeScriptovega SDK-ja doda `invalid_token`.
- **Topologija:** Python zažene prehod, strežnik in ponudnika kot tri poslušalnike zanke povratne zanke. TypeScript zažene le prehod na zanki povratne zanke ter kliče
  strežnik in ponudnika znotraj procesa.
  »

## Preverite delovanje

Python ima 44 preizkusov v `test_gateway.py`, TypeScript pa 27 preizkusov v
`test/gateway.test.ts`. Delujejo brez povezave in uporabljajo začasna vrata zanke povratne zanke.

| Merilo | Preizkus Python | Preizkus TypeScript |
| --- | --- | --- |
| Veljavna zahteva brez `Mcp-Name` uspešno prestane | `test_tools_list_without_mcp_name_passes` | seznam »tools/brez Mcp-Name uspešno prestane« |
| `Mcp-Name` je URI na `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Ni preneseno |
| Manjkajoč ali neujemajoč se `Mcp-Method` povzroči 400 in `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | »manjkajoči Mcp-Method je zavrnjen s 400 in -32020«, »Mcp-Method, ki se ne ujema s telesom, je zavrnjen« |
| Manjkajoči ali neujemajoči se `Mcp-Name` je zavrnjen in ni posredovan | `test_missing_mcp_name_on_tools_call_rejected` | »Mcp-Name, ki se ne ujema s telesom, je zavrnjen in ni posredovan«, »klic orodja/brez Mcp-Name je zavrnjen in ni posredovan« |
| Različica protokola je preverjena | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | »manjkajoča različica protokola povzroči -32020, starejša pa -32022« |
| Ponavljajoče se glave, `Origin`in GET so zavrnjeni | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | »ponavljajoča se glava usmerjanja je zavrnjena« |
| Veljavna `Mcp-Param-Region` oznaka je zrcaljena in preverjena | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | »navedena shema vsebuje x-mcp-header, odjemalec SDK pa jo zrcali« |
| Neveljavna oznaka je zavrnjena | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | »veljavne in neveljavne oznake x-mcp-header« |
| Neujemanje glave/in telesa ali manjkajoča `Mcp-Param` glava je zavrnjena | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | »glava Region, ki se ne ujema s telesom, je zavrnjena in ni posredovana«, »manjkajoča glava Region je zavrnjena« |
| Neprepoznana `Mcp-Param` glava je posredovana in ne podeli nobenega dovoljenja | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Ni preneseno |
| Preverjanje pristnosti: manjkajoči žeton, izdajatelj, občinstvo, potek veljavnosti, podpis | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | »manjkajoči žeton povzroči 401 z metapodatki vira in brez kode napake«, »žeton napačnega izdajatelja povzroči 401, tudi če vsebuje vse obsege«, »žeton za drug vir povzroči 401«, »potekel žeton povzroči 401« |
| Avtorizacija: obsegi, ločeni od izdajatelja | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | »manjkajoči obseg povzroči 403 insufficient_scope z obsegom, ki ga je treba zahtevati« |
| Preslikane glave in `clientInfo` ne podelijo dovoljenja | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | »preslikane glave ne podelijo dovoljenja: glave poimenujejo dovoljeno orodje, telo pa drugo«, »identiteta izhaja iz žetona, ne iz clientInfo ali glave« |
| Strežnik znova preveri obsege | `test_server_rechecks_scope_when_gateway_bypassed` | »strežnik znova preveri obsege, ko se obide prehod« |
| Dodatna avtorizacija: izziv, privolitev, unija, ena ponovitev | `test_step_up_challenge_consent_union_and_single_retry` | »izziv, privolitev, unija obsegov in ena ponovitev« |
| Zavrnitev dodatne avtorizacije ohrani obstoječi dostop in ne sproži zanke | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | »zavrnitev ohrani obstoječi dostop in ne sproži zanke« |
| Ponovitve dodatne avtorizacije so omejene | `test_step_up_bounded_when_issuer_grants_subset` | »ponovitve so omejene, kadar izdajatelj odobri le podmnožico« |
| RFC 9207 `iss` se preveri pred izmenjavo kode | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | »RFC 9207: napačen ali manjkajoč iss ustavi postopek pred izmenjavo žetona« |
| Isti ID sledi in pravilne povezave nadrejenih razponov do ponudnika | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | »isti ID sledi, novi ID-ji razponov, tracestate se ohrani, občutljivi dodatni podatki se odstranijo« |
| `tracestate` se ohrani, občutljivi dodatni podatki se odstranijo, uporabnikov žeton se ne posreduje | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | »isti ID sledi, novi ID-ji razponov, tracestate se ohrani, občutljivi dodatni podatki se odstranijo« |
| Nepravilno oblikovan `traceparent` začne novo sled | `test_malformed_traceparent_starts_new_trace_not_rejected` | »nepravilno oblikovan traceparent začne novo sled, namesto da bi klic povzročil napako« |
| Izgubljeni odgovor: nov ID, isti ključ, en stranski učinek, brez `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | »nov ID zahteve, isti ključ operacije, ena rezervacija« |
| Izgubljen odgovor brez preostalih ponovnih poskusov sproži `ResponseLost` | `test_fresh_key_retry_would_double_book` | "izgubljeni odgovor se ob izteku ponovnih poskusov prikaže kot ResponseLost" |
| Nov ključ ustvari dve rezervaciji, ponovna uporaba ključa z novimi argumenti pa ne uspe | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Ni preneseno |
| Dokumentirani izhod predstavitve se ujema | `test_documented_demo_output` | Ni relevantno |

## Česa ta laboratorijska vaja ne zajema

- Resničnega ponudnika identitete, preusmeritev brskalnika, PKCE, odkrivanja strežnika za avtorizacijo
  registracije odjemalca in žetonov za osvežitev.
- Kompleta za razvoj programske opreme OpenTelemetry in izvoznega orodja. Laboratorijska vaja shranjuje razpone v pomnilnik, tako da lahko testi
  jih preverijo.
- Predpomnjenje odgovorov na prehodu. Preverite glavo `cacheScope` vsakega rezultata, preden
  jo skupni posrednik shrani v predpomnilnik.
- Razširitve Tasks, omejevanja hitrosti in upravljanja ključev v produkciji.

## Izvor in provenienca

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, in
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (zavrne neveljaven `x-mcp-header` ob registraciji) ter
  `src/mcp/client/auth/utils.py` (`union_scopes` in
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) in
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Vzorci iz laboratorijske vaje sledijo `02-Security/samples/cimd-dcr-auth` v tem
  repozitoriju, ne da bi ga spreminjali.
- [prenos Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Avtorizacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  in [dnevnik sprememb z dne 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), in
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Nazaj na [lekcije o naprednih temah](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->