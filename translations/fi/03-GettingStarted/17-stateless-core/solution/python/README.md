# Tilaton ydin Pythonilla

Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opi löytämään palveluita, käyttämään kutsukohtaisia metatietoja ja eksplisiittisiä kahvoja sekä hoitamaan replikoiden välinen
valtuutus. Lue [oppitunti ja paikalliseen käyttöön rajattua identiteettiä koskeva varoitus](../../README.md)
ennen HTTP-tilan suorittamista.

## Edellytykset ja käyttöönotto

Käytä Python 3.13.17:ää. Luo ja aktivoi tässä hakemistossa virtuaaliympäristö,
ja asenna sitten täsmälleen nämä versiot:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linuxissa aktivoi komennolla `source .venv/bin/activate` sen sijaan.
Versiot ovat MCP SDK 2.3.0, Uvicorn 0.54.0 ja httpx2 2.17.0.
SDK:n tuen vähimmäisversio on 2.0.0; tämän repositorion tavoiteversio on 2.3.0.

## Suorita

```powershell
python -W error client.py
```

Odotuksena on, että seuraavat löytyvät: `2026-07-28`, että tarkoituksella tukematon
versio (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, sekä
`Documents: guide`. Molemmat STDIO-kutsut ilmoittavat replikan `stdio`.

Pidä HTTP:tä varten tämä palvelin käynnissä:

```powershell
python -W error server.py --http
```

Suorita toisessa päätelaitteessa samassa ympäristössä:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Odotuksena ovat eri replikat luonnille ja jatkamiselle sekä `Documents: guide`.
Pysäytä palvelin painamalla Ctrl+C.

Yhdyskäytävä välittää vastauspalat heti, myös tilauksen
kuittaukset. Vain `subscriptions/listen` kutsuissa ei ole lukuajan aikakatkaisua; tavallisissa
kutsuissa käytetään edelleen viiden sekunnin aikakatkaisua ylävirran pyyntöihin. Se sulkee ylävirran vastauksen,
kun alavirran tietovirta päättyy. Katso [oppitunnista 3.19](../../../19-subscriptions/README.md)
muutostapahtumista ja uudelleenkuuntelusta; tämän esimerkin luettelo ei muutu.
Palvelimen eksplisiittinen versio antaa suositellut vastausidentiteetin
metatiedot. Identiteetti ei koskaan korvaa opetuskäyttöön tarkoitettua tunnistetietoa.

## Varmista

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Odotuksena on viisi läpäistyä testiä ja kaksi lueteltua työkalua. Testit käynnistävät ja pysäyttävät omat
palvelimensa. API:n alkuperää ja näyttöön liittyviä rajoituksia käsitellään [oppitunnissa](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->