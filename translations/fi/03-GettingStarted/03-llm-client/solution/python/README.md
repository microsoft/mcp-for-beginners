# Yhdistä malli MCP-työkaluihin

Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Yhdistä malli paikalliseen MCP-laskimeen Python-asiakasohjelman avulla.

## Mitä opit

Anna mallin valita työkalu ja palauttaa sen tulos lopullista vastausta varten.

## Edellytykset

Käytä CPythonia **3.13.17**, **mcp==2.3.0**, ja **openai==3.44.0**.
Tarvitset OpenAI-yhteensopivan palveluntarjoajan ja määritetyn mallin.
Tutustu [Python-asiakasohjelman esimerkkiin](../../../02-client/solution/python/README.md)
hakua ja stdioa varten (vakiosyöte ja -tuloste).

## Asenna ja suorita

Tästä hakemistosta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Käytä macOS- tai Linux-järjestelmässä komentoa `source .venv/bin/activate` ja
`[ -e .env ] || cp .env.example .env`Kopiointivaihe säilyttää olemassa olevan
`.env` tiedoston.
Täydennä `OPENAI_BASE_URL`, `OPENAI_API_KEY`ja `OPENAI_MODEL` tiedostoon `.env`.
Käytä OpenAI-yhteensopivaa päätepistettä, kuten Azure OpenAI -resurssisi
`https://<resource>.openai.azure.com/openai/v1/`ja käyttöönottamasi mallin nimeä.
Älä koskaan tallenna versionhallintaan `.env` tai lähetä palveluntarjoajan tunnistetietoja MCP-palvelimelle.
Pidä tiedosto yksityisenä; palveluntarjoajalle tehdyt pyynnöt voivat aiheuttaa kustannuksia.
Palveluntarjoaja saa kehotteen, työkalujen kuvaukset ja työkalujen tulokset. Käytä
ei-arkaluonteisia esimerkkejä ja tutustu palveluntarjoajasi tietojenkäsittelykäytäntöihin.

```powershell
python client.py
```

Tarkista ehdotettu työkalun nimi ja argumentit ja kirjoita sitten `y` hyväksyäksesi
kutsun. Jos kutsu evätään tai syöte ei ole interaktiivinen, toiminto epäonnistuu turvallisesti kutsumatta
työkalua. Asiakasohjelma tulostaa mallin lopullisen vastauksen kohteeseen `Add 2 to 20`. Oikea
aritmeettinen tulos on `22`, mutta mallin sanamuoto ja toiminta voivat vaihdella.

Asiakasohjelma käynnistää `server.py` stdio-yhteyden kautta ja etsii nimenomaisesti nykyaikaisen
palvelimen, ilmoittaa sen työkalumääritykset mallille, pyytää vahvistuksen ennen valitun MCP-
työkalun suorittamista ja palauttaa työkalun tuloksen palveluntarjoajalle lopullista vastausta varten.
Tuntemattomat työkalujen nimet ja virheelliset JSON-argumentit aiheuttavat nimenomaisen virheen.

## Vianmääritys

Jos pakollinen `OPENAI_` ympäristömuuttuja puuttuu, tarkista, että `.env` on tässä
hakemistossa ja sisältää päätepisteen, API-avaimen ja käyttöön otetun mallin nimen. Jos
palveluntarjoaja hylkää pyynnön, tarkista nämä arvot ja käyttöönoton
saatavuus jakamatta avaintasi.

## Mitä opit ja varmistat

Malli valitsee työkalun; MCP-asiakas suorittaa sen. Työkalumääritys kuvaa
sen syöteparametrit. Alkuperäisen avustajan työkalukutsun ja sen
`tool_call_id` (tunnisteen, joka yhdistää tuloksen kutsuun) palveluntarjoajan
keskustelussa säilyttäminen antaa mallille mahdollisuuden käyttää tulosta arvailun sijaan.

Suorita [jaetut Python-testit](../../../tests/python/README.md) tietovaraston juuresta. Offline-palveluntarjoajan valemoduuli tekee pyynnöt
aidon SDK-asiakasohjelman `add(2, 20)` kautta ja varmistaa, että
palautuu palveluntarjoajalle. `22` Reaaliaikainen pilvessä suorittaminen edellyttää palveluntarjoajan tunnistetietoja ja käyttöön otettua mallia.
Lähdekoodimalli:

virallinen SDK-asiakasohjelma [Testaa ymmärryksesi](https://py.sdk.modelcontextprotocol.io/client/).

## Kuka suorittaa mallin valitseman työkalun? MCP-asiakas kutsuu MCP-palvelinta,

joka palauttaa sitten tuloksen mallille.
Yhteenveto

## Asiakasohjelma suorittaa mallin valitseman työkalun ja palauttaa sen tuloksen mallille.

Seuraavaksi

## Jatka

käyttämällä palvelinta VS Codessa [käyttämällä palvelinta VS Codessa](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->