# Monikierroksinen edestakainen tiedonsiirto .NETin kanssa

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opettele `InputRequiredException`, aikarajallista suojattua tilaa sekä SDK:n
elicitation-käsittelijää, joka pyytää käyttäjältä todellista päätöstä. Lue
[identiteetti- ja uudelleentoistorajoista](../../README.md#protect-continuation-state).

## Edellytykset ja käyttöönotto

Käytä .NET SDK:n versiota 10.0.404 ja Pythonin versiota 3.13.17 vakiokirjaston testiajon suorittamiseen.
Tässä hakemistossa:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ja `ModelContextProtocol.AspNetCore` on kiinnitetty versioon
2.4.1, kohteena `net10.0`. SDK:n tuen vähimmäisversio on 2.0.0; tässä esimerkissä käytetään
uudempaa repositorion kohdeversiota. Käännöksessä varoitukset käsitellään virheinä.

## Suorita

```powershell
dotnet run --no-build -- --client
```

Odota `input_required: original request has ended`. Kirjoita `brief` kun
kehotettaessa ja odota sitten `complete: brief note about MCP`. Toista käyttäen `decline`
tai `cancel`; huomautusta ei odoteta. SDK palauttaa tilan ja yrittää uudelleen vasta, kun
käsittelijä palauttaa käyttäjän päätöksen.

HTTP:tä varten pidä tämä palvelin käynnissä:

```powershell
dotnet run --no-build -- --http
```

Toisessa päätteessä:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Vuorovaikutus on sama. Pysäytä palvelin painamalla Ctrl+C.

## Varmista

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Odota, että viisi testiä läpäisee ja `preview_note` Testit käynnistävät ja pysäyttävät
omat palvelimensa. Inspector tarkistaa löytämisen; SDK-asiakkaan testit kattavat
koko edestakaisen toiminnan. Katso [API-lähteet ja näyttöaineisto](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->