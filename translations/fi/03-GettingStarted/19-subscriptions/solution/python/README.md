# Tilaukset Pythonissa

Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kuuntele taulun muutoksia, hae tiedot uudelleen jokaisen tapahtuman yhteydessä ja palaudu, kun palvelin
sulkee virran. Lue [oppitunnin yleiskatsaus](../../README.md) ensin.

## Edellytykset ja käyttöönotto

Käytä Python 3.13.17:ää. Tässä hakemistossa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS:ssä/Linuxissa aktivoi komennolla `source .venv/bin/activate` sen sijaan.
Ainoa kiinnitetty versio on MCP SDK 2.3.0.

## Suorita

```powershell
python -W error client.py
```

Asiakas käynnistyy `server.py` stdio-yhteyden kautta, käy läpi yhden tilauksen
elinkaaren ja tulostaa JSON-raportin. Vertaa sitä
[odotettuun tulosteeseen](../../README.md#run-the-lab).

## Varmista

```powershell
python -W error -m unittest -v test_subscriptions
```

Odotuksena on 14 läpäistyä testiä. Useimmat muodostavat yhteyden suoraan prosessin sisällä olevaan palvelimeen.
Sen sijaan siirtokatkostesti suorittaa SDK:n JSON-RPC-dispatcherin muistivirtojen
kautta, sulkee palvelimen tulosteen ilman valmistumistulosta ja avaa
uuden yhteyden. Se tarkistaa `SubscriptionLost`, kuuntelun uudelleen käynnistämisen, tuoreen tilannekuvan
väliin jääneen muutoksen jälkeen, tapahtumien toistamattomuuden sekä uusien tapahtumien toimituksen.
Uudelleenyritystestit ohjaavat palvelimen `recording_relay` moduulista
`wire_recorder.py`, pudottavat ensimmäisen `add_task` vastauksen ja yrittävät uudelleen sekä ilman että käyttäen
yhtä `operation_key`. Dokumentoidun asiakkaan testi suorittaa stdio-asiakkaan
aliprosessina käyttäen `--record`, minkä jälkeen se tarkistaa tallennetun jäljen.

## Tallenna johtojälki

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Voit tallentaa minkä tahansa kielen stdio-palvelimen asettamalla tallentimen sen
komennon eteen: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Katso [Erota kuunteluvirta kutsuvirrasta](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->