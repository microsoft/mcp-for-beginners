# Vartų politika: autorizuokite užklausą, kurią vartai iš tikrųjų persiunčia

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Daugelyje MCP diegimų prieš serverį įrengiami vartai. Vartai nukreipia
riboją dažnį ir autorizuoja srautą, dažnai neanalizuodami JSON. Nuo
2026-07-28 HTTP klientai nukopijuoja JSON-RPC metodą, įrankio arba ištekliaus pavadinimą
ir pasirinktus įrankio argumentus į HTTP antraštes, kad vartai galėtų tai atlikti
nedidelėmis sąnaudomis. Šios antraštės yra kliento pateikti teiginiai, o ne faktai. Šioje laboratorijoje
sukursite vartus, kurie patikrina, ar antraštės sutampa su turiniu, autentifikuoja
žetoną ir tada autorizuoja pagal žetoną bei persiunčiamą turinį, o ne vien
pagal antraštę.

Įsivaizduokite biurų pastato registratūrą. Jūsų lankytojo lipduke parašyta „3 aukštas,
susitikimas su Samu.“ Apsauga patikrina, ar lipdukas atitinka lankytojų žurnale
esantį įrašą, patikrina jūsų asmens dokumentą ir priima sprendimą pagal įrašą bei
asmens dokumentą. Jei lipduko duomenys nesutampa su įrašu, turite grįžti į registratūrą,
o vien lipdukas niekada neatidaro durų.

## Mokymosi tikslai

- Patikrinkite `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, ir `Mcp-Param-*`
  su JSON-RPC turiniu; nesutapimo atveju pateikite HTTP 400 ir `-32020`.
- Pažymėkite nepaslaptį įrankio argumentą naudodami `x-mcp-header`, ir atpažinkite
  anotacijas, kurias specifikacija draudžia.
- Autentifikavimą (parašą, išdavėją, auditoriją, galiojimo pabaigą) atskirkite nuo
  autorizavimo (apimčių)ir įrodykite, kad išvestos antraštės nesuteikia prieigos.
- Grąžinkite `403 insufficient_scope` iššūkį, tada atlikite apribotą prieigos lygio padidinimą, kuris
  prašo apimčių sąjungos ir apdoroja atvejį, kai naudotojas atsisako.
- Perduokite W3C `traceparent`, `tracestate`, ir `baggage` per MCP šuolį į
  žemesnio lygmens teikėją, o pakeliui pašalinkite jautrius duomenis.
- Pakartokite rašymo operaciją, kurios atsakymas buvo prarastas, naudodami naują užklausos ID ir tą patį
  operacijos raktą, kad įrašymas įvyktų vieną kartą.

## Būtinos žinios

Atlikite [OAuth apsaugotą MCP pasisveikinimo pavyzdį](../mcp-oauth2-demo/README.md),
[MCP įrankių užklausų maršrutizavimas](../mcp-routing/README.md), ir
[būsenos neturinčių užklausų bei aiškių rankenėlių pavyzdį](../../03-GettingStarted/17-stateless-core/README.md).
Pavyzdyje [CIMD autorizavimas](../../02-Security/samples/cimd-dcr-auth/README.md)
pristatomi antraščių ir RFC 9207 patikrinimai, kuriais remiasi ši laboratorija.

| Kalba | Vykdymo aplinka | Prisegta SDK versija | Instrukcijos |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python sprendimas](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` ir `@modelcontextprotocol/client` 2.4.0 | [TypeScript sprendimas](solution/typescript/README.md) |

Jums nereikia debesijos prenumeratos, tikro tapatybės teikėjo ar gamybinės aplinkos
prisijungimo duomenų. Viskas veikia naudojant `127.0.0.1` ir vietinį išdavėją, kurio pasirašymo
raktas tyčia viešas, todėl niekada jo nenaudokite pakartotinai. Šios pamokos pabaigoje pateikta „Azure API Management“ politika
yra pasirenkama, neišbandyta papildoma užduotis.

## Užklausos eiga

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

Kiekvieną sprendimą sudaro tos pačios keturios dalys:

