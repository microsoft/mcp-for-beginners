# Go- ja Ruby-viitemuistiinpanot

> Tämä oppitunti käsittelee versiota [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nämä ovat viitemuistiinpanoja, eivät kokonainen oppimispolku. Kurssilla ei ole Go- tai Ruby-
ratkaisua, joten täällä ei ole mitään suoritettavaa yhteistä litteraattia vasten. Jokainen
muistiinpano vastaa yhteen kysymykseen, jonka siirtymää suunnitteleva tiimi yleensä esittää, ja sisältää linkin
julkaisuun, jossa asiaan vastataan.

> [!NOTE]
> **VARMENTAMATON:** Go:ta eikä Rubyä asennettu tai ajettu tässä harjoituksessa. Jokainen
> alla oleva väite on lainattu tai mukaillen esitetty linkitetystä lähdekoodista ja julkaisun
> tiedoista.

## Go 1.9.0: tilallinen HTTP neuvottelee huomaamatta alemman version

Go SDK 1.9.0 on korjauksiin ja vakauden parantamiseen keskittyvä julkaisu. Sen
[julkaisutiedoissa](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
sanotaan, että ”se ei lisää uutta protokollaversiota: `2026-07-28` on edelleen uusin versio,
jota SDK käyttää neuvottelussa”. Tuki versiolle 2026-07-28 tuli versiossa
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
1.7.0, ja kyseisessä julkaisussa nimetään tarkistettava asetus:

> Streamable HTTP -kuljetus hyväksyy pyynnöt protokollaversiolla
> `2026-07-28` vain silloin, kun `StreamableHTTPOptions.Stateless = true`. Jos haluat
> ottaa uuden protokollan käyttöön HTTP:n kautta, määritä `Stateless = true`; jos haluat
> säilyttää tilalliset istunnot, asiakkaasi neuvottelevat alemman version käyttöön: `2025-11-25`.

Kenttä `Stateless bool` asetetaan arvoon `StreamableHTTPOptions`
([`mcp/streamable.go` rivit 146–163 versiossa v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Kommentissa tämä yhdistetään istunnottomaan MCP:hen
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). Tilattomassa
tilassa käsittelijä hyväksyy vain `POST`, ja `GET` sekä `DELETE` saavat arvon
`405 Method Not Allowed` (rivit 157 ja 414–423).

**Miksi tällä on merkitystä tässä harjoituksessa.** Tilallinen Go-palvelin ei hylkää nykyaikaista
asiakasta. Se vastaa, ja asiakas päätyy käyttämään versiota 2025-11-25. Python SDK 2.3.0:ssa on jopa
kommentti tästä tilanteesta: palvelin vastaa `server/discover` mutta
ei ilmoita mitään uudempaa versiota (”go-sdk:n tilallinen Streamable-oletusasetus tekee
näin”) ja saa aikaan `initialize` varaversion käyttöönoton (`mcp/client/_probe.py` rivit 104–111). Tämä on
hiljainen version alennus, jonka tämän harjoituksen tarkistus havaitsee. Jos `require_modern()` siirrät Go HTTP -palvelimen, määritä
ja tarkista jäljitys, älä pelkkää `Stateless = true` käännöstä.
Tarkista siis myös ohjelman toiminta.

## Ruby 1.13.0: tilausväylä useille prosesseille

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
lisää liitettävän tilausväylän
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Sen
ratkaisema ongelma liittyy skaalautumiseen: `subscriptions/listen` virta sijaitsee
sen hyväksyneessä prosessissa, joten toisen työntekijän tai replikan julkaisema muutos ei koskaan
saavuttanut sitä. PR kuvaa tätä ”viimeiseksi jäljellä olevaksi osaksi
prosessien välisestä tilasta nykyaikaisessa elinkaaressa”.

- Välitä väylä Streamable HTTP -kuljetukselle avainsanalla `subscription_bus:`
  avainsana
  ([`streamable_http_transport.rb` rivi 262 versiossa v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Sen on toteutettava `publish` ja `subscribe`, tai kuljetus nostaa poikkeuksen
  `ArgumentError` (rivit 380–382).
- Oletusarvo `MCP::Server::SubscriptionBus` on prosessin sisäinen
  ([`subscription_bus.rb` rivit 30–50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Tilausoppaassa [tilausopas](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  hahmotellaan Redis-pohjainen väylä. SDK:n mukana ei toimiteta välittäjäsovitinta.

**Vertailu Pythoniin.** Tilausoppitunti
[tilausoppitunti](../../19-subscriptions/README.md) käyttää Pythonin
`InMemorySubscriptionBus` ja huomauttaa, että kuormantasaajan takana olevat replikaat tarvitsevat
yhteiseen julkaisu-tilauspalveluun perustuvan `SubscriptionBus` . Ruby PR:n mukaan se tuo käyttöön saman rajapintakohdan kuin Pythonin
ja TypeScriptin `SubscriptionBus` . Suunnittelukysymys on sama kaikissa kolmessa: mikä
`ServerEventBus`prosessi pitää virtaa hallussaan, ja miten muualla tehty muutos saavuttaa sen?
Prosessien välinen tila on siis keskeinen kysymys.

## Tasoihin ei liity lupauksia ominaisuuksista

SDK-luettelossa [SDK-luettelo](https://modelcontextprotocol.io/docs/sdk)Go ja Ruby ovat
molemmat tasolla 1. SDK- [SDK-tasojen sivulla](https://modelcontextprotocol.io/community/sdk-tiers)
sanotaan, että protokollalaajennuksia, kuten Tasks, ”ei vaadita millään tasolla”. Tarkista
jokaisen julkaisun tiedoista, sisältyykö siihen tarvitsemasi ominaisuus.

Palaa takaisin [oppitunnin yleiskatsaukseen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->