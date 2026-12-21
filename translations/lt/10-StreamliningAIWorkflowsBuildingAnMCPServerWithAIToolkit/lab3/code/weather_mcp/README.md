# Orų MCP serveris

Susipažinkite su tipizuotais įrankiais, ištekliais ir raginimais.
Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite CPython **3.13.17**, MCP SDK **2.3.0**, pasirinktinį debugpy **1.8.22**,
ir pasirinktinį Inspector **2.18.0**. Orų duomenys yra deterministinis bandomasis rinkinys,
o ne tiesioginė prognozė; išorinės orų paskyros nereikia.

Tai vykdomas papildomas pavyzdys, skirtas [3 laboratoriniam darbui](../../README.md). Įrankis vykdo
orų paiešką, išteklius paaiškina bandomąjį rinkinį, o raginimas pateikia
modeliui skirtą pakartotinai naudojamą užklausą.

## Įdiegimas ir paleidimas

Šiame kataloge, naudodami PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Palikite serverį veikiantį. Jo galinis taškas yra `http://127.0.0.1:3001/mcp`.
Jei norite naudoti stdio, paleiskite `& $python .\src\__init__.py stdio` per MCP
klientą; stdout skirtas tik protokolo pranešimams. Baigę sustabdykite HTTP serverį paspausdami
Baigę paspauskite Ctrl+C.

Jei naudojate uv, nustatykite `UV_PROJECT_ENVIRONMENT` trumpą specialiai tam skirtą kelią, pavyzdžiui,
`$env:TEMP\mcp10-weather-uv`. Norėdami naudoti įrašytą tranzityviųjų priklausomybių sprendinį, vykdykite
`uv sync --frozen --extra dev
--python 3.13.17`, tada `uv run --frozen python src/__init__.py http`.
Žr. [modulio diegimo ir platformos pastabas](../../../README.md#install-and-test-the-complete-module).

## Išbandykite visas galimybes

Vadovaukitės [bendra Inspector sąrankos instrukcija](../../../inspector/README.md) užuot
įdiegę senąjį Inspector 2.0 priklausomybių rinkinį. Jis neprivalomas ir nėra
serverio vykdymo priklausomybių dalis.

| Operacija | Įvestis | Tikėtinas rezultatas |
| --- | --- | --- |
| `server/discover` | Argumentų nėra | Įtraukiama `2026-07-28` ir serverio tapatybė |
| `tools/list` | Argumentų nėra | `get_weather` su įvesties ir išvesties schemomis |
| `tools/call` | `get_weather`, Sietlas | `temperature_c: 21`, `condition: Sunny`ir sintetinių duomenų šaltinis |
| `resources/read` | `weather://guide` | Paaiškinami bandomieji duomenys |
| `prompts/get` | `weather_report`, Sietlas | Pastaba apie sintetinius duomenis |

Prieš skaitydami išteklius ir raginimus, juos išvardykite. Tuščios vietovės pateikia
įrankio rezultatą su `isError: true`; jei išteklių nėra, pateikiama JSON-RPC klaida
`-32602`. SDK pateikia privalomą `resultType`, tapatybės metaduomenis ir
podėlio užuominas, nenaudojant pasirinktinio protokolo serializavimo.

Jei naudojate Agent Builder, rankiniu būdu pridėkite vietinį Streamable HTTP galinį tašką ir
pasirinkite vieną iš jums prieinamų diegimo aplinkų. Jokia `.aitk` konfigūracija ar automatinis
prisijungimas nepateikiamas. Debesyje priglobtas agentas negali pasiekti jūsų ciklinės sąsajos serverio.

## Derinimas ir testavimas

Sustabdykite esamą klausyklę, VS Code pasirinkite šią aplinką ir paleiskite:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Prijunkite Python Debugger prie `127.0.0.1:5678`, nustatykite lūžio tašką faile `get_weather`,
ir atskirai prijunkite Inspector. Iš anksto sukonfigūruoto sudėtinio paleidimo profilio nėra. Automatiniam patikrinimui įdiekite
modulio šakninės direktorijos testavimo aplinką
[modulio šakninės direktorijos testavimo aplinką](../../../README.md#install-and-test-the-complete-module),
tada paleiskite iš modulio katalogo:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testai tikrina orų įrankį, išteklių ir raginimą naudodami tikrąjį SDK.
Vaizdiniam derinimui ir Agent Builder jungtims reikia interaktyvaus patikrinimo.

## Saugiai sukonfigūruokite HTTP

Nustatykite `PORT` prieš paleisdami, kad pasirinktumėte kitą prievadą, ir atnaujinkite kliento URL.
Serveris priima tik atitinkamą ciklinės sąsajos Host/ir Origin. Jame nėra
autentifikavimo: neskelbkite serverio per tunelį ir nesusiekite jo su viešu adresu.
Apie gamybinės aplinkos autorizavimą, TLS, izoliavimą ir kiekvieno naudotojo teises skaitykite
apie [diegimo ribas](../../../README.md#connect-and-deploy-safely).

## Trikčių šalinimas

- Jei klausyklė negali pasileisti, nes prievadą 3001 naudoja kitas procesas, sustabdykite kitą
  serverį arba nustatykite `PORT` ir atnaujinkite kliento URL.
- Jei Inspector neprisijungia, patikrinkite, ar serveris veikia ir ar pasirinkote
  HTTP ciklinės sąsajos URL atveju arba stdio Python komandai.
- Jei įrankis praneša apie netinkamą vietovę, pateikite netuščią, ne ilgesnę kaip
  120 simbolių eilutę. Trūkstamas išteklius yra protokolo klaida, o ne orų duomenys.

Grįžti į [3 laboratorinį darbą](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->