| Dalis | Python | TypeScript | Paskirtis |
| --- | --- | --- | --- |
| Vartai | `gateway.py` | `src/gateway.ts` | Patikrina, autentifikuoja, autorizuoja, užfiksuoja seką ir persiunčia tikslius patikrintus baitus. |
| MCP serveris | `server.py` | `src/server.ts` | Pateikia `get_forecast(region)` ir `book_slot(operation_key, region, slot)`, iš naujo tikrina apimtis ir iškviečia teikėją. |
| Pagrindinis klientas | `client.py` | `src/client.ts` | Atitinka antraštes, padidina apimtis, perduoda sekimo kontekstą ir saugiai pakartoja užklausas praradus atsakymus. |
| Laboratorijos išdavėjas | `tokens.py` | `src/tokens.ts` | Išduoda ir patikrina HS256 žetonus, taip pat atlieka fiktyvų sutikimo bei kodo apsikeitimo procesą. |

## Paleiskite laboratoriją

Kataloge [`solution/python`](solution/python/README.md), įdiekite prisegtą SDK ir
paleiskite pagrindinį klientą. Jis paleidžia teikėją, MCP serverį ir vartus
laisvuose ciklinio ryšio prievaduose.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Tikėtina išvestis:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Išvestis | Ką tai rodo |
| --- | --- |
| `tools/list` | Nė vienas įrankis neatmetamas, todėl abiejų `x-mcp-header` anotacijos galioja. |
| `same_trace` | Serverio seka naudoja tą patį sekimo ID kaip ir pagrindinis klientas. |
| `provider hop` | Pagrindinis klientas išsiuntė `tenant=contoso,user.email=alice@example.com`. Paslaugą pasiekė tik leidžiamų sąraše esantis `tenant` narys. |
| `step-up consent` | Žetonas turėjo `forecast:read`. `book_slot` Iššūkyje prašyta `slots:book`, o klientas paprašė abiejų apimčių sąjungos. |
| `book_slot` | Vartai atmetė pirmąjį atsakymą po to, kai rezervacija buvo patvirtinta. Bandant dar kartą naudotas naujas užklausos ID ir tas pats operacijos raktas, todėl saugykla pakartojo rezervacijos atsakymą, o ne sukūrė antrą rezervaciją. |

TypeScript sprendime yra tik testai. Kataloge
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Sutikrinkite maršrutizavimo antraštes su turiniu

„Streamable HTTP“ klientas siunčia šias antraštes su kiekviena POST užklausa. Vartai gali
jas perskaityti neanalizuodami JSON, todėl pirmiausia turi patikrinti, ar jos teisingos.

| Antraštė | Turinio šaltinis | Privaloma |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Kiekvienai užklausai |
| `Mcp-Method` | `method` | Kiekvienai užklausai |
| `Mcp-Name` | `params.name` | `tools/call` ir `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Metodas, kuris nieko neįvardija, pavyzdžiui, `tools/list` arba `server/discover`, neturi
`Mcp-Name`, todėl vartai jį priima:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Pradėkite nuo galiojančios užklausos ir pakeiskite vieną dalyką; vartai ją atmes
dar nieko nepersiuntę. Tai tie patys neigiami atvejai, kuriuos
[2.x saugumo pavyzdys](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
siunčia savo serveriui:

| Galiojančios užklausos pakeitimas | Rezultatas | Python testas |
| --- | --- | --- |
| Pašalinti `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Siųsti `Mcp-Method: tools/list` su `tools/call` turiniu | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Siųsti `tools/call` be `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Siųsti `resources/read` su `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Pašalinti `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Siųsti `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` su `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Galiojanti `tools/list` aukščiau pateikta užklausa be `Mcp-Name`yra
`test_tools_list_without_mcp_name_passes`.

Skirta `resources/read`, `Mcp-Name` perduoda URI, pavyzdžiui,
`Mcp-Name: forecast://regions`. Reikšmė, kurios negalima perduoti kaip paprasto ASCII teksto, naudoja
žymeklį, o vartai ją iškoduoja prieš palygindami. `=?base64?...?=` žymeklį, o vartai ją iškoduoja prieš palygindami.

Vartai patikras vykdo nustatyta tvarka, o kiekviena nesėkmė sustabdo
užklausą prieš ką nors persiunčiant:

1. Atmeskite naršyklės užklausą `Origin` (403), ne JSON turinį (415)arba turinį, didesnį nei
   64 KB (413).
