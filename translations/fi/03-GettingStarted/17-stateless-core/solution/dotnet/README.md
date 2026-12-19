# Tilaton ydin .NETillä

Tämä oppitunti kohdistuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opi todellinen etsintä, pyyntökohtaiset metatiedot, eksplisiittiset kahvat ja replikoiden välinen
valtuutus. Lue [oppitunti ja varoitus vain paikalliseen käyttöön tarkoitetusta identiteetistä](../../README.md)
ennen HTTP-tilan suorittamista.

## Edellytykset ja käyttöönotto

Käytä .NET SDK:n versiota 10.0.404 ja Pythonin versiota 3.13.17 vakiokirjaston testisuorittimelle.
Tässä hakemistossa:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ja `ModelContextProtocol.AspNetCore` on lukittu versioon
2.4.1, jonka kohteena on `net10.0`. SDK:n tuen vähimmäisversio on 2.0.0; tässä esimerkissä käytetään
uudempaa repositorion kohdeversiota. Käännöksessä varoituksia käsitellään virheinä.

## Suorita

```powershell
dotnet run --no-build -- --client
```

Odotettavissa on `Discovered 2026-07-28`, molempien työkalujen nimet ja tulos, joka sisältää `guide`.
Asiakas lukitsee määritysrevision ja suorittaa todellisen etsinnän ilman vanhaa varavaihtoehtoa.

Jos käytät HTTP:tä, pidä tämä palvelin käynnissä:

```powershell
dotnet run --no-build -- --http
```

Avaa toinen pääte:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Odotettavissa on JSON-tulos, joka sisältää `guide`. Testit varmistavat, että luonti ja
jatko käyttävät eri replikoita. Pysäytä palvelin painamalla Ctrl+C.

## Varmista

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Odotettavissa on viisi läpäistyä testiä ja kaksi lueteltua työkalua. Testit käynnistävät ja pysäyttävät omat
palvelimensa. API:n alkuperätiedot ja näyttöön liittyvät rajoitukset ovat [oppitunnissa](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->