# Pravila pristupnika: autorizirajte zahtjev koji pristupnik doista prosljeđuje

> Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mnoge implementacije MCP-a postavljaju pristupnik ispred poslužitelja. Pristupnik usmjerava promet,
ograničava njegovu brzinu i autorizira ga, često bez raščlanjivanja JSON-a. Od
2026-07-28 HTTP klijenti kopiraju JSON-RPC metodu, naziv alata ili resursa
i odabrane argumente alata u HTTP zaglavlja kako bi pristupnici to mogli učiniti
uz male troškove. Ta su zaglavlja tvrdnje klijenta, a ne činjenice. U ovoj vježbi
izradit ćete pristupnik koji provjerava podudaraju li se zaglavlja i tijelo, provjerava autentičnost
tokena, a zatim autorizira na temelju tokena i tijela koje prosljeđuje, nikad samo na temelju
zaglavlja.

Zamislite recepciju poslovne zgrade. Na vašoj posjetiteljskoj iskaznici piše „3. kat,
sastanak sa Samom”. Zaštitar provjerava podudara li se iskaznica s rezervacijom u
knjizi posjetitelja, provjerava vašu osobnu iskaznicu i odlučuje na temelju rezervacije i osobne
iskaznice. Ako se podaci na iskaznici ne podudaraju s rezervacijom, vraćaju vas na recepciju,
a sama iskaznica nikad ne otvara vrata.

## Ciljevi učenja

- Provjerite `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, i `Mcp-Param-*`
  JSON-RPC tijelo te odbijte nepodudaranje HTTP statusom 400 i `-32020`.
- Označite neosjetljiv argument alata s `x-mcp-header`, i prepoznajte
  oznake koje specifikacija zabranjuje.
- Držite autentikaciju (potpis, izdavatelj, publika, istek valjanosti) odvojenom od
  autorizacije (opsegâ), i dokažite da projicirana zaglavlja nikad ne dodjeljuju pristup.
- Vratite `403 insufficient_scope` izazov, a zatim provedite ograničeni postupak povišenja ovlasti koji
  traži uniju opsega i obrađuje slučaj kada korisnik odbije zahtjev.
- Prenesite W3C `traceparent`, `tracestate`, i `baggage` kroz MCP skok do
  nizvodnog pružatelja te pritom uklonite osjetljive podatke.
- Ponovite zapisivanje koje je izgubilo odgovor s novim ID-om zahtjeva i istim
  ključem operacije kako bi se zapis dogodio samo jednom.

## Preduvjeti

Dovršite lekcije [Pozdrav MCP-a zaštićen OAuthom](../mcp-oauth2-demo/README.md),
[Usmjeravanje zahtjeva za MCP alate](../mcp-routing/README.md), i
[Zahtjevi bez stanja i eksplicitni identifikatori](../../03-GettingStarted/17-stateless-core/README.md).
Uzorak [autorizacije CIMD-a](../../02-Security/samples/cimd-dcr-auth/README.md)
uvodi zaglavlje i provjere RFC-a 9207 na kojima se temelji ova vježba.

| Jezik | Okruženje izvođenja | Zaključana verzija SDK-a | Upute |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rješenje za Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` i `@modelcontextprotocol/client` 2.4.0 | [Rješenje za TypeScript](solution/typescript/README.md) |

Ne trebaju vam pretplata na oblak, stvarni pružatelj identiteta ni vjerodajnice
za produkciju. Sve se izvršava na `127.0.0.1` uz lokalnog izdavatelja čiji je ključ za potpisivanje javno dostupan namjerno, stoga ga nikad nemojte ponovno upotrijebiti. Pravilo za Azure API Management
na kraju ove lekcije izborni je dodatni zadatak koji nije testiran.
na kraju ove lekcije izborni je, neprovjereni dodatni zadatak.

## Tijek zahtjeva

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

Svako rješenje sastoji se od ista četiri dijela:

