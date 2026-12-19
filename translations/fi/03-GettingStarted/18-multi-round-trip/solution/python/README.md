# Usean edestakaisen kierroksen syöte Pythonissa

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opi palauttamaan `input_required`, suojaamaan tilaa, pyytämään käyttäjän päätöstä ja
yrittämään uudelleen täsmällisen tilan kaiun avulla. Lue
[oppitunnin identiteetistä ja toistorajoista](../../README.md#protect-continuation-state).

## Edellytykset ja käyttöönotto

Käytä Python 3.13.17 -versiota. Tässä hakemistossa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSissa//Linuxissa aktivoi komennolla `source .venv/bin/activate` sen sijaan.
Kiinnitetyt versiot ovat MCP SDK 2.3.0, Uvicorn 0.54.0 ja httpx2 2.17.0.
SDK:n tuen vähimmäisversio on 2.0.0; tässä esimerkissä käytetään uudempaa repositorion kohdeversiota.

## Suorita

```powershell
python -W error client.py
```

Odota `input_required: original request has ended`. Kirjoita `brief` kun
sinua kehotetaan, ja odota sitten `complete: brief note about MCP`. Toista komennolla `decline`
tai `cancel`; huomautusta ei pitäisi tulla. Asiakas ei koskaan anna suostumusta automaattisesti.

HTTP:tä varten pidä tämä palvelin käynnissä:

```powershell
python -W error server.py --http
```

Avaa toisessa päätteessä samaa ympäristöä käyttäen:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Vuorovaikutus on sama. Pysäytä palvelin painamalla Ctrl+C.

## Suorita URL-tilan harjoitus

`url_server.py` tarjoaa `demo_forecast`, joka kerää keksityn API-avaimen
omalla loopback-sivullaan. `url_client.py` näyttää tarkan URL-osoitteen ja kysyy ennen kuin se
avaa selaimen, ei koskaan hae URL-osoitetta itse ja yrittää alkuperäistä kutsua uudelleen
tuloksen saamiseksi. Lue
[oppitunnin opas](../../README.md#ask-in-the-browser-without-exposing-credentials)
ensin.

```powershell
python -W error url_client.py
```

Kirjoita `open`, kirjaudu sivulle tunnuksella `local-process`, syötä esimerkiksi avain
`demo-key-12345`, ja paina sitten Enter-näppäintä päätteessä. Odota
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Kirjoita `decline` sen sijaan nähdäksesi
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Lisää `--no-browser` tulostaaksesi URL-osoitteen selaimen avaamisen sijaan.

HTTP:tä varten pidä `python -W error url_server.py --http` käynnissä ja suorita sitten:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Kirjaudu sivulle tunnuksella `local-alice`, joka on tämän asiakkaan lähettämä identiteetti.

Molemmat asiakkaat hylkäävät `resultType` sellaisen, jota ne eivät tunnista, sen sijaan että käsittelisivät sitä
valmiina; katso
[Tarkista resultType ennen toimimista](../../README.md#check-resulttype-before-you-act).

## Varmista

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Odota viittä läpäisevää protokollatestiä, `Ran 27 tests` mukaan lukien `OK` URL-tilan
ja `resultType` testit sekä `preview_note` työkalu. Testit käynnistävät ja pysäyttävät
omat palvelimensa ja odottavat jokaisen HTTP-palvelimen vastausta ennen testien käynnistämistä.
Inspector tarkistaa löydettävyyden; SDK-asiakastestit käyvät läpi koko edestakaisen kierroksen.
Katso [API-lähdekoodit ja näyttöaineisto](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->