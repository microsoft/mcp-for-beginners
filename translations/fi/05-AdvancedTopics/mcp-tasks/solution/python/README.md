# Tehtävät Pythonissa

Tämä oppitunti noudattaa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ota käyttöön `io.modelcontextprotocol/tasks` laajennus, tallenna tehtävän tunniste,
käynnistä palvelin uudelleen ja pollaa samaa tunnistetta, kunnes saat tuloksen. Lue ensin
[oppitunnin yleiskatsaus](../../README.md) ensin.

## Esivaatimukset ja määritys

Käytä Python 3.13.17:ää. Tässä hakemistossa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS:ssä/Linuxissa aktivoi komennolla `source .venv/bin/activate` sen sijaan.
Ainoa kiinnitetty riippuvuus on MCP SDK 2.3.0. SQLite sisältyy Pythoniin.

## Tiedostot

| Tiedosto | Kuvaus |
| --- | --- |
| `server.py` | Raporttipalvelin. `TasksExtension` tarjoaa Tasks-wire-sopimuksen ja tallentaa tehtävät SQLiteen. |
| `client.py` | Tasks-mallit, `TaskClient`, `TasksClientExtension`, sekä stdio-demo, joka käynnistyy uudelleen kesken tehtävän. |
| `wire_trace.py` | Käynnistää palvelimen muistissa toimivan Streamable HTTP:n kautta kahden demokutsujan kanssa ja tallentaa wire-liikenteen. |
| `fixtures/wire-trace-2026-07-28.json` | Tallennettu wire-jälki. |
| `test_tasks.py` | 21 testiä, yksi kutakin oppitunnin [oppitunti](../../README.md#verify-the-behavior). |

## Suoritus

```powershell
python -W error client.py
```

Asiakas käynnistää `server.py` kolme kertaa stdio-yhteyden kautta. Kukin palvelinprosessi
käyttää samaa SQLite-tiedostoa, joten kolmas prosessi voi jatkaa tehtävää, jonka toinen
loi. Asiakas tulostaa JSON-raportin. Vertaa sitä
[odotettuun tulosteeseen](../../README.md#run-the-lab).

Asiakas poistaa tilahakemistonsa (`.task-state`) poistuessaan. Jos haluat säilyttää
`tasks.db` ja `handle.json` jotta voit tarkastella niitä, suorita
`python -W error client.py --keep-state`.

## Tarkista wire-jälki

```powershell
python -W error wire_trace.py --check
```

Odotettavissa on rivi, joka alkaa merkkijonolla `Checked 8 exchanges` ja päättyy merkkijonoon
`every request sent 2026-07-28.` Tarkistus varmistaa myös, että jokainen
`tasks/*` pyyntö välitti tehtävän tunnisteen `Mcp-Name` otsakkeessa.

Testifixture tallentaa SDK:n oman asiakasnimen ja version. Kun päivität
SDK:n, luo se uudelleen komennolla `python -W error wire_trace.py` ja tarkista
erot ennen commitin tekemistä.

## Varmista

```powershell
python -W error -m unittest -v test_tasks
```

Odotettavissa on 21 läpäistyä testiä. Useimmat suoritetaan muistissa toimivaa Streamable HTTP -palvelinta vasten
valekellon avulla, joten mikään ei odota eikä mikään kuuntele porttia. Uudelleenkäynnistystesti
sulkee yhden palvelimen ja asiakkaan ja käynnistää sitten uuden palvelimen ja asiakkaan
samaan SQLite-tiedostoon. Dokumentoidun asiakkaan testi suorittaa `client.py` aliprosessina.
aliprosessina.

Voit suorittaa samat testit myös pytestillä:

```powershell
python -m pytest -q -p no:cacheprovider
```

Odotettavissa on `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->