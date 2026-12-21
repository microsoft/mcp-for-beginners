# Ilma-MCP-server

Õpi tundma tüübistatud tööriistu, ressursse ja viipasid.
See õppetund vastab [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kasuta CPythoni **3.13.17**, MCP SDK-d **2.3.0**, valikulist debugpy-d **1.8.22**,
ja valikulist Inspectorit **2.18.0**. Ilmaandmed on deterministlik näidisandmestik,
mitte reaalajas prognoos; välist ilmakontot pole vaja.

See on käivitatav kaasjuhend [praktikumile 3](../../README.md). Tööriist teostab
ilmateabe päringu, ressurss kirjeldab näidisandmestikku ja viip annab
mudelile korduvkasutatava päringu.

## Paigaldamine ja käivitamine

Käivita PowerShellis sellest kataloogist:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Jäta server tööle. Selle lõpp-punkt on `http://127.0.0.1:3001/mcp`.
stdio kasutamiseks käivita selle asemel `& $python .\src\__init__.py stdio` MCP
kliendi kaudu; stdout on reserveeritud protokollisõnumitele. Kui oled lõpetanud, peata HTTP-server klahvikombinatsiooniga
Ctrl+C.

uv kasutamisel määra `UV_PROJECT_ENVIRONMENT` lühike eraldi asukoht, näiteks
`$env:TEMP\mcp10-weather-uv`. Kinnitatud transitiivse sõltuvuslahenduse kasutamiseks käivita
`uv sync --frozen --extra dev
--python 3.13.17`, seejärel `uv run --frozen python src/__init__.py http`.
Vaata [mooduli häälestus- ja platvormimärkusi](../../../README.md#install-and-test-the-complete-module).

## Proovi kõiki võimalusi

Järgi [Inspectori jagatud häälestusjuhendit](../../../inspector/README.md) selle asemel et
paigaldada vana Inspectori 2.0 sõltuvuste komplekti. See on valikuline ega kuulu
serveri käitusaja sõltuvuste hulka.

| Toiming | Sisend | Oodatav tulemus |
| --- | --- | --- |
| `server/discover` | Argumentideta | Sisaldab `2026-07-28` ja serveri identiteeti |
| `tools/list` | Argumentideta | `get_weather` koos sisend- ja väljundskeemidega |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`ja sünteetiliste andmete allikas |
| `resources/read` | `weather://guide` | Selgitab näidisandmeid |
| `prompts/get` | `weather_report`, Seattle | Sünteetiliste andmete märkus |

Loetle ressursid ja viibad enne nende lugemist. Tühjade asukohtade korral tagastab tööriist
tulemuse, mille väärtus on `isError: true`; puuduvate ressursside puhul tagastatakse JSON-RPC tõrge
`-32602`. SDK lisab vajalikud `resultType`, identiteedi metaandmed ja
vahemäluvihjed ilma kohandatud protokollijadastuseta.

Agent Builderi kasutamiseks lisa käsitsi kohalik Streamable HTTP lõpp-punkt ja
vali endale sobiv saadaolev juurutus. Ühtegi `.aitk` konfiguratsiooni ega automaatset
ühendust pole seadistatud. Pilves hostitud agent ei pääse ligi sinu loopback-serverile.

## Silumine ja testimine

Peata olemasolev kuulaja, vali VS Code'is see keskkond ja käivita:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Lisa Python Debugger siluma `127.0.0.1:5678`ja määra katkestuspunkt failis `get_weather`,
ning ühenda Inspector eraldi. Eelseadistatud liitkäivitusprofiili pole. Automaatseks valideerimiseks paigalda
profiil. Automaatseks valideerimiseks paigalda
[mooduli juurkausta testkeskkond](../../../README.md#install-and-test-the-complete-module),
seejärel käivita mooduli kataloogist:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testid hõlmavad ilma tööriista, ressurssi ja viipa päris SDK kaudu.
Visuaalne silumine ja Agent Builderi ühendused tuleb interaktiivselt üle kontrollida.

## HTTP turvaline seadistamine

Määra `PORT` enne käivitamist teise pordi valimiseks ja uuenda kliendi URL-i.
Server aktsepteerib ainult vastavat loopback-aadressi Host/Origin-päist. Sellel puudub
autentimine: ära avalda seda tunneli kaudu ega seo avaliku liidesega.
Tootmiskeskkonna autoriseerimise, TLS-i, isoleerimise ja kasutajapõhiste õiguste kohta loe
lähemalt [juurutamise piiridest](../../../README.md#connect-and-deploy-safely).

## Tõrkeotsing

- Kui server ei saa käivituda, sest port 3001 on hõivatud, peata teine
  server või määra `PORT` ja uuenda kliendi URL-i.
- Kui Inspector ei saa ühendust luua, kontrolli, kas server töötab ja kas
  valisid loopback-URL-i jaoks HTTP või Pythoni käsu jaoks stdio.
- Kui tööriist teatab vigasest asukohast, sisesta mittetühi string, mille pikkus on kuni
  120 tähemärki. Puuduv ressurss on protokollitõrge, mitte ilmaandmed.

Naase lehele [Praktikum 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->