2. Autentifikuokite nešiklio žetoną (401).
3. Išanalizuokite vieną JSON-RPC užklausą (`-32700` arba `-32600`).
4. Atmeskite pasikartojančią maršrutizavimo antraštę, trūkstamą `MCP-Protocol-Version`
   (`-32020`)arba vartų nepalaikomą versiją (`-32022`).
5. Patikrinkite `Mcp-Method` ir `Mcp-Name` pagal turinį (`-32020`).
6. Vartų politikoje raskite įrankį arba metodą. Viskas, kas neįtraukta į sąrašą, bus
   403 `access_denied`.
7. Patikrinkite kiekvieną `Mcp-Param-*` antraštę pagal įrankio argumentus (`-32020`).
8. Patikrinkite apimtis (403 `insufficient_scope`).
9. Užfiksuokite vartų seką ir persiųskite patvirtintus baitus.

Jei antraštė nesutampa su turiniu, pateikiama HTTP 400 ir JSON-RPC klaida,
pavyzdžiui:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Perduokite nepaslaptį argumentą naudodami `Mcp-Param-Region`

Serveris gali paprašyti klientų nukopijuoti įrankio argumentą į `Mcp-Param-{Name}`
antraštę. Prognozės regionas nėra paslaptis, todėl Python serveris jį anotuodamas nurodo:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` tada grąžina šią ypatybės schemą, o klientas su kiekvienu iškvietimu siunčia
`Mcp-Param-Region: north` :

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Pagal specifikaciją anotacija negalioja, jei jos reikšmė tuščia, neatitinka
RFC 9110 žetono reikalavimų arba, neatsižvelgiant į raidžių dydį, dubliuoja kitą anotacijos atvejį. Ji taip pat negalioja
įrankio `number`, `object`arba `array` parametrui arba ypatybei,
pasiekiamai per `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
arba `$ref`. Klientai privalo pašalinti įrankį su netinkama anotacija iš savo
įrankių sąrašo. Python SDK žengia dar toliau ir atsisako užregistruoti įrankį.

> [!IMPORTANT]
> Tarpiniai serveriai, apkrovos balansavimo įrenginiai ir žurnalai gali matyti antraščių reikšmes. Niekada nežymėkite
> slaptažodžio, API rakto, žetono ar asmens duomenų. Specifikacijoje nurodoma, kad serveriai
> **NETURĖTŲ** taip elgtis.

Vartai taip pat persiunčia `Mcp-Param-*` antraštę, kurios neatpažįsta, kaip reikalauja
specifikacija, tačiau ši antraštė niekada nekeičia politikos sprendimo.

## Autentifikuokite, tada autorizuokite pagal turinį

Vartai atlieka dvi atskiras patikras, ir kiekvienai nesėkmei skirtas atskiras
testas.

**Autentifikavimas** atsako į klausimą „Kas skambina?“ Vartai patikrina
parašą, `iss`, `aud`, ir `exp`. Žetonas iš kito išdavėjo atmetamas net
jei jame yra visos apimtys, o žetonas, išduotas kitam ištekliui, atmetamas
nes auditorija turi būti šių vartų URL. Abiem atvejais pateikiama 401 `invalid_token`.
Užklausa be žetono gauna 401 be klaidos kodo, taip pat `scope` ir
`resource_metadata` , kad klientas žinotų, nuo ko pradėti:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Autorizavimas** atsako į klausimą „Ar šis skambinantysis gali atlikti tai, ko prašoma turinyje?“ Vartai
iš turinio nuskaito įrankio pavadinimą (patvirtinę, kad antraštės su juo sutampa,) ir
suranda reikiamą apimtį. `slots:admin` reiškia `slots:book`, nes
serveriai privalo atsižvelgti į apimčių hierarchijas. Jei trūksta apimties, pateikiamas vienas
iššūkis, kuriame išvardytos visos operacijai reikalingos apimtys:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Išvestos antraštės niekada nesuteikia autorizacijos. Užklausa, kurios antraštėse nurodytas
`get_forecast` , o turinyje iškviečiamas `book_slot` nepraeina antraščių patikros, todėl
apimčių tikrinimas net nepradedamas. Skambinančiojo tapatybė nustatoma tik pagal žetono `sub`
teiginį. Vartai ignoruoja `clientInfo` ir persiunčia tik leidžiamų sąraše esančias
antraštes, todėl tokia antraštė kaip `X-User: admin` serverio nepasiekia.