| Dio | Python | TypeScript | Namjena |
| --- | --- | --- | --- |
| Pristupnik | `gateway.py` | `src/gateway.ts` | Provjerava valjanost, autentificira i autorizira, bilježi raspon te prosljeđuje točne bajtove koje je provjerio. |
| MCP poslužitelj | `server.py` | `src/server.ts` | Izlaže `get_forecast(region)` i `book_slot(operation_key, region, slot)`, ponovno provjerava opsege i poziva pružatelja. |
| Klijentski host | `client.py` | `src/client.ts` | Usklađuje zaglavlja, traži dodatne opsege, prosljeđuje kontekst praćenja i sigurno ponavlja zahtjeve čiji su se odgovori izgubili. |
| Izdavatelj za vježbu | `tokens.py` | `src/tokens.ts` | Izdaje i provjerava tokene HS256 te izvodi lažnu suglasnost i razmjenu koda. |

## Pokrenite vježbu

U [`solution/python`](solution/python/README.md), instalirajte zaključanu verziju SDK-a i
pokrenite klijentski host. Pokreće pružatelja, MCP poslužitelj i pristupnik
na slobodnim loopback priključcima.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Očekivani izlaz:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Izlaz | Što pokazuje |
| --- | --- |
| `tools/list` | Nijedan alat nije isključen, pa su obje `x-mcp-header` oznake valjane. |
| `same_trace` | Raspon poslužitelja dijeli ID praćenja s hostom. |
| `provider hop` | Host je poslao `tenant=contoso,user.email=alice@example.com`. Samo je dopušteni `tenant` član stigao do pružatelja. |
| `step-up consent` | Token je imao `forecast:read`. `book_slot` Izazov je zatražio `slots:book`, a klijent je zatražio uniju obaju opsega. |
| `book_slot` | Pristupnik je odbacio prvi odgovor nakon potvrde rezervacije. Ponovljeni zahtjev upotrijebio je novi ID zahtjeva i isti ključ operacije, pa je spremište ponovno prikazalo rezervaciju umjesto da izradi drugu. |

Rješenje za TypeScript sadrži samo testove. U
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Provjerite usklađenost zaglavlja za usmjeravanje s tijelom

Klijent za Streamable HTTP šalje ova zaglavlja uz svaki POST zahtjev. Pristupnik ih može
pročitati bez raščlanjivanja JSON-a, pa najprije mora provjeriti jesu li istinita.

| Zaglavlje | Izvor u tijelu | Obavezno za |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Svaki zahtjev |
| `Mcp-Method` | `method` | Svaki zahtjev |
| `Mcp-Name` | `params.name` | `tools/call` i `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Metoda koja ne navodi ništa, primjerice `tools/list` ili `server/discover`, nema
`Mcp-Name`, pa je pristupnik prihvaća:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Započnite s valjanim zahtjevom, promijenite jednu stvar i pristupnik će ga odbiti
prije nego što išta proslijedi. To su isti negativni slučajevi koje
[sigurnosni primjer 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
šalje svojem poslužitelju:

| Promjena valjanog zahtjeva | Rezultat | Python test |
| --- | --- | --- |
| Uklonite `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Pošaljite `Mcp-Method: tools/list` s `tools/call` tijelom | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Pošaljite `tools/call` bez `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Pošaljite `resources/read` s `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Uklonite `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Pošaljite `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` s `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Gore navedeni valjani `tools/list` zahtjev, bez `Mcp-Name`, jest
`test_tools_list_without_mcp_name_passes`.

Za `resources/read`, `Mcp-Name` sadrži URI, primjerice
`Mcp-Name: forecast://regions`. Vrijednost koja se ne može prenijeti kao običan ASCII koristi
sentinel `=?base64?...?=` , a pristupnik je dekodira prije usporedbe.

Pristupnik izvršava provjere fiksnim redoslijedom, a svaki neuspjeh zaustavlja
zahtjev prije prosljeđivanja:

1. Odbacite zahtjev preglednika `Origin` (403), tijelo koje nije JSON (415), ili tijelo veće od
   64 KB (413).
