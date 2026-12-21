# Lüüsi poliitika: autoriseeri päring, mille lüüs tegelikult edasi saadab

> See õppetükk käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paljudes MCP juurutustes asub serveri ees lüüs. Lüüs marsruudib liiklust,
piirab selle sagedust ja autoriseerib seda, sageli JSON-i parsimata. Alates
2026-07-28 kopeerivad HTTP-kliendid JSON-RPC meetodi, tööriista või ressursi nime
ja valitud tööriistaargumendid HTTP-päistesse, et lüüsid saaksid seda
vähese kuluga teha. Need päised on kliendi väited, mitte faktid. Selles harjutuses
ehitad lüüsi, mis kontrollib päiste vastavust sisule, autentib
tõendi ning autoriseerib päringu tõendi ja edastatava sisu põhjal, mitte kunagi
ainult päise põhjal.

Mõtle büroohoone vastuvõtulauale. Sinu külastajasildil on kirjas „3. korrus,
kohtumine Samiga“. Valvur kontrollib, kas silt vastab
külastusregistri broneeringule, kontrollib sinu isikutunnistust ja teeb otsuse broneeringu
ning isikutunnistuse põhjal. Kui silt ei vasta broneeringule, saadetakse sind tagasi vastuvõttu
ja silt üksi ei ava kunagi ust.

## Õpieesmärgid

- Kontrolli päiseid `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`ja `Mcp-Param-*`
  JSON-RPC sisu suhtes ning lükka mittevastavus tagasi HTTP 400 ja `-32020`.
- Annoteeri mittesalajane tööriistaargument märkega `x-mcp-header`ja tunne ära
  annotatsioonid, mille spetsifikatsioon keelab.
- Hoia autentimine (allkiri, väljastaja, sihtrühm, aegumine) lahus
  autoriseerimisest (ulatused)ja tõesta, et tuletatud päised ei anna kunagi juurdepääsu.
- Tagasta `403 insufficient_scope` väljakutse, seejärel käivita piiratud täiendava autoriseerimise protsess, mis
  taotleb ulatuste ühendit ja käsitleb kasutaja keeldumist.
- Edasta W3C `traceparent`, `tracestate`ja `baggage` üle MCP ühenduse
  järgmisele teenusepakkujale ning eemalda teel tundlikud baggage-andmed.
- Korda kirjutamistoimingut, mille vastus läks kaotsi, uue päringu ID ja sama
  toiminguvõtmega, et kirjutamine toimuks ainult üks kord.

## Eeltingimused

Läbi õppetükid [OAuthiga kaitstud MCP tervitus](../mcp-oauth2-demo/README.md),
[MCP tööriistapäringute marsruutimine](../mcp-routing/README.md)ja
[Olekuta päringud ja eksplitsiitsed pidemed](../../03-GettingStarted/17-stateless-core/README.md).
Näide [CIMD autoriseerimisnäide](../../02-Security/samples/cimd-dcr-auth/README.md)
tutvustab päiste ja RFC 9207 kontrolle, millele see harjutus tugineb.

