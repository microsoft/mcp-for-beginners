# Yhdyskäytävän käytäntö&#58; valtuuta pyyntö, jonka yhdyskäytävä todella välittää

> Tämä oppitunti perustuu määrityksen versioon [MCP&#45;määritys 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

Monissa MCP&#45;käyttöönotossa yhdyskäytävä on palvelimen edessä&#46; Yhdyskäytävä reitittää liikenteen,
rajoittaa pyyntöjen määrää ja valtuuttaa liikenteen usein jäsentämättä JSONia&#46; Version
2026&#45;07&#45;28 myötä HTTP&#45;asiakkaat kopioivat JSON&#45;RPC&#45;metodin, työkalun tai resurssin nimen
ja valitut työkalun argumentit HTTP&#45;otsakkeisiin, jotta yhdyskäytävät voivat tehdä tämän
kevyesti&#46; Nämä otsakkeet ovat asiakkaan esittämiä väitteitä, eivät tosiasioita&#46; Tässä harjoituksessa
rakennat yhdyskäytävän, joka varmistaa otsakkeiden vastaavan runkoa, todentaa
tunnisteen ja valtuuttaa sitten tunnisteen ja välittämänsä rungon perusteella, ei koskaan
pelkän otsakkeen perusteella&#46;

Ajattele toimistorakennuksen vastaanottoa&#46; Vierailijakortissasi lukee ”3&#46; kerros,
tapaaminen Samin kanssa&#46;” Vartija tarkistaa, että kortin tiedot vastaavat vierailijalokin
varausta, tarkistaa henkilökorttisi ja tekee päätöksen varauksen ja henkilökortin
perusteella&#46; Jos kortin tiedot eivät vastaa varausta, sinut lähetetään takaisin vastaanottoon,
eikä kortti yksinään koskaan avaa ovea&#46;

## Oppimistavoitteet

- Tarkista `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, ja `Mcp-Param-*`
  JSON&#45;RPC&#45;runkoa vasten ja hylkää ristiriita HTTP 400 &#45;vastauksella ja `-32020`.
- Merkitse ei&#45;salainen työkalun argumentti `x-mcp-header`, ja tunnista
  määrityksessä kielletyt merkinnät&#46;
- Pidä todennus (allekirjoitus, myöntäjä, kohdeyleisö, vanheneminen) erillään
  valtuutuksesta (laajuudet), ja osoita, etteivät projisoidut otsakkeet koskaan anna käyttöoikeutta&#46;
- Palauta `403 insufficient_scope` haaste ja suorita sitten rajattu korotettu todennus, joka
  pyytää tarvittavien laajuuksien yhdisteen ja käsittelee käyttäjän kieltäytymisen&#46;
- Välitä W3C `traceparent`, `tracestate`, ja `baggage` MCP&#45;hypyn yli
  alavirran palveluntarjoajalle ja poista arkaluonteiset tiedot matkalla&#46;
- Yritä uudelleen kirjoitusoperaatiota, jonka vastaus katosi, käyttämällä uutta pyyntötunnusta ja samaa
  operaatioavainta, jotta kirjoitus tapahtuu vain kerran&#46;

## Edellytykset

Suorita ensin [OAuth&#45;suojattu MCP&#45;tervehdys](../mcp-oauth2-demo/README.md),
[MCP&#45;työkalupyyntöjen reititys](../mcp-routing/README.md), ja
[tilattomat pyynnöt ja eksplisiittiset kahvat](../../03-GettingStarted/17-stateless-core/README.md).
Esimerkki [CIMD&#45;valtuutuksesta](../../02-Security/samples/cimd-dcr-auth/README.md)
esittelee otsakkeen ja RFC 9207&#58;n tarkistukset, joihin tämä harjoitus perustuu&#46;

| Kieli | Ajoympäristö | Lukittu SDK&#45;versio | Ohjeet |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python&#45;ratkaisu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` ja `@modelcontextprotocol/client` 2.4.0 | [TypeScript&#45;ratkaisu](solution/typescript/README.md) |

Et tarvitse pilvipalvelutilausta, oikeaa identiteetintarjoajaa tai tuotantokäyttöön tarkoitettuja
tunnistetietoja&#46; Kaikki toimii `127.0.0.1` &#45;ympäristössä paikallisen myöntäjän kanssa, jonka allekirjoitusavain
on tarkoituksella julkinen, joten älä koskaan käytä sitä uudelleen&#46; Tämän oppitunnin lopussa oleva Azure API Management &#45;käytäntö
on valinnainen, testaamaton lisätehtävä&#46;

## Pyynnön kulku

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

Kummassakin ratkaisussa on samat neljä osaa&#58;

| Osa | Python | TypeScript | Toiminto |
| --- | --- | --- | --- |
| Yhdyskäytävä | `gateway.py` | `src/gateway.ts` | Vahvistaa, todentaa ja valtuuttaa pyynnön, tallentaa jäljen ja välittää täsmälleen tarkistamansa tavut&#46; |
| MCP&#45;palvelin | `server.py` | `src/server.ts` | Tarjoaa `get_forecast(region)` ja `book_slot(operation_key, region, slot)`, tarkistaa laajuudet uudelleen ja kutsuu palveluntarjoajaa&#46; |
| Isäntäasiakas | `client.py` | `src/client.ts` | Peilaa otsakkeet, korottaa tarvittaessa laajuuksia, välittää jäljityskontekstin ja yrittää kadonneita vastauksia turvallisesti uudelleen&#46; |
| Harjoituksen myöntäjä | `tokens.py` | `src/tokens.ts` | Luo ja tarkistaa HS256&#45;tunnisteita sekä suorittaa valehyväksynnän ja koodinvaihdon&#46; |

## Suorita harjoitus

Siirry hakemistoon [`solution/python`](solution/python/README.md), asenna lukittu SDK&#45;versio ja
suorita isäntäasiakas&#46; Se käynnistää palveluntarjoajan, MCP&#45;palvelimen ja yhdyskäytävän
vapaissa paikallisissa porteissa&#46;

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Odotettu tuloste&#58;

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Tuloste | Mitä se osoittaa |
| --- | --- |
| `tools/list` | Kumpaakaan työkalua ei ole suljettu pois, joten molempien `x-mcp-header` merkinnät ovat kelvollisia&#46; |
| `same_trace` | Palvelimen jäljellä on sama jäljitystunnus kuin isännällä&#46; |
| `provider hop` | Isäntä lähetti `tenant=contoso,user.email=alice@example.com`&#46; Vain sallittujen luettelossa oleva `tenant` jäsen pääsi palveluntarjoajalle&#46; |
| `step-up consent` | Tunnisteessa oli `forecast:read`&#46; `book_slot` Haaste pyysi `slots:book`, ja asiakas pyysi molempien yhdistettä&#46; |
| `book_slot` | Yhdyskäytävä pudotti ensimmäisen vastauksen varauksen vahvistamisen jälkeen&#46; Uudelleenyrityksessä käytettiin uutta pyyntötunnusta ja samaa operaatioavainta, joten tietovarasto palautti aiemmin tehdyn varauksen uuden tekemisen sijaan&#46; |

TypeScript&#45;ratkaisussa on vain testit&#46; Siirry hakemistoon
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Tarkista reititysotsakkeet runkoa vasten

Streamable HTTP &#45;asiakas lähettää nämä otsakkeet jokaisessa POST&#45;pyynnössä&#46; Yhdyskäytävä voi
lukea ne jäsentämättä JSONia, joten sen on ensin varmistettava, että ne pitävät paikkansa&#46;

| Otsake | Lähde rungossa | Pakollinen |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Jokaisessa pyynnössä |
| `Mcp-Method` | `method` | Jokaisessa pyynnössä |
| `Mcp-Name` | `params.name` | `tools/call` ja `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Metodilla, joka ei nimeä mitään, kuten `tools/list` tai `server/discover`, ei ole
`Mcp-Name`, joten yhdyskäytävä hyväksyy sen&#58;

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Aloita kelvollisesta pyynnöstä ja muuta yhtä asiaa, niin yhdyskäytävä hylkää sen
ennen kuin välittää mitään eteenpäin&#46; Nämä ovat samat kielteiset testitapaukset, jotka
[2&#46;x&#45;tietoturvaesimerkki](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
lähettää palvelimelleen&#58;

| Kelvolliseen pyyntöön tehty muutos | Tulos | Python&#45;testi |
| --- | --- | --- |
| Poista `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Lähetä `Mcp-Method: tools/list` käyttäen `tools/call` runkoa | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Lähetä `tools/call` ilman `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Lähetä `resources/read` käyttäen `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Poista `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Lähetä `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` käyttäen `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Kelvollinen `tools/list` yllä oleva pyyntö ilman `Mcp-Name`&#45;arvoa on
`test_tools_list_without_mcp_name_passes`.

Kun `resources/read`, `Mcp-Name` sisältää URI&#58;n, esimerkiksi
`Mcp-Name: forecast://regions`&#46; Arvo, jota ei voi välittää tavallisena ASCII&#45;tekstinä, käyttää
&#45; `=?base64?...?=` paikkamerkkiä, ja yhdyskäytävä purkaa sen ennen vertailua&#46;

Yhdyskäytävä suorittaa tarkistukset kiinteässä järjestyksessä, ja jokainen virhe pysäyttää
pyynnön ennen kuin mitään välitetään eteenpäin&#58;

1. Hylkää selaimesta tuleva pyyntö `Origin` (403), muu kuin JSON&#45;runko (415), tai runko, joka ylittää koon
   64 kt (413).
2. Todenna haltijatunniste (401).
3. Jäsennä yksi JSON&#45;RPC&#45;pyyntö (`-32700` tai `-32600`).
4. Hylkää toistuva reititysotsake, puuttuva `MCP-Protocol-Version`
   (`-32020`)tai versio, jota yhdyskäytävä ei tue (`-32022`).
5. Tarkista `Mcp-Method` ja `Mcp-Name` runkoa vasten (`-32020`).
6. Etsi työkalu tai metodi yhdyskäytävän käytännöstä&#46; Kaikki, mitä ei ole lueteltu, hylätään
   403 `access_denied`.
7. Tarkista jokainen `Mcp-Param-*` otsake työkalun argumentteja vasten (`-32020`).
8. Tarkista laajuudet (403 `insufficient_scope`).
9. Tallenna yhdyskäytävän jälki ja välitä vahvistetut tavut eteenpäin&#46;

Jos otsake ei vastaa runkoa, palautetaan HTTP 400 ja JSON&#45;RPC&#45;virhe,
esimerkiksi&#58;

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Peilaa ei&#45;salainen argumentti käyttämällä merkintää `Mcp-Param-Region`

Palvelin voi pyytää asiakkaita kopioimaan työkalun argumentin `Mcp-Param-{Name}`
otsakkeeseen&#46; Ennusteen alue ei ole salainen, joten Python&#45;palvelin merkitsee sen&#58;

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` palauttaa sitten tämän ominaisuuden skeeman, ja asiakas lähettää
`Mcp-Param-Region: north` jokaisen kutsun yhteydessä&#58;

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Määrityksen mukaan merkintä ei kelpaa, jos sen arvo on tyhjä, ei ole
RFC 9110&#58;n mukainen tunniste tai toistaa toisen merkinnän kirjainkoosta riippumatta&#46; Se on
myös virheellinen `number`, `object`&#45; tai `array` parametrissa tai ominaisuudessa, johon päästään
seuraamalla `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
&#45; tai `$ref`&#45;polkua&#46; Asiakkaiden on poistettava virheellisesti merkitty työkalu
työkaluluettelostaan&#46; Python&#45;SDK menee pidemmälle ja kieltäytyy rekisteröimästä työkalua&#46;

> [!IMPORTANT]
> Välityspalvelimet, kuormantasaajat ja lokit voivat nähdä otsakkeiden arvot&#46; Älä koskaan merkitse
> salasanaa, API&#45;avainta, tunnistetta tai henkilötietoja&#46; Määrityksen mukaan palvelinten
> **EI PITÄISI** tehdä näin&#46;

Yhdyskäytävä välittää myös `Mcp-Param-*` otsakkeen, jota se ei tunnista, kuten
määritys edellyttää, mutta kyseinen otsake ei koskaan muuta käytäntöpäätöstä&#46;

## Todenna ja valtuuta sitten rungon perusteella

Yhdyskäytävä suorittaa kaksi erillistä tarkistusta, ja testi kattaa kummankin virheen
erikseen&#46;

**Todennus** vastaa kysymykseen ”Kuka kutsuu?” Yhdyskäytävä tarkistaa
allekirjoituksen, `iss`, `aud`ja `exp`&#46; Toisen myöntäjän tunniste hylätään, vaikka
siinä olisi kaikki laajuudet, ja toiselle resurssille myönnetty tunniste hylätään
koska kohdeyleisön on oltava tämän yhdyskäytävän URL&#45;osoite&#46; Molemmissa tapauksissa palautetaan 401 `invalid_token`.
Pyyntö, jossa ei ole tunnistetta, saa 401&#45;vastauksen ilman virhekoodia sekä `scope` ja
`resource_metadata` , jotta asiakas tietää, mistä aloittaa&#58;

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Valtuutus** vastaa kysymykseen ”Saako tämä kutsuja tehdä sen, mitä runko pyytää?” Yhdyskäytävä
lukee työkalun nimen rungosta (varmistettuaan ensin, että otsakkeet vastaavat sitä,) ja
hakee tarvittavan laajuuden&#46; `slots:admin` merkitsee `slots:book`, koska
palvelinten on huomioitava laajuushierarkiat&#46; Puuttuva laajuus saa aikaan yhden
haasteen, jossa luetellaan kaikki operaation tarvitsemat laajuudet&#58;

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Projisoidut otsakkeet eivät koskaan anna valtuutusta&#46; Pyyntö, jonka otsakkeissa nimetään
`get_forecast` vaikka rungossa kutsutaan `book_slot` epäonnistuu otsaketarkistuksessa ennen kuin
laajuuslogiikkaa suoritetaan&#46; Kutsujan identiteetti tulee ainoastaan tunnisteen `sub`
väitteestä&#46; Yhdyskäytävä ohittaa `clientInfo` ja välittää eteenpäin vain sallittujen luettelossa olevat
otsakkeet, joten esimerkiksi otsake `X-User: admin` ei koskaan päädy palvelimelle&#46;

MCP&#45;palvelin tarkistaa saman tunnisteen uudelleen ja tarkistaa laajuudet uudestaan, joten pyynnöllä,
joka ohittaa yhdyskäytävän, ei silti voi tehdä enempää kuin sen tunniste sallii&#46; Kun
palvelin kutsuu palveluntarjoajaa, se käyttää omaa tunnistetietoaan, ei koskaan käyttäjän tunnistetta&#46;

## Korota käyttöoikeuksia, kun laajuus puuttuu

Kun isäntä saa vastauksen `403 insufficient_scope`, se&#58;

1. Lukee `scope` haasteesta&#46;
2. Pyytää aiemmin pyydettyjen laajuuksien ja haasteessa lueteltujen
   laajuuksien yhdistettä&#46; Pythonissa `union_scopes()` &#45;funktio `mcp.client.auth.utils` tekee tämän&#46;
3. Suorittaa hyväksynnän&#46; Harjoituksen myöntäjä kutsuu hyväksyntäkäsittelijää, jonka testi voi asettaa
   hyväksymään, hylkäämään tai myöntämään vain osan laajuuksista&#46;
4. Vahvistaa `iss` valtuutusvastauksessa tallennettua myöntäjää vasten
   ennen kuin lunastaa koodin (RFC 9207).
5. Yrittää alkuperäistä pyyntöä kerran uudelleen uudella tunnuksella ja uudella pyyntötunnuksella.

Asiakas sallii yhden valtuutuksen korotuksen palvelinta ja toimintoa kohden. Jos käyttäjä
kieltäytyy, asiakas nostaa `StepUpDeclined`, säilyttää olemassa olevan tunnuksensa eikä
pyydä uudelleen valtuutusta kyseistä toimintoa varten. Kutsut, jotka vanha tunnus jo
salli, toimivat edelleen. Jos myöntäjä myöntää vain osan laajuuksista, uudelleenyritys
epäonnistuu taas ja asiakas lopettaa sen sijaan, että jäisi silmukkaan.

> [!NOTE]
> Laboratorion myöntäjässä ei ole selaimeen tehtävää uudelleenohjausta, PKCE:tä, etsintää eikä asiakkaan
> rekisteröintiä. Se näyttää vain suostumus-, unioni- `iss`ja uudelleenyrityslogiikan. Käytä
> täyden [CIMD-valtuutusmallin](../../02-Security/samples/cimd-dcr-auth/README.md)
> tai oikeaa identiteetintarjoajaa koko valtuutuskoodivaihetta varten.

## Välitä jäljitys MCP-hypyn yli

Isäntä lisää W3C-jäljityskontekstin pyynnön `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Jokainen hyppy aloittaa lapsijänteen, jolla on sama jäljitystunnus ja uusi jännetunnus:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Yhdyskäytävän ja palvelimen jänteet ovat rinnakkaisia, koska yhdyskäytävä välittää
rungon muuttumattomana, joten `_meta.traceparent` viittaa edelleen isäntäjänteeseen. Jotta
yhdyskäytävä olisi palvelimen vanhempi, sen pitäisi kirjoittaa juuri validoimansa runko
uudelleen.

Palveluntarjoajalle suuntautuvassa yhteydessä palvelin lähettää jäljityksen HTTP-vakiotunnisteissa. Se
välittää `tracestate` vain silloin, kun `traceparent` on jäsennetty, ja säilyttää vain
sallittujen baggage-avainten luettelossa olevat avaimet. Se poistaa puolipisteillä erotetut jäsenominaisuudet,
koska avainten sallittujen luettelossa ei anneta lupaa näille ominaisuuksille. Näin poistetaan
`user.email` sekä erillisenä jäsenenä että ominaisuutena kohteessa `tenant`. Virheellinen
`traceparent` ei aiheuta kutsun epäonnistumista. Palvelin aloittaa uuden jäljityksen ja poistaa
`tracestate`, kuten W3C Trace Context edellyttää.

## Yritä kadonneen vastauksen pyyntö uudelleen aiheuttamatta toista sivuvaikutusta

28.7.2026 virheellinen vastausvirta kadottaa käynnissä olevan pyynnön. Käytettävissä ei ole
uudelleen `Last-Event-ID` toistamista. Asiakkaan on lähetettävä pyyntö uudelleen uudella
pyyntötunnuksella, joten sovelluksesi on tehtävä uudelleenyrityksestä turvallinen.

Testiyhdyskäytävä välittää `book_slot` kutsun, antaa varauksen vahvistua ja
palauttaa sitten tyhjän tapahtumavirran. Asiakas ei saa vastausta ja nostaa
`ResponseLost`. Sen jälkeen se lähettää samat argumentit, mukaan lukien saman
`operation_key`, uudella JSON-RPC-tunnuksella. Varaustietovarasto käyttää avaimena kutsujaa
ja toimintoavainta, joten se palauttaa ensimmäisen varauksen arvolla `replayed: true`
uuden varauksen tekemisen sijaan. Vastaava testi osoittaa, että uudella avaimella varaus tehtäisiin
kahdesti, ja toinen testi osoittaa, että saman avaimen käyttö eri argumenteilla epäonnistuu.

> [!TIP]
> Luo toimintoavain kerran kutakin käyttäjän aikomusta varten ennen ensimmäistä
> yritystä ja käytä sitä uudelleen kaikissa kyseisen aikomuksen uudelleenyrityksissä.

## Normatiiviset vaatimukset ja laboratorion käytännöt

| Sääntö | Taso | Lähde | Laboratorion näyttö |
| --- | --- | --- | --- |
| Lähetä `Mcp-Method` jokaisessa pyynnössä ja `Mcp-Name` kohteessa `tools/call`, `resources/read`, sekä `prompts/get` | PAKOLLINEN | [Vakiopyyntötunnisteet](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Reititystestit |
| Hylkää puuttuva tai yhteensopimaton reititystunniste koodilla 400 ja `-32020` | ON PAKKO | [Palvelimen validointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Reititystestit |
| Välittäjän, joka luottaa peilattuihin tunnisteisiin, pitäisi hylätä puuttuva tai vanhempi versio | PITÄISI | [Palvelimen validointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Versiotestit |
| Palvelimet voivat lisätä parametreihin merkintöjä; asiakkaat peilaavat ne ja pudottavat työkalut, joiden merkinnät ovat virheellisiä | VOI / ON PAKKO | [Työkalun parametreista tulevat mukautetut tunnisteet](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` testit |
| Älä lisää arkaluonteisiin parametreihin merkintöjä | EI PITÄISI | [Työkalut: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` on ainoa merkitty arvo |
| Validoi tunnisteiden arvot runkoa vasten; välitä tunnistamattomat `Mcp-Param-*` tunnisteet | ON PAKKO | [Palvelimen toiminta mukautettujen tunnisteiden kanssa](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` testit |
| Validoi `Origin` tunniste ja hylkää virheellinen tunniste koodilla 403 | ON PAKKO | [Tietoturva ja päätepiste](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin-testi |
| Validoi tunnuksen kohdeyleisö; palauta virheellisestä tai vanhentuneesta tunnuksesta 401 | ON PAKKO | [Tunnuksen käsittely](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Todennustestit |
| Älä välitä asiakkaan tunnusta edelleen ylävirran API:lle | EI SAA | [Tietoturvaan liittyvät näkökohdat](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Palveluntarjoajan tunnistetietotesti |
| Palauta 403, jossa on `insufficient_scope`, `scope`ja `resource_metadata`, ja listaa kaikki tarvittavat laajuudet yhdessä haasteessa | PITÄISI | [Ajonaikaiset insufficient scope -virheet](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Laajuustestit |
| Ota laajuushierarkiat huomioon | ON PAKKO | [Valtuutuksen korotusvaihe](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` testi |
| Pyydä laajuuksien unioni, yritä uudelleen enintään muutaman kerran ja seuraa yrityksiä | PITÄISI | [Valtuutuksen korotusvaihe](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Valtuutuksen korotustestit |
| Validoi läsnä oleva `iss` ennen koodin lunastamista | ON PAKKO | [Valtuutusvastauksen validointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 -testit |
| Kun läsnä, `traceparent`, `tracestate`ja `baggage` noudattavat W3C-muotoja | ON PAKKO | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Jäljitystestit |
| Lähetä epäonnistuneesta virrasta pyyntö uudelleen uudella pyyntötunnuksella | ON PAKKO | [Muutoslokin kohta 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Kadonneen vastauksen testit |
| Kiellä tuntemattomat työkalut, salli edelleen välitettävät tunnisteet, suodata baggage ja käytä toimintoavainta | Käytäntö | Tämä laboratorio | Kaikki testiryhmät |

## Yhdistä tarkistukset Azure API Managementiin (valinnainen)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) hahmottelee samat tarkistukset Azuren API
Management-käytäntönä, noudattaen ohjeita
[Määritä APIM-raja](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Se käyttää `validate-jwt` todennukseen, jäsentää rungon käyttäen
`preserveContent: true`, vertaa `Mcp-Method`, `Mcp-Name`ja
`Mcp-Param-Region` runkoon, tarkistaa validoidun tunnuksen laajuudet ja
välittää pyynnön käyttäen `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` on testaamaton valinnainen osuus. Sitä ei otettu käyttöön eikä suoritettu. Testaa
> sitä muussa kuin tuotantokäytössä olevassa API Management -instanssissa ennen kuin luotat siihen. Viitekäyttäytymisen määrittävät
> Python- ja TypeScript-testit.

## SDK-eroja, jotka huomaat

- **Virheelliset merkinnät:** Python nostaa virheen `InvalidSignature` työkalun rekisteröinnin yhteydessä. TypeScript 2.4.0 kirjaa varoituksen ja rekisteröi työkalun silti, joten
  TypeScript-testi tarkistaa yhdyskäytävän oman merkintöjen tarkistimen.
  TypeScript-testi tarkistaa yhdyskäytävän oman merkintöjen tarkistimen.
- **Reititystarkistukset:** Pythonin `classify_inbound_request()` tarkistaa `Mcp-Name`.
  TypeScript-SDK pitää läsnäolo- ja nim tarkistuksensa sisäisinä, joten
  `src/gateway.ts` suorittaa ne itse.
- **Puuttuvan tunnuksen haaste:** Molemmat laboratorion yhdyskäytävät eivät lähetä virhekoodia, kun
  tunnus puuttuu, kuten RFC 6750:n kohdassa 3.1 suositellaan. TypeScript-SDK:n oma
  toiminto `requireBearerAuth` lisää `invalid_token`.
- **Topologia:** Python suorittaa yhdyskäytävän, palvelimen ja palveluntarjoajan kolmena
  loopback-kuuntelijana. TypeScript suorittaa loopback-osoitteessa vain yhdyskäytävän ja kutsuu
  palvelinta ja palveluntarjoajaa prosessin sisällä.

## Varmista toiminta

Pythonissa on 44 testiä tiedostossa `test_gateway.py`, ja TypeScriptissä on 27 testiä tiedostossa
`test/gateway.test.ts`. Ne toimivat offline-tilassa ja käyttävät väliaikaisia loopback-portteja.

| Kriteeri | Python-testi | TypeScript-testi |
| --- | --- | --- |
| Kelvollinen pyyntö ilman `Mcp-Name` onnistuu | `test_tools_list_without_mcp_name_passes` | "tools/list ilman Mcp-Namea onnistuu" |
| `Mcp-Name` on URI kohteessa `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Ei toteutettu |
| Puuttuva tai yhteensopimaton `Mcp-Method` saa 400-virheen ja `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "puuttuva Mcp-Method hylätään koodilla 400 ja -32020", "Mcp-Method, joka ei vastaa runkoa, hylätään" |
| Puuttuva tai yhteensopimaton `Mcp-Name` hylätään eikä välitetä eteenpäin | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name, joka ei vastaa runkoa, hylätään eikä välitetä eteenpäin", "tools/-kutsu ilman Mcp-Namea hylätään eikä välitetä eteenpäin" |
| Protokollaversio tarkistetaan | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "puuttuva protokollaversio antaa virheen -32020 ja vanhempi versio -32022" |
| Toistuvat tunnisteet, `Origin`ja GET hylätään | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "toistuva reititystunniste hylätään" |
| Kelvollinen `Mcp-Param-Region` merkintä peilataan ja validoidaan | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "lueteltu skeema sisältää x-mcp-header-merkinnän ja SDK-asiakas peilaa sen" |
| Virheellinen merkintä hylätään | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "kelvolliset ja virheelliset x-mcp-header-merkinnät" |
| Tunnisteen/ristiriita rungon kanssa tai puuttuva `Mcp-Param` tunniste hylätään | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "Region-tunniste, joka ei vastaa runkoa, hylätään eikä välitetä eteenpäin", "puuttuva Region-tunniste hylätään" |
| Tunnistamaton `Mcp-Param` tunniste välitetään eteenpäin eikä anna mitään oikeuksia | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Ei toteutettu |
| Todennus: puuttuva tunnus, myöntäjä, kohdeyleisö, vanheneminen, allekirjoitus | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "puuttuvasta tunnuksesta saadaan 401 ja resurssin metatiedot ilman virhekoodia", "väärän myöntäjän tunnuksesta saadaan 401, vaikka kaikki laajuudet olisivat mukana", "toiselle resurssille tarkoitettu tunnus saa 401-virheen", "vanhentunut tunnus saa 401-virheen" |
| Valtuutus: laajuudet pidetään erillään myöntäjästä | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "puuttuvasta laajuudesta saadaan 403-virhe insufficient_scope ja pyydettävä laajuus" |
| Johdetut tunnisteet ja `clientInfo` eivät anna valtuutusta | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "johdetut tunnisteet eivät anna valtuutusta: tunnisteet nimeävät sallitun työkalun, mutta runko toisen", "identiteetti määräytyy tunnuksesta, ei clientInfo-arvosta tai tunnisteesta" |
| Palvelin tarkistaa laajuudet uudelleen | `test_server_rechecks_scope_when_gateway_bypassed` | "palvelin tarkistaa laajuudet uudelleen, kun yhdyskäytävä ohitetaan" |
| Valtuutuksen korotus: haaste, suostumus, unioni, yksi uudelleenyritys | `test_step_up_challenge_consent_union_and_single_retry` | "haaste, suostumus, laajuuksien unioni ja yksi uudelleenyritys" |
| Valtuutuksen korotuksesta kieltäytyminen säilyttää nykyisen käyttöoikeuden eikä johda silmukkaan | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "kieltäytyminen säilyttää nykyisen käyttöoikeuden eikä johda silmukkaan" |
| Valtuutuksen korotuksen uudelleenyrityksiä on rajallinen määrä | `test_step_up_bounded_when_issuer_grants_subset` | "uudelleenyritysten määrää rajoitetaan, kun myöntäjä myöntää vain osajoukon" |
| RFC 9207 `iss` tarkistetaan ennen koodin vaihtoa tunnukseen | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: väärä tai puuttuva iss keskeyttää toiminnan ennen tunnuksen vaihtoa" |
| Sama jäljitystunnus ja oikeat vanhempi-linkit palveluntarjoajalle | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "sama jäljitystunnus, uudet jännetunnukset, tracestate säilytetään, arkaluonteinen baggage poistetaan" |
| `tracestate` säilytetään, arkaluonteinen baggage poistetaan, käyttäjän tunnusta ei välitetä eteenpäin | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "sama jäljitystunnus, uudet jännetunnukset, tracestate säilytetään, arkaluonteinen baggage poistetaan" |
| Virheellinen `traceparent` aloittaa uuden jäljityksen | `test_malformed_traceparent_starts_new_trace_not_rejected` | "virheellinen traceparent aloittaa uuden jäljityksen sen sijaan, että kutsu epäonnistuisi" |
| Kadonnut vastaus: uusi tunnus, sama avain, yksi sivuvaikutus, ei `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "uusi pyyntötunnus, sama toimintoavain, yksi varaus" |
| Kadonnut vastaus ilman jäljellä olevia uudelleenyrityksiä aiheuttaa `ResponseLost` | `test_fresh_key_retry_would_double_book` | "Kun vastaus katoaa eikä uudelleenyrityksiä ole jäljellä, tuloksena on ResponseLost" |
| Uusi avain tekee varauksen kahdesti, ja uudelleenkäytetty avain uusilla argumenteilla epäonnistuu | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Ei siirretty |
| Dokumentoitu demotuloste täsmää | `test_documented_demo_output` | Ei sovellu |

## Mitä tässä laboratoriossa ei käsitellä

- Todellinen identiteetintarjoaja, selaimen uudelleenohjaukset, PKCE, valtuutuspalvelimen
  löytäminen, asiakasrekisteröinti ja päivitystunnisteet.
- OpenTelemetry SDK ja viejä. Laboratorio tallentaa jäljet muistiin, jotta testit
  voivat tarkistaa ne.
- Vastausten välimuistitus yhdyskäytävässä. Tarkista kunkin tuloksen `cacheScope` ennen kuin
  jaettu välityspalvelin tallentaa sen välimuistiin.
- Tasks-laajennus, nopeusrajoitus ja tuotantoympäristön avainten hallinta.

## Lähteiden alkuperätiedot

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, ja
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (hylkää virheellisen `x-mcp-header` rekisteröinnin yhteydessä) ja
  `src/mcp/client/auth/utils.py` (`union_scopes` ja
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) ja
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Laboratorion käytännöt noudattavat `02-Security/samples/cimd-dcr-auth` tässä
  tietovarastossa, muuttamatta sitä.
- [Streamable HTTP -kuljetus](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Valtuutus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  ja [28.7.2026:n muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), ja
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Palaa takaisin [Edistyneiden aiheiden oppitunnit](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->