2. Provjerite autentičnost tokena bearer (401).
3. Raščlanite jedan zahtjev JSON-RPC (`-32700` ili `-32600`).
4. Odbacite ponovljeno zaglavlje za usmjeravanje, zaglavlje bez `MCP-Protocol-Version`
   (`-32020`), ili verziju koju pristupnik ne podržava (`-32022`).
5. Provjerite `Mcp-Method` i `Mcp-Name` u odnosu na tijelo (`-32020`).
6. Potražite alat ili metodu u pravilima pristupnika. Sve što nije navedeno odbacuje se
   403 `access_denied`.
7. Provjerite svako `Mcp-Param-*` zaglavlje u odnosu na argumente alata (`-32020`).
8. Provjerite opsege (403 `insufficient_scope`).
9. Zabilježite raspon pristupnika i proslijedite provjerene bajtove.

Zaglavlje koje se ne podudara s tijelom dobiva HTTP 400 i pogrešku JSON-RPC-a,
na primjer:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Zrcalite neosjetljivi argument pomoću `Mcp-Param-Region`

Poslužitelj može zatražiti od klijenata da kopiraju argument alata u `Mcp-Param-{Name}`
zaglavlje. Regija vremenske prognoze nije tajna, pa je poslužitelj za Python označava ovako:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` zatim vraća ovu shemu svojstva, a klijent šalje
`Mcp-Param-Region: north` uz svaki poziv:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Prema specifikaciji, oznaka je nevaljana ako je njezina vrijednost prazna, nije
token prema RFC-u 9110 ili se ponavlja u drugom slučaju bez obzira na velika i mala slova. Također je
nevaljana na `number`, `object`parametru ili `array` svojstvu
do kojeg se dolazi preko `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
ili `$ref`. Klijenti moraju ukloniti alat s nevaljanom oznakom sa svojeg
popisa alata. Python SDK ide i korak dalje te odbija registrirati taj alat.

> [!IMPORTANT]
> Proxyji, uravnoteživači opterećenja i zapisnici mogu vidjeti vrijednosti zaglavlja. Nikad nemojte označavati
> lozinku, API ključ, token ni osobne podatke. Specifikacija navodi da poslužitelji
> **NE BI TREBALI** to činiti.

Pristupnik prosljeđuje i `Mcp-Param-*` zaglavlje koje ne prepoznaje, kako to zahtijeva
specifikacija, no to zaglavlje nikad ne mijenja odluku pravila.

## Najprije autentificirajte, zatim autorizirajte na temelju tijela

Pristupnik izvodi dvije odvojene provjere, a test pokriva svaki neuspjeh
zasebno.

**Autentikacija** odgovara na pitanje „Tko zove?” Pristupnik provjerava
potpis, `iss`, `aud`, i `exp`. Token drugog izdavatelja ne prolazi provjeru čak
ni kad sadrži sve opsege, a token izdan za drugi resurs ne prolazi provjeru
jer publika mora biti URL ovog pristupnika. U oba slučaja vraća se 401 `invalid_token`.
Zahtjev bez tokena vraća 401 bez koda pogreške, uz `scope` i
`resource_metadata` kako bi klijent znao odakle početi:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autorizacija** odgovara na pitanje „Smije li ovaj pozivatelj učiniti ono što tijelo zahtijeva?” Pristupnik
čita naziv alata iz tijela (nakon što potvrdi da se zaglavlja podudaraju s njim) i
traži potreban opseg. `slots:admin` podrazumijeva `slots:book`, jer
poslužitelji moraju uzeti u obzir hijerarhije opsega. Nedostajući opseg izaziva jedan
izazov u kojem su navedeni svi opsezi potrebni za operaciju:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Projicirana zaglavlja ne daju ovlasti. Zahtjev čija zaglavlja navode
`get_forecast` dok tijelo poziva `book_slot` ne prolazi provjeru zaglavlja prije nego što se
izvede bilo kakva provjera opsega. Identitet pozivatelja dolazi isključivo iz `sub`
tvrdnje tokena. Pristupnik zanemaruje `clientInfo` i prosljeđuje samo dopušteni popis
zaglavlja, pa zaglavlje poput `X-User: admin` nikad ne stiže do poslužitelja.

