# Selainagenttiesimerkki

Käytä CPythonia **3.13.17**, MCP SDK:ta **2.3.0**, Playwrightia **1.65.2**,
OpenAI SDK:ta **3.59.0**, ja valinnaista debugpy:tä **1.8.22**.
Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Palvelin käyttää Playwrightia suoraan sen sijaan, että käynnistäisi versionumeroltaan lukitsemattoman ulkoisen
MCP-palvelimen.

Tämä on ajettava kumppanimateriaali kohteelle [Lab 2](../README.md). Se käynnistää MCP
palvelimen mukana toimitetulle sivulle ja asiakkaan, joka kutsuu sen ainoaa vain luku -työkalua.
Asenna Python 3.13.17 ennen seuraavien komentojen suorittamista.

## Asenna ja suorita

Tästä hakemistosta PowerShellissä:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Oletusarvo ilman tunnistetietoja käyttää stdio:ta. Se etsii palvelimen nimenomaisesti,
tulostaa protokollan `2026-07-28`ja palauttaa sivun yhteenvedon, jossa on otsikko
`MCP browser lesson` ja kolme otsikkoa. Chromium siirtyy osoitteeseen
`https://lesson.invalid/`mutta Playwright vastaa tähän pyyntöön sisällöllä, joka tulee osoitteesta
`lesson.html`; kaikki muut verkkopyynnöt estetään.

uv:tä varten aseta `UV_PROJECT_ENVIRONMENT` lyhyeen erilliseen polkuun
`$env:TEMP\mcp10-browser-uv` ennen synkronointia. Suorita nämä komennot:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Katso
[moduulin asennus- ja alustakohtaiset huomautukset](../../README.md#install-and-test-the-complete-module).

## Käytä Streamable HTTP:tä

Yhdessä päätteessä palaa tähän esimerkkihakemistoon ja aseta `$python` luomasi ympäristön
tulkiksi. pipiä käytettäessä:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv:tä varten aseta projektin ympäristö samaan polkuun, jota käytit komennolle `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Käynnistä palvelin:

```powershell
& $python .\browser_server.py http
```

Toisessa päätteessä palaa tähän esimerkkihakemistoon ja aseta `$python` luomasi ympäristön
tulkiksi. pipiä käytettäessä:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv:tä varten aseta projektin ympäristö samaan polkuun, jota käytit komennolle `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Käynnistä sitten asiakas kummalla tahansa ympäristöllä:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` muuttaa kuunteluosoitetta ja Host/- ja Origin-sallittujen luetteloa yhdessä. Päivitä
myös asiakkaan URL-osoite. Palvelin kuuntelee vain loopback-osoitteessa; älä julkaise tätä
todentamatonta opetuspalvelinta julkisesti. Pysäytä se painamalla Ctrl+C, kun olet valmis.

## Valinnainen Microsoft Foundry -päättely

Käytä olemassa olevaa työkaluja tukevaa käyttöönottoa. Päätepisteen on oltava HTTPS-
resurssin perus-URL, ei projektin URL-osoite tai URL-osoite, joka päättyy jo muotoon `/openai/v1/`.
Aseta tunnistetiedot päätteessäsi tai hyväksytyssä salaisuuksien hallintapalvelussa, älä lähdekoodin
hallintajärjestelmässä. Esimerkiksi:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Tämä ottaa käyttöön maksullisen päättelyn. Asiakas kutsuu
[v1 chat-completions API:a](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
käyttöönoton nimelläsi, asynkronisilla kutsuilla, ilman automaattisia päättelyn uudelleenyrityksiä,
ja rajatulla työkalusilmukalla. Se ei käytä MCP Samplingia eikä käytöstä poistettua GitHub Models
-päätepistettä. Ilmoita palveluntarjoajan virheistä sen sijaan, että korvaisit puuttuvat tunnistetiedot
tai käytöstä poissa olevat käyttöönotot kovakoodatulla mallilla.

## Tarkastele, debuggaa ja testaa

Käytä [jaettuja Inspector-ohjeita](../../inspector/README.md) komennolla
`browser_server.py stdio` tai HTTP-päätepisteellä. Kutsu `inspect_lesson_page`
komennolla `{}`. Jos Chromium puuttuu, työkalu antaa virheen: suorita selaimen asennuskomento
sen sijaan, että olettaisit järjestelmän selaimen olevan yhteensopiva.

Pythonin keskeytyskohtia varten valitse tämä virtuaaliympäristö VS Codessa ja
käynnistä skripti Python Debuggerin kautta tai suorita:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Liitä debugger porttiin 5678 ja yhdistä asiakas erikseen.
Valmiiksi määritettyä Toolkit-debugprofiilia ei ole mukana.

Luo kaikkia testejä varten [moduulin juuren validointiympäristö](../../README.md#install-and-test-the-complete-module),
ja suorita sitten moduulin hakemistosta:

```powershell
& $python -m pytest -q tests
```

Tämä kattaa selaimen todellisen suorituksen, modernin stdio-/ja HTTP:n etsinnän ja wire-
metatiedot, tyypitetyt palveluntarjoajan työkalusanomat ja virheelliset palveluntarjoajakutsut. Live-
Foundry-päättely ja visuaaliset isännät edellyttävät erillistä vuorovaikutteista validointia.

## Vianmääritys

- Jos selaintyökalu ilmoittaa, että Chromium puuttuu, suorita
  `& $python -m playwright install chromium` samassa ympäristössä.
- Jos HTTP-yhteyden muodostaminen epäonnistuu, käynnistä palvelin ensin, tarkista URL-osoite ja portti
  ja pysäytä muut kyseistä porttia käyttävät palvelimet.
- Jos `server/discover` aikakatkaistaan, tarkista valittu Python-versio ja
  ympäristö sekä tarkista palvelinvirheet. Aikakatkaisu tarkoittaa, ettei etsintä valmistunut
  ; älä käsittele sitä onnistuneena suorituksena äläkä käytä hiljaisesti vanhempaa
  protokollaa. Jos stdio ei vieläkään ole käytettävissä, kokeile paikallisia
  [Streamable HTTP -ohjeita](#use-streamable-http) sen sijaan.
- Jos `--model` ilmoittaa puuttuvista ympäristömuuttujista, aseta kolme
  `AZURE_OPENAI_...` edellä kuvattua arvoa. Tarkista käyttöoikeus käyttöönottoon ja
  palveluntarjoajan virhetiedot sen sijaan, että tallentaisit tunnistetiedot lähdetiedostoihin.

Palaa kohteeseen [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->