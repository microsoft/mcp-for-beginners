# Matalan tason Python-stdio-palvelin

Tässä oppitunnissa käsitellään [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tutustu palvelimeen, joka käsittelee MCP-työkalupyyntöjä vakiosyötteen ja -tulosteen kautta.
Isäntä käynnistää palvelimen aliprosessina ja vaihtaa JSON-RPC-viestejä
(jäsenneltyjä pyyntöjä ja vastauksia) näiden virtojen kautta.

## Mitä opit

Käytä matalan tason käsittelijöitä työkalujen luettelointiin ja kutsujen kelpoisuuden tarkistamiseen.

## Edellytykset

Käytä CPython-versiota **3.13.17** ja **mcp==2.3.0**.

## Asennus ja käynnistys

Suorita tästä hakemistosta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Aktivoi ympäristö macOS:ssä tai Linuxissa komennolla `source .venv/bin/activate`.
Palvelin odottaa syötettä stdin-virrasta. Yhdistä moderni MCP-isäntä käyttämällä tämän ympäristön
Python-suoritettavaa tiedostoa ja absoluuttista polkua tiedostoon `server.py`.
Pidä diagnostiikkatuloste stderr-virrassa: stdout sisältää vain JSON-RPC:tä.
Palvelin kirjaa annetut nimet ja numerot stderr-virtaan. Käytä esimerkkiarvoina
ei-arkaluonteisia tietoja ja tarkista lokit ennen niiden jakamista.

## Mitä opit

Matalan tason `Server` vastaanottaa `on_list_tools` ja `on_call_tool` käsittelijöitä,
ei vanhoja koristimia. Se tarjoaa `add`, `multiply`, `get_greeting`, sekä
`get_server_info`Toisin kuin `MCPServer`, matalan tason käsittelijän on validoitava
argumentit; tässä esimerkissä jokainen kutsu validoidaan sitä vastaavaa JSON Schema -skeemaa vasten.
Skeema kuvaa odotetut argumenttien nimet ja tyypit.
Virheelliset argumentit ja tuntemattomat työkalut tuottavat eksplisiittiset virhetulokset.
Esimerkiksi kutsu `add` argumenteilla `{"a": 5, "b": 3}` palauttaa tekstin `8`.

Suorita [jaetut Python-testit](../../../tests/python/README.md) tietovaraston juuresta.
Ne löytävät oikean aliprosessin, kutsuvat jokaista työkalua ja
tarkistavat nykyaikaiset tulosten metatiedot sekä virheet, jotka aiheutuvat versiosta, jota ei tueta.

Lähdemalli: [virallinen matalan tason palvelimen opas](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Kokeile palvelinta

Kun jaetut testivaatimukset on asennettu, suorita tämä komento tietovaraston
juuresta samassa Python-ympäristössä:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Valittujen testien pitäisi läpäistä. Ne käynnistävät oman palvelimen aliprosessina, joten
pysäytä palvelin ensimmäisessä päätteessä, kun olet valmis.

## Vianmääritys

Jos tuonti epäonnistuu, aktivoi ympäristö, jossa esimerkki ja jaetut
testivaatimukset ovat. Jos etsintä aikakatkaistaan Windowsissa, kokeile asettaa
`PYTHONUNBUFFERED=1` testipäätteessä ennen komennon suorittamista uudelleen.
Aseta se PowerShellissä komennolla `$env:PYTHONUNBUFFERED = "1"`.

## Tarkista ymmärryksesi

Mitä tämän matalan tason käsittelijän on tehtävä työkalun argumenteille? Validoi ne ilmoitettua skeemaa vasten
ennen työkalun suorittamista.

## Yhteenveto

Palvelin validoi työkalujen syötteet ja vaihtaa MCP-viestejä stdio-virran kautta.

## Seuraavaksi

Jatka aiheeseen [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->