MCP poslužitelj ponovno provjerava isti token i ponovno provjerava opsege, pa zahtjev
koji zaobiđe pristupnik i dalje ne može učiniti više nego što mu token dopušta. Kada
poslužitelj pozove pružatelja, koristi vlastitu vjerodajnicu, nikad korisnikov token.

## Povišite ovlasti kada nedostaje opseg

Kada host primi `403 insufficient_scope`, on:

1. Čita `scope` iz izazova.
2. Zatraži uniju opsega koje je ranije zatražio i opsega navedenih u izazovu.
   U Pythonu, `union_scopes()` iz `mcp.client.auth.utils` to obavlja.
3. Provodi suglasnost. Izdavatelj u vježbi poziva povratnu funkciju za suglasnost koju test može postaviti
   da odobri, odbije ili dodijeli samo neke opsege.
4. Provjerava `iss` u autorizacijskom odgovoru u odnosu na zabilježenog izdavatelja
   prije nego što iskoristi kod (RFC 9207).
5. Jednom ponavlja izvorni zahtjev s novim tokenom i novim ID-om zahtjeva.

Klijent dopušta jedan dodatni korak autorizacije za svaki poslužitelj i operaciju. Ako korisnik
odbije, klijent podiže `StepUpDeclined`, zadržava postojeći token i
ne prikazuje ponovno upit za tu operaciju. Pozivi koje je stari token već
dopuštao nastavljaju raditi. Ako izdavatelj odobri samo neke opsege, ponovljeni zahtjev
ponovno ne uspije i klijent prekida umjesto da se vrti u petlji.

