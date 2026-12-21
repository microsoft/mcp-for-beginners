# Brauseriagendi näidis

Kasuta CPythonit **3.13.17**, MCP SDK-d **2.3.0**, Playwrighti **1.65.2**,
OpenAI SDK-d **3.59.0**, ja valikulist debugpy-d **1.8.22**.
See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Server kasutab Playwrighti otse, selle asemel et käivitada versioonipiiranguta välist
MCP-serverit.

See on käivitatav kaaslane [Laborile 2](../README.md). See käivitab MCP
serveri komplektis oleva lehe jaoks ja kliendi, mis kutsub selle ainsat kirjutuskaitstud tööriista.
Installige Python 3.13.17 enne allolevate käskude käivitamist.

## Paigaldamine ja käivitamine

Sellest kataloogist PowerShellis:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Mandaate mittevajav vaikeseade kasutab stdio't. See avastab serveri sõnaselgelt,
prindib protokolli `2026-07-28`ning tagastab lehe kokkuvõtte koos pealkirjaga
`MCP browser lesson` ja kolme pealkirjaga. Chromium navigeerib
`https://lesson.invalid/`, kuid Playwright täidab selle päringu vastusega failist
`lesson.html`; kõik muud võrgupäringud katkestatakse.

Uv puhul määrake `UV_PROJECT_ENVIRONMENT` lühikeseks spetsiaalseks teeks
`$env:TEMP\mcp10-browser-uv` enne sünkroonimist. Käivitage need käsud:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Vaadake
[mooduli häälestus- ja platvormimärkmeid](../../README.md#install-and-test-the-complete-module).

## Kasutage Streamable HTTP-d

Ühes terminalis naaske selle näidiskataloogi ja määrake `$python` väärtuseks
loodud keskkonna interpretaator. Pipi puhul:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Uv puhul määrake projekti keskkonnaks sama tee, mida kasutasite `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Käivitage server:

```powershell
& $python .\browser_server.py http
```

Teises terminalis naaske selle näidiskataloogi ja määrake `$python` väärtuseks
loodud keskkonna interpretaator. Pipi puhul:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Uv puhul määrake projekti keskkonnaks sama tee, mida kasutasite `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Seejärel käivitage klient kummagi keskkonnaga:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` muudab kuulaja aadressi ja Host/ning Origini lubatud loendit üheskoos. Uuendage ka
kliendi URL-i. Server seostub ainult loopback-aadressiga; ärge tehke seda
autentimata õppeserverit avalikult kättesaadavaks. Kui olete lõpetanud, peatage see klahvikombinatsiooniga Ctrl+C.

## Valikuline Microsoft Foundry järeldamine

Kasutage olemasolevat tööriistu toetavat juurutust. Lõpp-punkt peab olema HTTPS-i
ressursi baasaadress, mitte projekti URL ega URL, mis juba lõpeb `/openai/v1/`.
Määrake mandaadid terminalis või heakskiidetud saladuste halduris, mitte kunagi lähtekoodi
versioonihalduses. Näiteks:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Sellega lubate tasulise järeldamise. Klient kutsub
[v1 chat-completions API-t](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
teie juurutuse nimega, asünkroonsete kutsetega ja automaatsete järeldamise korduskatseteta
ning piiratud tööriistatsükliga. See ei kasuta MCP Samplingut ega aegunud GitHub Modelsi
lõpp-punkti. Esitage teenusepakkuja vead, selle asemel et puuduvad mandaadid
või kättesaamatud juurutused kõvakodeeritud mudeliga asendada.

## Kontrollimine, silumine ja testimine

Kasutage [Inspectori jagatud juhiseid](../../inspector/README.md) koos
`browser_server.py stdio` või HTTP lõpp-punktiga. Kutsuge `inspect_lesson_page`
koos `{}`. Kui Chromium puudub, tagastatakse tööriistaviga: käivitage brauseri installimise
käsk, mitte ärge eeldage, et süsteemibrauser ühildub.

Pythoni katkestuspunktide kasutamiseks valige VS Code'is see virtuaalkeskkond ja
käivitage skript Python Debuggeri kaudu või käivitage:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Ühendage silur pordiga 5678 ja ühendage klient eraldi.
Eelkonfigureeritud Toolkiti silumisprofiili pole kaasas.

Kõigi testide jaoks looge [mooduli juurkausta valideerimiskeskkond](../../README.md#install-and-test-the-complete-module),
ja käivitage seejärel mooduli kataloogist:

```powershell
& $python -m pytest -q tests
```

See hõlmab brauseri tegelikku käivitamist, tänapäevast stdio/HTTP-avastamist ja traaditaseme
metaandmeid, tüübistatud teenusepakkuja tööriistasõnumeid ning vigaseid teenusepakkuja kutseid. Reaalajas
Foundry järeldamine ja visuaalsed hostid vajavad eraldi interaktiivset valideerimist.

## Tõrkeotsing

- Kui brauseritööriist teatab, et Chromium puudub, käivitage
  `& $python -m playwright install chromium` samas keskkonnas.
- Kui HTTP-ühenduse loomine ebaõnnestub, käivitage kõigepealt server, kontrollige URL-i ja porti
  ning peatage kõik muud seda porti kasutavad serverid.
- Kui `server/discover` aegub, kontrollige valitud Pythoni versiooni ja
  keskkonda ning otsige serveri vigu. Ajalõpp tähendab, et avastamine ei
  lõppenud; ärge käsitlege seda eduka käivitusena ega kasutage vaikselt vanemat
  protokolli. Kui stdio pole ikka saadaval, proovige kohalikku
  [Streamable HTTP juhiseid](#use-streamable-http) selle asemel.
- Kui `--model` teatab puuduvatest keskkonnamuutujatest, määrake kolm eespool kirjeldatud
  `AZURE_OPENAI_...` väärtust. Kontrollige juurutuse juurdepääsu ja
  teenusepakkuja vea üksikasju, mitte ärge lisage mandaate lähtefailidesse.

Tagasi [Labori 2 juurde](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->