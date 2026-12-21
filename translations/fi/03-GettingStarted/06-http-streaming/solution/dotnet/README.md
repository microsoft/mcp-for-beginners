# .NET Streamable HTTP -palvelin

Tässä oppitunnissa käytetään määritystä [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) sekä virallista C# SDK-versiota 2.4.1.

Suorita paikallinen laskinpalvelin Streamable HTTP:n kautta.

## Mitä opit

Tutustu HTTP-palvelimen yhteenlaskutyökaluun ja kutsu sitä.

## Edellytykset

Käytä versiota [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime-versiota 10.0.15) sekä [Node.js 26.14.0 LTS](https://nodejs.org/) (Inspector-versiota 2.18.0 varten).
Suorita alla olevat komennot tästä hakemistosta.
Tutustu [Streamable HTTP -oppituntiin](../../README.md).

SDK palvelee tilattomia pyyntöjä käyttäen `server/discover`, pyyntökohtaisia versio- ja ominaisuusmetatietoja sekä `resultType` kenttiä. Nykyiset HTTP-asiakkaat lähettävät `Mcp-Method` ja työkalukutsujen yhteydessä `Mcp-Name`, joten alustusvaiheen kättelyä tai protokollaistuntoa ei ole.

## -1- Asenna riippuvuudet

```bash
dotnet restore
```

## -2- Suorita esimerkki

```bash
dotnet run
```

Palvelin kuuntelee oletusarvoisesti osoitteessa `127.0.0.1:3001` ja tarjoaa MCP:tä Streamable
HTTP:n kautta osoitteessa `/mcp`. Oletusarvoinen Host-sallittujen luettelo sallii vain loopback-nimet ja
osoitteet. Pyynnöt, joissa ei ole `Origin` otsaketta, hyväksytään; annetun
`Origin` on vastattava täsmälleen pyynnön skeemaa ja auktoriteettia. Tässä paikallisessa
demossa ei ole todennusta. Lisää HTTPS ja valtuutus sekä määritä
`AllowedHosts` käyttöönoton isäntänimi ennen palvelun avaamista etäkäyttöön.

## -3- Testaa esimerkkiä

Avaa erillinen pääte ennen alla olevan suorittamista ((varmista, että palvelin on edelleen käynnissä).).

Kun palvelin on käynnissä yhdessä päätteessä, avaa toinen pääte ja suorita seuraava komento:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Tämän pitäisi käynnistää verkkopalvelin, jossa on visuaalinen käyttöliittymä esimerkin testaamista varten.

> Valitse **Streamable HTTP** siirtotyypiksi ja aseta URL-osoitteeksi `http://127.0.0.1:3001/mcp`.

Kun palvelin on yhdistetty: 

- kokeile työkalujen luettelointia ja suorita `add_numbers`, jonka argumentit ovat 2 ja 4; tuloksen pitäisi olla 6.

> [!NOTE]
> C# metodia kutsutaan `AddNumbers`; MCP:n C# SDK julkaisee sen muodossa snake_case snake_case `add_numbers`.

### Testaaminen CLI-tilassa

Voit käynnistää sen suoraan CLI-tilassa suorittamalla seuraavan komennon:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Luettelossa pitäisi olla `add_numbers` kokonaislukusyötteillä `a` ja `b`. Täydelliset
vastaukset sisältävät myös `resultType`, `ttlMs`, sekä `cacheScope`.

Kutsu työkalua kirjoittamalla:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Työkalun tuloksen pitäisi sisältää `3`.

> [!TIP]
> Lue lisää aiheesta [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automaattinen protokollatesti

Tee täydellinen klooni tietovarastosta ja noudata [.NET-testiohjeita](../../../tests/dotnet/README.md). Testikokonaisuus tarkistaa työkalujen löytämisen ja luetteloinnin, `add_numbers`tukemattomien versioiden virheet, HTTP-metatieto-otsakkeet, protokollaistuntojen puuttumisen sekä epäluotettavien alkuperien, luetteloon kuulumattomien isäntien ja itsenäisten GET-virtojen hylkäämisen.

Jos npm-rekisterissäsi ei ole kiinnitettyä Inspector-julkaisua, linkitetyissä
testiohjeissa kerrotaan, miten se rakennetaan lähdekoodista. Säilytä
`--protocol-era modern` CLI:n vanhan oletusarvon välttämiseksi.

## Vianmääritys

Jos Inspector ei saa yhteyttä, tarkista, että palvelin on käynnissä portissa 3001 ja
että valitsit Streamable HTTP:n ja yllä näkyvän päätepisteen.

## Testaa ymmärrystäsi

Todentaako tämä loopback-demo käyttäjät? Ei. Lisää asianmukainen valtuutus
ja käyttöönottorajoitukset, ennen kuin asetat sen etäkäyttöön.

## Yhteenveto

Paikallinen palvelin käsittelee laskimen työkalukutsuja Streamable HTTP:n kautta.

## Seuraavaksi

Jatka aiheeseen [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->