> [!NOTE]
> Izdavatelj u laboratoriju nema preusmjeravanje preglednika, PKCE, otkrivanje ni registraciju
> klijenta. Prikazuje samo logiku pristanka, unije opsega, `iss`i ponovnog pokušaja. Upotrijebite
> uzorak [autorizacije CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> ili pravog pružatelja identiteta za potpuni tijek autorizacijskog koda.

## Prenesite trag kroz MCP skok

Domaćin umeće W3C kontekst praćenja u zahtjev `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Svaki skok započinje podređeni raspon s istim ID-om traga i novim ID-om raspona:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Rasponi pristupnika i poslužitelja sestrinski su jer pristupnik prosljeđuje
tijelo nepromijenjeno, pa `_meta.traceparent` i dalje označava raspon domaćina. Da bi
pristupnik bio nadređeni raspon poslužitelja, morao bi preoblikovati tijelo koje je upravo
provjerio.

Na skoku prema pružatelju poslužitelj šalje trag u standardnim HTTP zaglavljima. Prosljeđuje
ga `tracestate` samo ako je `traceparent` raščlanjen, a zadržava samo
ključeve prtljage s popisa dopuštenih. Uklanja svojstva članova razdvojena točkom sa zarezom
jer popis dopuštenih ključeva ne odobrava ta svojstva. Time se odbacuju
`user.email` i kao zaseban član i kao svojstvo na `tenant`. Neispravan
`traceparent` ne uzrokuje neuspjeh poziva. Poslužitelj započinje novi trag i odbacuje
`tracestate`, kako zahtijeva W3C Trace Context.

## Ponovite neuspjeli zahtjev bez drugog popratnog učinka

Dana 2026-07-28, neispravan tok odgovora gubi zahtjev u tijeku. Nema
ponovnog `Last-Event-ID` slanja. Klijent mora ponovno poslati zahtjev s novim
ID-om zahtjeva, pa vaša aplikacija mora omogućiti sigurno ponavljanje.

Testni pristupnik prosljeđuje poziv `book_slot` , dopušta potvrdu rezervacije, a
zatim vraća prazan tok događaja. Klijent ne prima odgovor i podiže
`ResponseLost`. Zatim šalje iste argumente, uključujući isti
`operation_key`, pod novim ID-om JSON-RPC-a. Pohrana rezervacija indeksirana je prema pozivatelju
i ključu operacije, pa vraća prvu rezervaciju s `replayed: true`
umjesto da ponovno izvrši rezervaciju. Odgovarajući test pokazuje da bi se s novim ključem rezervacija izvršila
dvaput, a drugi test pokazuje da ponovna upotreba ključa s drukčijim argumentima ne prolazi.

> [!TIP]
> Generirajte ključ operacije jednom za svaku korisničku namjeru, prije prvog
> pokušaja, i ponovno ga upotrijebite za svaki pokušaj te namjere.

## Normativni zahtjevi i praksa u laboratoriju

| Pravilo | Razina | Izvor | Dokaz iz laboratorija |
| --- | --- | --- | --- |
| Pošaljite `Mcp-Method` u svakom zahtjevu i `Mcp-Name` na `tools/call`, `resources/read`, i `prompts/get` | OBVEZNO | [Standardna zaglavlja zahtjeva](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Testovi usmjeravanja |
| Odbijte zahtjev sa zaglavljem usmjeravanja koje nedostaje ili se ne podudara; vratite 400 i `-32020` | MORA | [Provjera na poslužitelju](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Testovi usmjeravanja |
| Posrednik koji se oslanja na zrcaljena zaglavlja odbija zahtjev ako verzija nedostaje ili je starija | TREBALO BI | [Provjera na poslužitelju](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Testovi verzija |
| Poslužitelji mogu označavati parametre; klijenti zrcale te oznake i odbacuju alate s nevažećim oznakama | MOŽE / MORA | [Prilagođena zaglavlja iz parametara alata](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` testovi |
| Nemojte označavati osjetljive parametre | NE BI TREBALO | [Alati: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` jedina je označena vrijednost |
| Provjerite vrijednosti zaglavlja u odnosu na tijelo; prosljeđujte neprepoznata `Mcp-Param-*` zaglavlja | MORA | [Ponašanje poslužitelja za prilagođena zaglavlja](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` testovi |
| Provjerite zaglavlje `Origin` i odbijte nevažeće zaglavlje s odgovorom 403 | MORA | [Sigurnost i krajnja točka](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Test Origin |
| Provjerite publiku tokena; vratite 401 za nevažeći ili istekli token | MORA | [Rukovanje tokenima](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Testovi provjere autentičnosti |
| Nemojte prosljeđivati klijentov token uzvodnom API-ju | NE SMIJE | [Sigurnosna razmatranja](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Test vjerodajnice pružatelja |
| Vratite 403 s `insufficient_scope`, `scope`, i `resource_metadata`navedite sve potrebne opsege u jednom izazovu | TREBALO BI | [Pogreške nedostatnog opsega tijekom izvođenja](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Testovi opsega |
| Uzmite u obzir hijerarhije opsega | MORA | [Tijek dodatne autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` test |
| Zatražite uniju opsega, ponovite najviše nekoliko puta i pratite pokušaje | TREBALO BI | [Tijek dodatne autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Testovi dodatne autorizacije |
| Provjerite prisutni `iss` prije iskorištavanja koda | MORA | [Provjera odgovora autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Testovi RFC 9207 |
| Kada je prisutan, `traceparent`, `tracestate`, i `baggage` slijedite W3C formate | MORA | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Testovi praćenja |
| Ponovno izdajte zahtjev iz neispravnog toka s novim ID-om zahtjeva | MORA | [Stavka 9 zapisnika promjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Testovi izgubljenog odgovora |
| Odbijte nepoznate alate, dopustite prosljeđivanje samo odobrenih zaglavlja, filtrirajte prtljagu i upotrijebite ključ operacije | Praksa | Ovaj laboratorij | Sve grupe testova |

## Povežite provjere s Azure API Managementom (neobavezno)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) prikazuje iste provjere kao pravilo za Azure API
Management, prema uputama u
[Konfiguriranje granice APIM-a](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Koristi `validate-jwt` za provjeru autentičnosti, raščlanjuje tijelo pomoću
`preserveContent: true`uspoređuje `Mcp-Method`, `Mcp-Name`i
`Mcp-Param-Region` s tijelom, provjerava opsege iz provjerenog tokena i
prosljeđuje zahtjev pomoću `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` neobavezna je mogućnost koja nije testirana. Nije implementirana ni pokrenuta. Testirajte
> je u instanci API Managementa koja nije produkcijska prije nego što se oslonite na nju. Testovi za
> Python i TypeScript predstavljaju referentno ponašanje.

## Razlike u SDK-ovima koje ćete primijetiti

- **Nevažeće oznake:** Python javlja pogrešku `InvalidSignature` prilikom registracije
  alata. TypeScript 2.4.0 bilježi upozorenje i svejedno ga registrira, pa TypeScriptov test provjerava vlastiti skener oznaka pristupnika.
  TypeScriptov test provjerava vlastiti skener oznaka pristupnika.
- **Provjere usmjeravanja:** Pythonov `classify_inbound_request()` provjerava `Mcp-Name`.
  TypeScriptov SDK interno zadržava provjere prisutnosti i naziva, pa ih
  `src/gateway.ts` provodi samostalno.
- **Izazov zbog nedostajućeg tokena:** Oba laboratorijska pristupnika ne šalju kôd pogreške kada
  token nedostaje, kako preporučuje odjeljak 3.1 RFC-a 6750. Vlastiti
  TypeScriptov SDK `requireBearerAuth` dodaje `invalid_token`.
- **Topologija:** Python pokreće pristupnik, poslužitelj i pružatelja kao tri
  lokalne slušalice. TypeScript pokreće samo pristupnik lokalno, a poziva
  poslužitelj i pružatelja unutar procesa.

## Provjerite ponašanje

Python ima 44 testa u `test_gateway.py`, a TypeScript ima 27 testova u
`test/gateway.test.ts`. Izvode se izvan mreže i koriste privremene lokalne portove.

| Kriterij | Pythonov test | TypeScriptov test |
| --- | --- | --- |
| Valjani zahtjev bez `Mcp-Name` prolazi | `test_tools_list_without_mcp_name_passes` | „Popis alata/bez Mcp-Name prolazi” |
| `Mcp-Name` je URI na `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Nije preneseno |
| Nedostajući ili nepodudarni `Mcp-Method` daje 400, a `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „Nedostajući Mcp-Method odbacuje se s odgovorom 400 i -32020”, „Mcp-Method koji nije u skladu s tijelom odbacuje se” |
| Nedostajući ili nepodudarni `Mcp-Name` odbacuje se i ne prosljeđuje | `test_missing_mcp_name_on_tools_call_rejected` | „Mcp-Name koji nije u skladu s tijelom odbacuje se i ne prosljeđuje”, „poziv alata/bez Mcp-Name odbacuje se i ne prosljeđuje” |
| Provjerava se verzija protokola | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „Nedostajuća verzija protokola daje -32020, a starija verzija -32022” |
| Ponavljena zaglavlja, `Origin`, a GET se odbacuju | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | „Ponavljeno zaglavlje usmjeravanja odbacuje se” |
| Valjana `Mcp-Param-Region` oznaka se zrcali i provjerava | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „Navedena shema sadrži x-mcp-header, a klijent SDK-a je zrcali” |
| Nevažeća oznaka odbacuje se | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | „Valjane i nevaljane oznake x-mcp-header” |
| Zaglavlje/nepodudarnost s tijelom ili nedostajuće `Mcp-Param` zaglavlje odbacuje se | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | „Zaglavlje Region koje nije u skladu s tijelom odbacuje se i ne prosljeđuje”, „Nedostajuće zaglavlje Region odbacuje se” |
| Neprepoznato `Mcp-Param` zaglavlje prosljeđuje se i ne daje nikakva dopuštenja | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Nije preneseno |
| Provjera autentičnosti: nedostajući token, izdavatelj, publika, istek, potpis | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „Nedostajući token daje 401 s metapodacima resursa i bez koda pogreške”, „Token pogrešnog izdavatelja daje 401 čak i uz sve opsege”, „Token za drugi resurs daje 401”, „Istekli token daje 401” |
| Autorizacija: opsezi, odvojeni od izdavatelja | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „Nedostajući opseg daje 403 insufficient_scope s opsegom koji treba zatražiti” |
| Projicirana zaglavlja i `clientInfo` ne daju ovlasti | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „Projicirana zaglavlja ne daju ovlasti: zaglavlja navode dopušteni alat, a tijelo drugi”, „Identitet se određuje prema tokenu, a ne prema clientInfo ili zaglavlju” |
| Poslužitelj ponovno provjerava opsege | `test_server_rechecks_scope_when_gateway_bypassed` | „Poslužitelj ponovno provjerava opsege kada se zaobiđe pristupnik” |
| Dodatna autorizacija: izazov, pristanak, unija, jedan ponovni pokušaj | `test_step_up_challenge_consent_union_and_single_retry` | „Izazov, pristanak, unija opsega i jedan ponovni pokušaj” |
| Odbijanje dodatne autorizacije zadržava postojeći pristup i ne stvara petlju | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „Odbijanje zadržava postojeći pristup i ne stvara petlju” |
| Broj ponovnih pokušaja dodatne autorizacije ograničen je | `test_step_up_bounded_when_issuer_grants_subset` | „Broj ponovnih pokušaja ograničen je kada izdavatelj odobri samo podskup” |
| RFC 9207 `iss` provjerava se prije razmjene koda | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „RFC 9207: neispravan ili nedostajući iss zaustavlja postupak prije razmjene tokena” |
| Isti ID traga i ispravne nadređene veze do pružatelja | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „Isti ID traga, novi ID-jevi raspona, tracestate zadržan, osjetljiva prtljaga odbačena” |
| `tracestate` zadržan, osjetljiva prtljaga odbačena, korisnikov token nije proslijeđen | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „Isti ID traga, novi ID-jevi raspona, tracestate zadržan, osjetljiva prtljaga odbačena” |
| Neispravan `traceparent` započinje novi trag | `test_malformed_traceparent_starts_new_trace_not_rejected` | „Neispravan traceparent započinje novi trag umjesto da uzrokuje neuspjeh poziva” |
| Izgubljeni odgovor: novi ID, isti ključ, jedan popratni učinak, bez `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „Novi ID zahtjeva, isti ključ operacije, jedna rezervacija” |
| Izgubljeni odgovor, kada više nema ponovnih pokušaja, uzrokuje `ResponseLost` | `test_fresh_key_retry_would_double_book` | „izgubljeni odgovor prikazuje se kao ResponseLost kada ponestane ponovnih pokušaja” |
| Novi ključ izvršava rezervaciju dvaput, a ponovna uporaba ključa s novim argumentima ne uspijeva | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Nije preneseno |
| Dokumentirani izlaz demonstracije podudara se | `test_documented_demo_output` | Nije primjenjivo |

## Što ovaj laboratorij ne obuhvaća

- Pravi davatelj identiteta, preusmjeravanja preglednika, PKCE, poslužitelj autorizacije
  otkrivanje, registracija klijenta i tokeni za osvježavanje.
- OpenTelemetry SDK i izvoznik. Laboratorij bilježi spanove u memoriji kako bi testovi
  mogli provjeravati te zapise.
- Predmemoriranje odgovora na pristupniku. Provjerite svaki rezultat `cacheScope` prije nego što
  ga zajednički posrednik predmemorira.
- Proširenje Tasks, ograničavanje stope zahtjeva i upravljanje ključevima u produkciji.

## Podrijetlo izvora

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, i
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (odbacuje nevaljani `x-mcp-header` pri registraciji) i
  `src/mcp/client/auth/utils.py` (`union_scopes` i
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) i
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Obrasci ovog laboratorija slijede `02-Security/samples/cimd-dcr-auth` u ovom
  spremištu, bez njegove izmjene.
- [Prijenos Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorizacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  i [zapis promjena od 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), i
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Povratak na [lekcije o naprednim temama](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->