| Keel | Käituskeskkond | Fikseeritud SDK | Juhised |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythoni lahendus](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` ja `@modelcontextprotocol/client` 2.4.0 | [TypeScripti lahendus](solution/typescript/README.md) |

Sa ei vaja pilvetellimust, päris identiteedipakkujat ega tootmiskeskkonna
mandaate. Kõik töötab aadressil `127.0.0.1` kohaliku väljastajaga, kelle allkirjastamisvõti
on tahtlikult avalik, seega ära seda kunagi uuesti kasuta. Azure API Managementi poliitika
selle õppetüki lõpus on valikuline ja testimata lisa.

## Kuidas päring liigub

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

Igas lahenduses on samad neli osa:

| Osa | Python | TypeScript | Mida see teeb |
| --- | --- | --- | --- |
| Lüüs | `gateway.py` | `src/gateway.ts` | Valideerib, autentib, autoriseerib, salvestab jäljelõigu ja edastab täpselt kontrollitud baidid. |
| MCP-server | `server.py` | `src/server.ts` | Pakub `get_forecast(region)` ja `book_slot(operation_key, region, slot)`, kontrollib ulatusi uuesti ning kutsub välja teenusepakkuja. |
| Hostklient | `client.py` | `src/client.ts` | Peegeldab päiseid, taotleb täiendavaid ulatusi, edastab jälituskonteksti ja kordab turvaliselt kaotsiläinud vastustega päringuid. |
| Harjutuse väljastaja | `tokens.py` | `src/tokens.ts` | Loob ja kontrollib HS256 tõendeid ning käitab näitlikku nõusoleku- ja koodivahetust. |

## Käivita harjutus

Kataloogis [`solution/python`](solution/python/README.md)installi fikseeritud versiooniga SDK ja
käivita hostklient. See käivitab teenusepakkuja, MCP-serveri ja lüüsi
vabadel silmusliidese portidel.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Oodatav väljund:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Väljund | Mida see näitab |
| --- | --- |
| `tools/list` | Kumbagi tööriista ei jäeta välja, seega mõlemad `x-mcp-header` annotatsioonid on kehtivad. |
| `same_trace` | Serveri jäljelõigul on sama jälje ID mis hostil. |
| `provider hop` | Host saatis `tenant=contoso,user.email=alice@example.com`. Ainult lubatud loendis olev `tenant` element jõudis teenusepakkujani. |
| `step-up consent` | Tõendil oli `forecast:read`. `book_slot` väljakutse nõudis `slots:book`ja klient taotles mõlema ühendit. |
| `book_slot` | Lüüs jättis esimese vastuse pärast broneeringu kinnitamist edastamata. Korduspäring kasutas uut päringu ID-d ja sama toiminguvõtit, nii et andmehoidla tagastas varasema broneeringu, selle asemel et luua uus. |

TypeScripti lahenduses on ainult testid. Kataloogis
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Kontrolli marsruutimispäiseid sisu suhtes

Streamable HTTP klient saadab need päised iga POST-päringuga. Lüüs saab
neid lugeda JSON-i parsimata, seega peab see esmalt kontrollima nende õigsust.

| Päis | Allikas sisus | Nõutav päringutel |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Iga päring |
| `Mcp-Method` | `method` | Iga päring |
| `Mcp-Name` | `params.name` | `tools/call` ja `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Meetodil, mis ei nimeta midagi, näiteks `tools/list` või `server/discover`, puudub
`Mcp-Name`ja lüüs aktsepteerib seda:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Kui alustad kehtivast päringust ja muudad üht asja, lükkab lüüs selle tagasi
enne millegi edastamist. Need on samad negatiivsed juhud, mille
[2.x turbenäide](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
oma serverile saadab:

| Kehtiva päringu muudatus | Tulemus | Pythoni test |
| --- | --- | --- |
| Eemalda `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Saada `Mcp-Method: tools/list` koos `tools/call` sisuga | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Saada `tools/call` ilma `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Saada `resources/read` koos `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Eemalda `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Saada `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` koos `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Ülaltoodud kehtiv `tools/list` päring, milles puudub `Mcp-Name`on
`test_tools_list_without_mcp_name_passes`.

Meetodi `resources/read`, `Mcp-Name` puhul sisaldab URI-t päis, näiteks
`Mcp-Name: forecast://regions`. Väärtuse puhul, mida ei saa edastada lihtsa ASCII-na, kasutatakse
tähist `=?base64?...?=` ja lüüs dekodeerib selle enne võrdlemist.

Lüüs teeb kontrollid kindlas järjekorras ja iga tõrge peatab
päringu enne millegi edastamist:

1. Lükka tagasi brauseri päritolu `Origin` (403)mitte-JSON-sisu (415)või sisu, mis ületab
   64 KB (413).
2. Autendi esitaja tõend (401).
3. Parsi üks JSON-RPC päring (`-32700` või `-32600`).
4. Lükka tagasi korduv marsruutimispäis, puuduv `MCP-Protocol-Version`
   (`-32020`)või versioon, mida lüüs ei toeta (`-32022`).
5. Kontrolli päiseid `Mcp-Method` ja `Mcp-Name` sisu suhtes (`-32020`).
6. Otsi tööriista või meetodit lüüsi poliitikast. Kõik, mida loendis pole, saab vastuseks
   403 `access_denied`.
7. Kontrolli iga `Mcp-Param-*` päist tööriistaargumentide suhtes (`-32020`).
8. Kontrolli ulatusi (403 `insufficient_scope`).
9. Salvesta lüüsi jäljelõik ja edasta valideeritud baidid.

Sisuga vastuolus olev päis saab vastuseks HTTP 400 ja JSON-RPC vea,
näiteks:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Peegelda mittesalajast argumenti märkega `Mcp-Param-Region`

Server võib paluda klientidel kopeerida tööriistaargument päisesse `Mcp-Param-{Name}`
. Ilmaprognoosi piirkond pole salajane, seega Pythoni server annoteerib selle:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` tagastab seejärel selle omaduse skeemi ja klient saadab päise
`Mcp-Param-Region: north` iga väljakutsega:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Spetsifikatsiooni järgi on annotatsioon kehtetu, kui selle väärtus on tühi, ei ole
RFC 9110 tunnus või kordab teist annotatsiooni tõstutundetult. See on
kehtetu ka parameetril `number`, `object`või `array` või omadusel,
milleni jõutakse läbi `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
või `$ref`. Kliendid peavad kehtetu annotatsiooniga tööriista oma
tööriistaloendist eemaldama. Pythoni SDK läheb kaugemale ja keeldub tööriista registreerimast.

> [!IMPORTANT]
> Puhverserverid, koormustasakaalustid ja logid näevad päiste väärtusi. Ära kunagi annoteeri
> parooli, API-võtit, tõendit ega isikuandmeid. Spetsifikatsiooni järgi serverid
> **EI PEAKS** seda tegema.

Lüüs edastab ka päise `Mcp-Param-*` mida ta ei tunne, nagu
spetsifikatsioon nõuab, kuid see päis ei muuda kunagi poliitikaotsust.

## Esmalt autendi, seejärel autoriseeri sisu põhjal

Lüüs teeb kaks eraldi kontrolli ja kummagi tõrget katab
eraldi test.

**Autentimine** vastab küsimusele „Kes päringu esitab?“. Lüüs kontrollib
allkirja, `iss`, `aud`ja `exp`. Teise väljastaja tõend lükatakse tagasi isegi
siis, kui see sisaldab kõiki ulatusi, ning teise ressursi jaoks loodud tõend lükatakse tagasi,
sest sihtrühm peab olema selle lüüsi URL. Mõlemad saavad vastuseks 401 `invalid_token`.
Ilma tõendita päring saab vastuseks 401 ilma veakoodita ning lisaks `scope` ja
`resource_metadata` et klient teaks, kust alustada:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autoriseerimine** vastab küsimusele „Kas päringu esitaja tohib teha seda, mida sisu nõuab?“. Lüüs
loeb tööriista nime sisust (pärast päiste vastavuse kontrollimist) ja
otsib nõutava ulatuse. `slots:admin` hõlmab ulatust `slots:book`, sest
serverid peavad arvestama ulatuste hierarhiat. Puuduva ulatuse korral tagastatakse üks
väljakutse, milles on loetletud kõik toimingu jaoks vajalikud ulatused:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Tuletatud päised ei autoriseeri kunagi. Päring, mille päised nimetavad
`get_forecast` samas kui sisu kutsub välja `book_slot` ei läbi päisekontrolli enne,
kui ulatuste loogikat üldse käivitatakse. Päringu esitaja identiteet pärineb ainult tõendi `sub`
väitest. Lüüs eirab päist `clientInfo` ja edastab ainult lubatud loendis olevad
päised, nii et päis nagu `X-User: admin` ei jõua kunagi serverini.

MCP-server valideerib sama tõendi ja kontrollib ulatusi uuesti, nii et päring,
mis lüüsist möödub, ei saa ikkagi teha rohkem, kui selle tõend lubab. Kui
server kutsub välja teenusepakkuja, kasutab see oma mandaati, mitte kunagi kasutaja tõendit.

## Taotle puuduva ulatuse korral täiendavat autoriseerimist

Kui host saab vastuseks `403 insufficient_scope`, siis see:

1. Loeb `scope` väljakutsest.
2. Taotleb varem küsitud ulatuste ja väljakutses nõutud
   ulatuste ühendit. Pythonis teeb seda `union_scopes()` moodulist `mcp.client.auth.utils` .
3. Käivitab nõusolekuprotsessi. Harjutuse väljastaja kutsub välja nõusoleku tagasikutsungi, mille test saab seadistada
   heaks kiitma, tagasi lükkama või andma ainult osa ulatustest.
4. Kontrollib `iss` autoriseerimisvastuses registreeritud väljastaja suhtes
   enne koodi lunastamist (RFC 9207).
5. Proovib algset päringut üks kord uuesti, kasutades uut tokenit ja uut päringu ID-d.

Klient lubab iga serveri ja toimingu kohta ühe täiendava autoriseerimise. Kui kasutaja
keeldub, väljastab klient vea `StepUpDeclined`, säilitab olemasoleva tokeni ega
küsi selle toimingu puhul uuesti nõusolekut. Vana tokeni juba lubatud päringud
jätkavad töötamist. Kui väljastaja annab ainult osa ulatustest, siis korduspäring
nurjub taas ja klient lõpetab, selle asemel et lõputult korrata.

> [!NOTE]
> Labori väljastajal puuduvad brauseri ümbersuunamine, PKCE, avastamine ja kliendi
> registreerimine. See demonstreerib ainult nõusoleku-, ulatuste ühendamise, `iss`ja korduspäringu loogikat. Täieliku autoriseerimiskoodi voo jaoks kasuta
> kas [CIMD autoriseerimisnäidist](../../02-Security/samples/cimd-dcr-auth/README.md)
> või päris identiteedipakkujat.

## Jälje edastamine MCP-hüppe kaudu

Host lisab päringusse W3C jäljekonteksti `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Iga hüpe alustab sama jälje ID ja uue span ID-ga alamspani:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Lüüsi ja serveri spanid on sama taseme spanid, sest lüüs edastab
sisu muutmata kujul, nii et `_meta.traceparent` viitab endiselt hosti spanile. Selleks et
lüüs oleks serveri vanemspan, peaks see äsja valideeritud sisu
ümber kirjutama.

Pakkujale tehtava päringu puhul saadab server jälje standardsetes HTTP-päistes. See
edastab `tracestate` ainult siis, kui see on `traceparent` parsitud, ja säilitab ainult
lubatud pagasivõtmed. See eemaldab semikoolonitega eraldatud liikmeatribuudid,
sest võtmete lubatud loend ei luba neid atribuute. See eemaldab
`user.email` nii eraldi liikmena kui ka atribuudi kujul `tenant`väljast. Vigane
`traceparent` ei põhjusta päringu nurjumist. Server alustab uut jälge ja eemaldab
`tracestate`nagu W3C Trace Context nõuab.

## Kaotatud vastuse järel päringu kordamine ilma kõrvalmõjuta

28.07.2026 kaob katkise vastusevoo tõttu pooleliolev päring. Puudub
taasesitus. `Last-Event-ID` Klient peab päringu uuesti saatma uue
päringu ID-ga, seega peab sinu rakendus kordamise ohutuks tegema.

Testlüüs edastab `book_slot` kutse, laseb broneeringul kinnituda ja
seejärel tagastab tühja sündmusvoo. Klient ei näe vastust ja väljastab vea
`ResponseLost`. Seejärel saadab see samad argumendid, sealhulgas sama
`operation_key`uue JSON-RPC ID all. Broneeringuhoidla kasutab võtmena helistajat
ja toimingu võtit, seega tagastab see esimese broneeringu, kasutades `replayed: true`
selle asemel et uuesti broneerida. Vastav test näitab, et uue võtmega broneeritaks
kaks korda, ning teine test näitab, et sama võtme kasutamine erinevate argumentidega nurjub.

> [!TIP]
> Loo toimingu võti kasutaja iga kavatsuse jaoks üks kord enne esimest
> katset ning kasuta seda sama kavatsuse kõigil korduskatsetel.

## Normatiivsed nõuded ja labori praktika

| Reegel | Tase | Allikas | Labori tõendus |
| --- | --- | --- | --- |
| Saada `Mcp-Method` iga päringuga ja `Mcp-Name` päis `tools/call`, `resources/read`päistes ning `prompts/get` | KOHUSTUSLIK | [Standardsed päringupäised](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Marsruutimistestid |
| Puuduva või mittevastava marsruutimispäise korral tagasta 400 ja `-32020` | PEAB | [Serveripoolne valideerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Marsruutimistestid |
| Vahendaja, mis toetub peegeldatud päistele, lükkab puuduva või vanema versiooni tagasi | PEAKS | [Serveripoolne valideerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Versioonitestid |
| Serverid võivad parameetreid annoteerida; kliendid peegeldavad neid ja jätavad kehtetute annoteeringutega tööriistad välja | VÕIB / PEAB | [Tööriista parameetrite kohandatud päised](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` testid |
| Ära annoteeri tundlikke parameetreid | EI PEAKS | [Tööriistad: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` on ainus annoteeritud väärtus |
| Valideeri päiseväärtused sisu suhtes; edasta tundmatud `Mcp-Param-*` päised | PEAB | [Serveri käitumine kohandatud päiste puhul](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` testid |
| Valideeri `Origin` päis ja lükka kehtetu päis tagasi veaga 403 | PEAB | [Turve ja lõpp-punkt](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin-test |
| Valideeri tokeni sihtrühm; tagasta kehtetu või aegunud tokeni korral 401 | PEAB | [Tokeni käsitlemine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Autentimistestid |
| Ära edasta kliendi tokenit ülesvoolu API-le | EI TOHI | [Turvakaalutlused](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Pakkuja mandaadi test |
| Tagasta 403 koos `insufficient_scope`, `scope`ja `resource_metadata`ning loetle ühes väljakutses kõik vajalikud ulatused | PEAKS | [Käitusaegsed ebapiisava ulatuse vead](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Ulatuste testid |
| Arvesta ulatuste hierarhiatega | PEAB | [Täiendava autoriseerimise voog](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` test |
| Küsi ulatuste ühendit, korda päringut kõige rohkem paar korda ja jälgi katseid | PEAKS | [Täiendava autoriseerimise voog](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Täiendava autoriseerimise testid |
| Valideeri olemasolev `iss` enne koodi lunastamist | PEAB | [Autoriseerimisvastuse valideerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 testid |
| Kui olemas, `traceparent`, `tracestate`ja `baggage` järgi W3C vorminguid | PEAB | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Jäljetestid |
| Esita katkise voo päring uuesti uue päringu ID-ga | PEAB | [Muudatuste logi punkt 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Kaotatud vastuse testid |
| Keela tundmatud tööriistad, luba edastatavad päised loendisse, filtreeri pagas ja kasuta toimingu võtit | Praktika | See labor | Kõik testirühmad |

## Kontrollide vastendamine Azure API Managementiga (valikuline)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) visandab samad kontrollid Azure API
Managementi poliitikana, järgides
[APIM-i piiri seadistamine](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
See kasutab `validate-jwt` autentimiseks, parsib sisu funktsiooniga
`preserveContent: true`, võrdleb `Mcp-Method`, `Mcp-Name`ja
`Mcp-Param-Region` sisu suhtes, kontrollib valideeritud tokeni ulatusi ning
edastab päringu koos `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` on testimata valikuline lisa. Seda ei juurutatud ega käivitatud. Testi
> seda tootmisvälises API Managementi eksemplaris, enne kui sellele toetuma hakkad. Viitekäitumise määravad
> Pythoni ja TypeScripti testid.

## SDK-de märgatavad erinevused

- **Kehtetud annoteeringud:** Python väljastab tööriista registreerimisel vea `InvalidSignature` kui registreerid
  tööriista. TypeScript 2.4.0 logib hoiatuse ja registreerib selle siiski, seega
  kontrollib TypeScripti test lüüsi enda annoteeringute skannerit.
- **Marsruutimise kontrollid:** Pythoni `classify_inbound_request()` kontrollib `Mcp-Name`.
  TypeScripti SDK hoiab oma olemasolu- ja nimekontrollid sisemised, seega
  `src/gateway.ts` teeb need ise.
- **Puuduva tokeni väljakutse:** Mõlemad labori lüüsid ei saada veakoodi, kui
  token puudub, nagu RFC 6750 jaotis 3.1 soovitab. TypeScripti SDK enda
  väljakutse `requireBearerAuth` lisab `invalid_token`.
- **Topoloogia:** Python käitab lüüsi, serverit ja pakkujat kolme
  loopback-kuulajana. TypeScript käitab loopbackil ainult lüüsi ning kutsub
  serverit ja pakkujat protsessi sees.

## Käitumise kontrollimine

Pythonis on 44 testi failis `test_gateway.py`, TypeScriptis aga 27 testi failis
`test/gateway.test.ts`. Need ei vaja võrguühendust ja kasutavad ajutisi loopback-porte.

| Kriteerium | Pythoni test | TypeScripti test |
| --- | --- | --- |
| Kehtiv päring, milles puudub `Mcp-Name` läbib kontrolli | `test_tools_list_without_mcp_name_passes` | „tools/loend ilma Mcp-Name-ita läbib kontrolli“ |
| `Mcp-Name` on URI aadressil `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Üle kandmata |
| Puuduv või mittevastav `Mcp-Method` annab 400 ja `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „puuduv Mcp-Method lükatakse tagasi veaga 400 ja -32020“, „Mcp-Method, mis ei ühti sisuga, lükatakse tagasi“ |
| Puuduv või mittevastav `Mcp-Name` lükatakse tagasi ega edastata edasi | `test_missing_mcp_name_on_tools_call_rejected` | „Mcp-Name, mis ei ühti sisuga, lükatakse tagasi ega edastata edasi“, „tools/kutse ilma Mcp-Name-ita lükatakse tagasi ega edastata edasi“ |
| Protokolli versiooni kontrollitakse | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „puuduva protokolliversiooni korral on viga -32020 ja vanema versiooni korral -32022“ |
| Korduvad päised, `Origin`ja GET-päring lükatakse tagasi | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | „korduv marsruutimispäis lükatakse tagasi“ |
| Kehtiv `Mcp-Param-Region` annoteering peegeldatakse ja valideeritakse | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „loetletud skeem sisaldab x-mcp-headerit ja SDK klient peegeldab seda“ |
| Kehtetu annoteering lükatakse tagasi | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | „kehtivad ja kehtetud x-mcp-headeri annoteeringud“ |
| Päise/ja sisu mittevastavus või puuduv `Mcp-Param` päis lükatakse tagasi | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | „Region-päis, mis ei ühti sisuga, lükatakse tagasi ega edastata edasi“, „puuduv Region-päis lükatakse tagasi“ |
| Tundmatu `Mcp-Param` päis edastatakse edasi ega anna õigusi | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Üle kandmata |
| Autentimine: puuduv token, väljastaja, sihtrühm, aegumine, allkiri | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „puuduva tokeni korral saadakse 401 koos ressursi metaandmetega ja veakoodita“, „vale väljastaja tokeni korral saadakse 401 isegi kõigi ulatuste olemasolul“, „teise ressursi jaoks mõeldud tokeni korral saadakse 401“, „aegunud tokeni korral saadakse 401“ |
| Autoriseerimine: ulatused, mida käsitletakse väljastajast eraldi | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „puuduva ulatuse korral saadakse 403 insufficient_scope koos taotletava ulatusega“ |
| Projektsioonipäised ja `clientInfo` ei anna autoriseerimist | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „projektsioonipäised ei anna autoriseerimist: päised nimetavad lubatud tööriista, sisu aga teist“, „identiteet pärineb tokenist, mitte clientInfo-st ega päisest“ |
| Server kontrollib ulatusi uuesti | `test_server_rechecks_scope_when_gateway_bypassed` | „server kontrollib ulatusi uuesti, kui lüüsist minnakse mööda“ |
| Täiendav autoriseerimine: väljakutse, nõusolek, ühend, üks korduskatse | `test_step_up_challenge_consent_union_and_single_retry` | „väljakutse, nõusolek, ulatuste ühend ja üks korduskatse“ |
| Täiendavast autoriseerimisest keeldumine säilitab olemasoleva juurdepääsu ega tekita tsüklit | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „keeldumine säilitab olemasoleva juurdepääsu ega tekita tsüklit“ |
| Täiendava autoriseerimise korduskatsed on piiratud | `test_step_up_bounded_when_issuer_grants_subset` | „korduskatsed on piiratud, kui väljastaja annab ainult osa ulatustest“ |
| RFC 9207 `iss` kontrollitakse enne koodi vahetamist | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „RFC 9207: vale või puuduv iss peatab voo enne tokeni vahetamist“ |
| Pakkujani jõuavad sama jälje ID ja õiged vanemlingid | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „sama jälje ID, uued span ID-d, tracestate säilitatud, tundlik pagas eemaldatud“ |
| `tracestate` säilitatakse, tundlik pagas eemaldatakse ja kasutaja tokenit ei edastata edasi | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „sama jälje ID, uued span ID-d, tracestate säilitatud, tundlik pagas eemaldatud“ |
| Vigane `traceparent` alustab uut jälge | `test_malformed_traceparent_starts_new_trace_not_rejected` | „vigane traceparent alustab uut jälge, selle asemel et päring nurjuks“ |
| Kaotatud vastus: uus ID, sama võti, üks kõrvalmõju, ei mingit `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „uus päringu ID, sama toimingu võti, üks broneering“ |
| Kadunud vastus, mille puhul korduskatseid enam pole, tekitab `ResponseLost` | `test_fresh_key_retry_would_double_book` | "korduskatsete lõppemisel avaldub kadunud vastus veana ResponseLost" |
| Uue võtmega tehakse broneering kaks korda, kuid taaskasutatud võti uute argumentidega põhjustab vea | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Pole üle kantud |
| Dokumenteeritud demo väljund vastab ootustele | `test_documented_demo_output` | Ei kohaldu |

## Mida see labor ei käsitle

- Päris identiteedipakkujat, brauseri ümbersuunamisi, PKCE-d, autoriseerimisserveri
  avastamist, kliendi registreerimist ja värskendustõendeid.
- OpenTelemetry SDK-d ja eksportijat. Labor salvestab spanid mällu, et testid
  saaksid neid kontrollida.
- Vastuste vahemällu salvestamine lüüsis. Kontrollige iga tulemuse `cacheScope` enne, kui
  ühine vahepealne puhverserver selle vahemällu salvestab.
- Tasks-laiendit, päringumäära piiramist ega tootmiskeskkonna võtmehaldust.

## Lähteallikad

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, ning
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (lükkab registreerimisel tagasi kehtetu `x-mcp-header` registreerimisel) ja
  `src/mcp/client/auth/utils.py` (`union_scopes` ja
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) ning
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Labori mustrid järgivad `02-Security/samples/cimd-dcr-auth` selles
  hoidlas, ilma seda muutmata.
- [Voogedastatav HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autoriseerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  ja [2026-07-28 muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), ja
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Naaske [täiustatud teemade õppetundide juurde](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->