MCP serveris iš naujo patvirtina tą patį žetoną ir patikrina apimtis, todėl užklausa,
aplenkianti vartus, vis tiek negali atlikti daugiau, nei leidžia jos žetonas. Kai
serveris iškviečia teikėją, jis naudoja savo kredencialą, o ne naudotojo žetoną.

## Padidinkite prieigos lygį, kai trūksta apimties

Kai pagrindinis klientas gauna `403 insufficient_scope`, jis:

1. Nuskaito `scope` iššūkį.
2. Paprašo anksčiau prašytų ir iššūkyje nurodytų apimčių sąjungos.
   Python aplinkoje `union_scopes()` iš `mcp.client.auth.utils` tai atlieka.
3. Vykdo sutikimo procesą. Laboratorijos išdavėjas iškviečia sutikimo funkciją, kurią testas gali nustatyti
   taip, kad ji patvirtintų, atsisakytų arba suteiktų tik kai kurias apimtis.
4. Patikrina `iss` autorizavimo atsakyme ir palygina su įrašyta išdavėjo reikšme
   prieš išpirkdamas kodą (RFC 9207).
5. Pakartoja pradinę užklausą vieną kartą, naudodamas naują prieigos raktą ir naują užklausos ID.

Klientas kiekvienam serveriui ir operacijai leidžia vieną prieigos lygio padidinimą. Jei naudotojas
atsisako, klientas iškelia `StepUpDeclined`, išsaugo turimą prieigos raktą ir
daugiau nerodo raginimo tai operacijai. Užklausos, kurias jau leido senasis prieigos raktas,
ir toliau veikia. Jei išdavėjas suteikia tik dalį aprėpčių, pakartota užklausa
vėl nepavyksta, ir klientas sustoja, užuot kartojęs ciklą.

> [!NOTE]
> Laboratorinis išdavėjas neturi naršyklės peradresavimo, PKCE, aptikimo ar klientų
> registravimo. Jis tik parodo sutikimo, aprėpčių sąjungos `iss`ir pakartojimo logiką. Naudokite
> visą [CIMD autorizavimo pavyzdį](../../02-Security/samples/cimd-dcr-auth/README.md)
> arba tikrą tapatybės teikėją visam autorizavimo kodo srautui.

## Perduokite sekimo kontekstą per MCP perėjimą

