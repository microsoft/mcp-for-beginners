# Sää-MCP-palvelin

Tutustu tyypitettyihin työkaluihin, resursseihin ja kehotteisiin.
Tämä oppitunti on tarkoitettu versiolle [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä CPythonia **3.13.17**, MCP SDK:ta **2.3.0**, valinnaista debugpy:tä **1.8.22**,
ja valinnaista Inspectoria **2.18.0**. Säätiedot ovat deterministinen testiaineisto,
eivät reaaliaikainen ennuste; ulkoista sääpalvelutiliä ei tarvita.

Tämä on suoritettava rinnakkaisversio kohteelle [Lab 3](../../README.md). Työkalu suorittaa
säähakua, resurssi selittää testiaineiston ja kehote antaa uudelleenkäytettävän pyynnön mallille.
uudelleenkäytettävän pyynnön mallille.

## Asenna ja käynnistä

Suorita tässä hakemistossa PowerShellissä:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Pidä palvelin käynnissä. Sen päätepiste on `http://127.0.0.1:3001/mcp`.
Jos haluat käyttää stdioa, suorita `& $python .\src\__init__.py stdio` MCP-asiakasohjelman kautta
; stdout on varattu protokollaviesteille. Pysäytä HTTP-palvelin näppäinyhdistelmällä
Ctrl+C, kun olet valmis.

Jos käytät uv:tä, aseta `UV_PROJECT_ENVIRONMENT` lyhyeen, erilliseen polkuun, kuten
`$env:TEMP\mcp10-weather-uv`Jos haluat käyttää tallennettua transitiivisten riippuvuuksien ratkaisua, suorita
`uv sync --frozen --extra dev
--python 3.13.17`ja sitten `uv run --frozen python src/__init__.py http`.
Katso [moduulin asennus- ja alustakohtaiset huomautukset](../../../README.md#install-and-test-the-complete-module).

## Kokeile kaikkia toimintoja

Noudata [Inspectorin yhteisiä asennusohjeita](../../../inspector/README.md) sen sijaan, että
asentaisit vanhan Inspector 2.0 -riippuvuuspaketin. Se on valinnainen eikä kuulu
palvelimen ajonaikaisiin riippuvuuksiin.

| Toiminto | Syöte | Odotettu tulos |
| --- | --- | --- |
| `server/discover` | Ei argumentteja | Sisältää `2026-07-28` ja palvelimen tunnistetiedot |
| `tools/list` | Ei argumentteja | `get_weather` sekä syöte- ja tulostuskaaviot |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`ja synteettisen datan lähteen |
| `resources/read` | `weather://guide` | Selittää testiaineiston |
| `prompts/get` | `weather_report`, Seattle | Huomautus synteettisestä datasta |

Luettele resurssit ja kehotteet ennen niiden lukemista. Tyhjät sijainnit tuottavat
työkalun tuloksen, jossa on `isError: true`; puuttuvista resursseista saadaan JSON-RPC-virhe
`-32602`. SDK lisää tarvittavat `resultType`, tunnistetietojen metatiedot ja
välimuistivihjeet ilman mukautettua protokollan sarjallistamista.

Lisää Agent Builderissa paikallinen Streamable HTTP -päätepiste manuaalisesti ja
valitse oma käytettävissä oleva käyttöönotto. Mitään `.aitk` määritystä tai automaattista
yhteyttä ei ole määritetty. Pilvipalvelussa isännöity agentti ei voi käyttää paikallista loopback-palvelinta.

## Virheenkorjaus ja testaus

Pysäytä olemassa oleva kuuntelija, valitse tämä ympäristö VS Codessa ja käynnistä:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Liitä Python Debugger kohteeseen `127.0.0.1:5678`, aseta keskeytyskohta tiedostoon `get_weather`,
ja yhdistä Inspector erikseen. Valmiiksi määritettyä yhdistelmäkäynnistysprofiilia ei ole. Automaattista validointia varten asenna
moduulin juurihakemiston testiympäristö
[moduulin juurihakemiston testiympäristö](../../../README.md#install-and-test-the-complete-module),
ja suorita sitten moduulin hakemistosta:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testit kattavat säätyökalun, resurssin ja kehotteen oikean SDK:n kautta.
Visuaalinen virheenkorjaus ja Agent Builder -yhteydet on tarkistettava vuorovaikutteisesti.

## Määritä HTTP turvallisesti

Aseta `PORT` ennen käynnistystä, jos haluat valita toisen portin, ja päivitä asiakkaan URL-osoite.
Palvelin hyväksyy vain vastaavan loopback-isännän Host/Origin. Siinä ei ole
todennusta: älä julkaise sitä tunnelin kautta äläkä sido sitä julkiseen osoitteeseen.
Tuotantokäyttöön tarvittavista valtuutuksesta, TLS:stä, eristyksestä ja käyttäjäkohtaisista käyttöoikeuksista kerrotaan kohdassa
käyttöönoton [rajaus](../../../README.md#connect-and-deploy-safely).

## Vianmääritys

- Jos palvelin ei käynnisty, koska portti 3001 on varattu, pysäytä toinen
  palvelin tai aseta `PORT` ja päivitä asiakkaan URL-osoite.
- Jos Inspector ei saa yhteyttä, tarkista, että palvelin on käynnissä ja että
  valitsit HTTP:n loopback-URL-osoitteelle tai stdion Python-komennolle.
- Jos työkalu ilmoittaa virheellisestä sijainnista, anna ei-tyhjä merkkijono, jossa on enintään
  120 merkkiä. Puuttuva resurssi aiheuttaa protokollavirheen, eikä se ole säätietoa.

Palaa kohteeseen [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->