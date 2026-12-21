# .NET-palvelin, ensimmäinen osa

Tämä oppitunti käyttää [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) sekä virallista C# SDK:ta 2.4.1.

Käynnistä paikallinen .NET-palvelin, joka tarjoaa yhteenlaskutyökalun.

## Mitä opit

Käynnistä palvelin stdio-yhteyden kautta ja tarkastele sen työkalua.

## Edellytykset

Käytä [.NET 10 SDK:ta 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime-versiota 10.0.15). Asenna Inspector 2.18.0:aa varten [Node.js 26.14.0 LTS](https://nodejs.org/).
Suorita alla olevat komennot tästä hakemistosta.
Tutustu [ensimmäisen palvelimen oppituntiin](../../README.md).

SDK huolehtii `server/discover`, pyyntökohtaisista versio- ja ominaisuustiedoista sekä `resultType` kentistä. Automaattinen testi lukitsee protokollaversion, jotta se ei voi huomaamatta siirtyä käyttämään vanhempaa kättelyä.

## -1- Asenna riippuvuudet

```bash
dotnet restore
```

## -2- Suorita esimerkki

```bash
dotnet run
```

Palvelin käyttää stdio-siirtotapaa: se odottaa asiakasta stdin-syötteessä ja kirjoittaa lokiviestinsä stderr-virtaan. Lopeta se painamalla `Ctrl+C` sen pysäyttämiseksi.

## -3- Testaa esimerkki

Inspector käynnistää oman palvelinkopionsa, joten vaiheessa 2 käynnissä ollutta palvelinta ei tarvitse jättää päälle. Suorita seuraava komento:

Luo ensin koontiversio ja käynnistä sitten käännetty palvelin, jotta pakettien palautus tai koontituloste ei häiritse protokollaa:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Tämän pitäisi käynnistää verkkopalvelin, jossa on visuaalinen käyttöliittymä esimerkin testaamiseen.

Kun palvelin on yhdistetty, kokeile työkalujen luettelointia ja suorita `add`, anna argumenteiksi 2 ja 4, niin tuloksessa pitäisi näkyä `Sum 6` tuloksessa.

### Testaaminen CLI-tilassa

Voit käynnistää sen suoraan CLI-tilassa suorittamalla seuraavan komennon:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Luettelossa pitäisi olla `add` ja sen kokonaislukumuotoiset argumentit `a` sekä `b`. Täydelliset
vastaukset sisältävät protokollakenttiä, kuten `resultType`, `ttlMs`ja
`cacheScope`. Palvelimen lokit voivat näkyä myös stderr-virrassa.

> [!NOTE]
> C# metodia kutsutaan `Add`, mutta MCP C# SDK julkaisee työkalujen nimet muodossa snake_case, joten työkalun nimi on `add`.

Kutsu työkalua kirjoittamalla:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Työkalun tuloksen pitäisi sisältää `Sum 3`.

> [!TIP]
> Lue lisää aiheesta [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automaattinen protokollatesti

Jos olet kloonannut koko repositorion, noudata ohjeita [.NET-testien ohjeet](../../../tests/dotnet/README.md). Niissä käännetään tämä palvelin ja tarkistetaan työkalujen löytyminen ja luettelointi, `add`sekä virheellisen protokollaversion hylkääminen.

Jos npm-rekisterisi ei sisällä lukittua Inspector-julkaisua, linkitetyissä
testausohjeissa kerrotaan, miten se käännetään lähdekoodista. Säilytä
`--protocol-era modern` välttääksesi CLI:n vanhan oletusarvon käytön.

## Vianmääritys

Jos Inspector ei pysty käynnistämään palvelinta, tarkista, että `dotnet build` on suoritettu ja
käännetty DLL-tiedosto on yllä ilmoitetussa polussa.

## Testaa ymmärrystäsi

Miksi koontiversio kannattaa tehdä ennen Inspectorin käynnistämistä? Käännetyn palvelimen käynnistäminen estää
koontitulosteen päätymisen stdio-protokollavirtaan.

## Yhteenveto

Inspector käynnistää palvelimen ja kutsuu sen yhteenlaskutyökalua stdio-yhteyden kautta.

## Mitä seuraavaksi

Jatka oppimalla [ensimmäinen asiakasohjelmasi](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->