Pagrindinis kompiuteris į užklausos `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

antraštes įrašo W3C sekimo kontekstą. Kiekviename perėjime sukuriama antrinė atkarpa su tuo pačiu sekimo ID ir nauju atkarpos ID:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Šliuzo ir serverio atkarpos yra lygiavertės, nes šliuzas persiunčia
nepakeistą turinį, todėl `_meta.traceparent` vis dar nurodo pagrindinio kompiuterio atkarpą. Kad
šliuzas būtų serverio tėvinė atkarpa, jis turėtų perrašyti turinį, kurį ką tik
patikrino.

Perėjime į teikėją serveris siunčia sekimą standartinėse HTTP antraštėse. Jis
persiunčia `tracestate` tik tada, kai `traceparent` išanalizuota, ir išsaugo tik
leidžiamų sąraše esančius bagažo raktus. Jis pašalina kabliataškiais atskirtas nario ypatybes,
nes raktų leidžiamų sąraše tų ypatybių nėra. Taip pašalinamas
`user.email` ir kaip atskiras narys, ir kaip ypatybė iš `tenant`. Netaisyklingas
`traceparent` nesustabdo iškvietimo. Serveris pradeda naują sekimą ir pašalina
`tracestate`, kaip reikalaujama W3C Trace Context.

## Pakartokite užklausą praradus atsakymą, nesukeldami antro šalutinio poveikio

2026-07-28 sugedęs atsakymo srautas praranda vykdomą užklausą. Nėra
pakartotinio `Last-Event-ID` siuntimo. Klientas turi siųsti užklausą dar kartą su nauju
užklausos ID, todėl jūsų programa turi užtikrinti saugų pakartojimą.

Bandomasis šliuzas persiunčia `book_slot` iškvietimą, leidžia užbaigti rezervaciją, o
tada grąžina tuščią įvykių srautą. Klientas negauna atsakymo ir iškelia
`ResponseLost`. Tada jis siunčia tuos pačius argumentus, įskaitant tą patį
`operation_key`, bet su nauju JSON-RPC ID. Rezervacijų saugykla indeksuojama pagal skambinantįjį
ir operacijos raktą, todėl grąžinama pirmoji rezervacija su `replayed: true`
užuot rezervavus dar kartą. Atitinkamas testas rodo, kad naudojant naują raktą būtų rezervuota
du kartus, o kitas testas rodo, kad pakartotinai panaudojus raktą su kitais argumentais įvyksta klaida.

> [!TIP]
> Sugeneruokite operacijos raktą vieną kartą kiekvienam naudotojo ketinimui, prieš pirmąjį
> bandymą, ir pakartotinai naudokite jį kiekviename to ketinimo pakartojime.

## Normatyviniai reikalavimai ir laboratorinė praktika

| Taisyklė | Lygis | Šaltinis | Laboratorijos įrodymai |
| --- | --- | --- | --- |
| Siųskite `Mcp-Method` su kiekviena užklausa ir `Mcp-Name` su `tools/call`, `resources/read`bei `prompts/get` | REQUIRED | [Standartinės užklausų antraštės](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Maršrutizavimo testai |
| Atmeskite trūkstamą arba neatitinkančią maršrutizavimo antraštę su 400 ir `-32020` | MUST | [Serverio patikra](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Maršrutizavimo testai |
| Tarpinė grandis, priklausanti nuo atspindėtų antraščių, atmeta trūkstamą arba senesnės versijos antraštę | SHOULD | [Serverio patikra](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Versijos testai |
| Serveriai gali anotuoti parametrus; klientai atspindi jų anotacijas ir atmeta įrankius su netinkamomis anotacijomis | MAY / MUST | [Pasirinktinės antraštės iš įrankio parametrų](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` testai |
| Neanotuokite jautrių parametrų | SHOULD NOT | [Įrankiai: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` yra vienintelė anotuota reikšmė |
| Patikrinkite antraščių reikšmes pagal turinį; persiųskite neatpažintas `Mcp-Param-*` antraštes | MUST | [Serverio elgsena su pasirinktinėmis antraštėmis](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` testai |
| Patikrinkite `Origin` antraštę ir atmeskite netinkamą su 403 | MUST | [Sauga ir galinis taškas](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin testas |
| Patikrinkite prieigos rakto auditoriją; netinkamo arba nebegaliojančio rakto atveju grąžinkite 401 | MUST | [Prieigos rakto tvarkymas](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Autentifikavimo testai |
| Nepersiųskite kliento prieigos rakto į aukštesnio lygio API | MUST NOT | [Saugumo aspektai](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Teikėjo kredencialų testas |
| Grąžinkite 403 su `insufficient_scope`, `scope`ir `resource_metadata`, viename iššūkyje išvardydami visas reikalingas aprėptis | SHOULD | [Vykdymo metu pateikiamos nepakankamų aprėpčių klaidos](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Aprėpčių testai |
| Atsižvelkite į aprėpčių hierarchijas | MUST | [Prieigos lygio padidinimo autorizavimo srautas](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` testas |
| Prašykite aprėpčių sąjungos, pakartokite ne daugiau kaip kelis kartus ir sekite bandymus | SHOULD | [Prieigos lygio padidinimo autorizavimo srautas](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Prieigos lygio padidinimo testai |
| Patikrinkite, ar pateiktas `iss` prieš išpirkdami kodą | MUST | [Autorizavimo atsakymo patikra](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 testai |
| Kai pateiktas, `traceparent`, `tracestate`ir `baggage` atitinka W3C formatus | MUST | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Sekimo testai |
| Pakartotinai siųskite užklausą iš nutrūkusio srauto su nauju užklausos ID | MUST | [Changelog 9 punktas](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Prarasto atsakymo testai |
| Atmeskite nežinomus įrankius, leiskite persiųsti tik antraštes iš leidžiamų sąrašo, filtruokite bagažą, naudokite operacijos raktą | Praktika | Ši laboratorija | Visos testų grupės |

## Susiekite patikras su Azure API Management (pasirinktinai)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) pateikia tas pačias patikras kaip Azure API
Management strategiją, laikydamasis
[APIM ribos konfigūravimo](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Ji naudoja `validate-jwt` autentifikavimui, analizuoja turinį naudodama
`preserveContent: true`, palygina `Mcp-Method`, `Mcp-Name`ir
`Mcp-Param-Region` su turiniu, tikrina aprėptis pagal patikrintą prieigos raktą ir
persiunčia užklausą naudodama `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` Tai nepatikrinta pasirenkama užduotis. Ji nebuvo įdiegta ar paleista. Išbandykite
> ne gamybinėje API Management aplinkoje, prieš pradėdami ja pasikliauti. Python ir TypeScript testai apibrėžia
> etaloninę elgseną.

## SDK skirtumai, kuriuos pastebėsite

- **Netinkamos anotacijos:** Python iškelia `InvalidSignature` registruojant
  įrankį. TypeScript 2.4.0 įrašo įspėjimą, bet vis tiek jį užregistruoja, todėl
  TypeScript testas tikrina paties šliuzo anotacijų analizatorių.
- **Maršrutizavimo patikros:** Python `classify_inbound_request()` patikrina `Mcp-Name`.
  TypeScript SDK viduje tikrina, ar reikšmės yra ir ar jų pavadinimai teisingi, todėl
  `src/gateway.ts` šias patikras atlieka pats.
- **Iššūkis, kai trūksta prieigos rakto:** Abu laboratoriniai šliuzai nesiunčia klaidos kodo, kai trūksta
  prieigos rakto, kaip rekomenduojama RFC 6750 3.1 skirsnyje. TypeScript SDK
  savo `requireBearerAuth` prideda `invalid_token`.
- **Topologija:** Python paleidžia šliuzą, serverį ir teikėją kaip tris
  localhost klausytojus. TypeScript paleidžia tik šliuzą localhost aplinkoje ir iškviečia
  serverį bei teikėją tame pačiame procese.

## Patikrinkite elgseną

Python turi 44 testus faile `test_gateway.py`, o TypeScript – 27 testus faile
`test/gateway.test.ts`. Jie veikia neprisijungę prie tinklo ir naudoja laikinus localhost prievadus.

| Kriterijus | Python testas | TypeScript testas |
| --- | --- | --- |
| Tinkama užklausa be `Mcp-Name` pavyksta | `test_tools_list_without_mcp_name_passes` | „tools/sąrašas be Mcp-Name pateikiamas“ |
| `Mcp-Name` yra URI antraštėje `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Neperkelta |
| Trūkstama arba neatitinkanti `Mcp-Method` atmetama su 400 ir `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | „trūkstamas Mcp-Method atmetamas su 400 ir -32020“, „Mcp-Method, neatitinkantis turinio, atmetamas“ |
| Trūkstama arba neatitinkanti `Mcp-Name` atmetama ir nepersiunčiama | `test_missing_mcp_name_on_tools_call_rejected` | „Mcp-Name, neatitinkantis turinio, atmetamas ir nepersiunčiamas“, „tools/iškvietimas be Mcp-Name atmetamas ir nepersiunčiamas“ |
| Protokolo versija tikrinama | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | „trūkstant protokolo versijos grąžinama -32020, o senesnei versijai – -32022“ |
| Pasikartojančios antraštės, `Origin`ir GET atmetami | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | „pasikartojanti maršrutizavimo antraštė atmetama“ |
| Tinkama `Mcp-Param-Region` anotacija atspindima ir patikrinama | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | „išvardytoje schemoje yra x-mcp-header, o SDK klientas ją atspindi“ |
| Netinkama anotacija atmetama | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | „tinkamos ir netinkamos x-mcp-header anotacijos“ |
| Antraštės/turinio neatitiktis arba trūkstama `Mcp-Param` antraštė atmetama | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | „Region antraštė, neatitinkanti turinio, atmetama ir nepersiunčiama“, „trūkstama Region antraštė atmetama“ |
| Neatpažinta `Mcp-Param` antraštė persiunčiama ir nesuteikia jokių teisių | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Neperkelta |
| Autentifikavimas: trūkstamas prieigos raktas, išdavėjas, auditorija, galiojimo laikas arba parašas | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | „už trūkstamą prieigos raktą grąžinama 401 su ištekliaus metaduomenimis ir be klaidos kodo“, „neteisingo išdavėjo prieigos raktas grąžina 401 net ir turint visas aprėptis“, „kito ištekliaus prieigos raktas grąžina 401“, „nebegaliojantis prieigos raktas grąžina 401“ |
| Autorizavimas: aprėptys atskirtos nuo išdavėjo | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | „trūkstama aprėptis grąžina 403 insufficient_scope su aprėptimi, kurios reikia prašyti“ |
| Projektuotos antraštės ir `clientInfo` nesuteikia teisių | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | „projektuotos antraštės nesuteikia teisių: antraštės nurodo leidžiamą įrankį, o turinys – kitą“, „tapatybė nustatoma pagal prieigos raktą, o ne clientInfo ar antraštę“ |
| Serveris iš naujo patikrina aprėptis | `test_server_rechecks_scope_when_gateway_bypassed` | „serveris iš naujo patikrina aprėptis, kai apeinamas šliuzas“ |
| Prieigos lygio padidinimas: iššūkis, sutikimas, sąjunga, vienas pakartojimas | `test_step_up_challenge_consent_union_and_single_retry` | „iššūkis, sutikimas, aprėpčių sąjunga ir vienas pakartojimas“ |
| Atsisakius padidinti prieigos lygį, esama prieiga išsaugoma ir ciklas nekuriamas | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | „atsisakius, esama prieiga išsaugoma ir ciklas nekuriamas“ |
| Pakartojimų didinant prieigos lygį skaičius ribojamas | `test_step_up_bounded_when_issuer_grants_subset` | „pakartojimų skaičius ribojamas, kai išdavėjas suteikia tik dalį aprėpčių“ |
| RFC 9207 `iss` patikrinamas prieš apsikeičiant kodu | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | „RFC 9207: netinkama arba trūkstama iss reikšmė sustabdo procesą prieš apsikeitimą prieigos raktais“ |
| Tas pats sekimo ID ir teisingos tėvinių atkarpų nuorodos į teikėją | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | „tas pats sekimo ID, nauji atkarpų ID, tracestate išsaugota, jautrūs bagažo duomenys pašalinti“ |
| `tracestate` išsaugota, jautrūs bagažo duomenys pašalinti, naudotojo prieigos raktas nepersiųstas | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | „tas pats sekimo ID, nauji atkarpų ID, tracestate išsaugota, jautrūs bagažo duomenys pašalinti“ |
| Netaisyklingas `traceparent` pradeda naują sekimą | `test_malformed_traceparent_starts_new_trace_not_rejected` | „netaisyklingas traceparent pradeda naują sekimą, o ne nutraukia iškvietimą“ |
| Prarastas atsakymas: naujas ID, tas pats raktas, vienas šalutinis poveikis, nėra `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | „naujas užklausos ID, tas pats operacijos raktas, viena rezervacija“ |
| Praradus atsakymą ir nebelikus pakartotinių bandymų, iškeliama `ResponseLost` | `test_fresh_key_retry_would_double_book` | „kai baigiasi pakartotiniai bandymai, prarastas atsakymas pateikiamas kaip ResponseLost“ |
| Naujas raktas sukuria du užsakymus, o pakartotinai panaudotas raktas su naujais argumentais neveikia | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Neperkelta |
| Dokumentuota demonstracinė išvestis sutampa | `test_documented_demo_output` | Netaikoma |

## Ko ši laboratorinė užduotis neapima

- Tikro tapatybės teikėjo, naršyklės peradresavimų, PKCE, autorizacijos serverio
  aptikimo, kliento registravimo ir atnaujinimo žetonų.
- OpenTelemetry SDK ir eksportuotojo. Šioje laboratorinėje užduotyje sekimo duomenys įrašomi atmintyje, kad testai
  galėtų juos patikrinti.
- Atsakymų spartinimo šliuze. Patikrinkite kiekvieno rezultato `cacheScope` prieš tai, kai
  bendras tarpinis mazgas jį išsaugo podėlyje.
- Tasks plėtinio, užklausų dažnio ribojimo ir gamybinės aplinkos raktų valdymo.

## Šaltinių kilmė

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, ir
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (atmeta netinkamą `x-mcp-header` registruojant) ir
  `src/mcp/client/auth/utils.py` (`union_scopes` ir
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) ir
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Šios laboratorinės užduoties šablonai atitinka `02-Security/samples/cimd-dcr-auth` šiame
  saugykloje, jos nekeičiant.
- [Srautinis HTTP transportas](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorizacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  ir [2026-07-28 pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), ir
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Grįžti į [išplėstinių temų pamokas](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->