# Naršyklės agento pavyzdys

Naudokite CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, ir pasirenkamą debugpy **1.8.22**.
Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Serveris tiesiogiai naudoja Playwright, užuot paleidęs konkrečia versija neapribotą išorinį
MCP serverį.

Tai yra vykdomas papildomas pavyzdys, skirtas [2 laboratoriniam darbui](../README.md). Jis paleidžia MCP
serverį su įtrauktu puslapiu ir klientą, kuris iškviečia vienintelį jo tik skaitymui skirtą įrankį.
Prieš vykdydami toliau pateiktas komandas, įdiekite Python 3.13.17.

## Diegimas ir paleidimas

Šiame kataloge, PowerShell lange:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Numatytoji konfigūracija be kredencialų naudoja stdio. Ji aiškiai aptinka serverį,
išveda protokolą `2026-07-28`ir pateikia puslapio santrauką su pavadinimu
`MCP browser lesson` ir trimis antraštėmis. Chromium atlieka navigaciją
`https://lesson.invalid/`, tačiau Playwright įvykdo šią užklausą iš
`lesson.html`; visos kitos tinklo užklausos nutraukiamos.

Jei naudojate uv, nustatykite `UV_PROJECT_ENVIRONMENT` į trumpą specialiai tam skirtą kelią
`$env:TEMP\mcp10-browser-uv` prieš sinchronizuodami. Vykdykite šias komandas:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Žr.
[modulio sąrankos ir platformų pastabas](../../README.md#install-and-test-the-complete-module).

## Naudokite Streamable HTTP

Viename terminale grįžkite į šio pavyzdžio katalogą ir nustatykite `$python` į
sukurtos aplinkos interpretatorių. Jei naudojate pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Jei naudojate uv, nustatykite projekto aplinką į tą patį kelią, kurį naudojote `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Paleiskite serverį:

```powershell
& $python .\browser_server.py http
```

Antrame terminale grįžkite į šio pavyzdžio katalogą ir nustatykite `$python` į
sukurtos aplinkos interpretatorių. Jei naudojate pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Jei naudojate uv, nustatykite projekto aplinką į tą patį kelią, kurį naudojote `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Tada paleiskite klientą naudodami bet kurią aplinką:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` kartu pakeičia klausytojo ir Host/Origin leidžiamų reikšmių sąrašą. Taip pat atnaujinkite
kliento URL. Serveris susiejamas tik su vietine sąsaja; neatskleiskite šio
neautentifikuoto mokomojo serverio viešai. Baigę sustabdykite jį paspausdami Ctrl+C.

## Pasirenkamas išvedimas naudojant Microsoft Foundry

Naudokite esamą diegimą, palaikantį įrankius. Galinis taškas turi būti HTTPS
išteklių bazinis URL, o ne projekto URL arba URL, kuris jau baigiasi `/openai/v1/`.
Nustatykite kredencialus terminale arba patvirtintoje slaptų duomenų tvarkymo sistemoje, niekada šaltinio
kode. Pavyzdžiui:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Taip įjungiami mokami išvedimo skambučiai. Klientas kviečia
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
su jūsų diegimo pavadinimu, asinchroniniais iškvietimais, automatiniais išvedimo pakartotiniais bandymais, kurie išjungti,
ir ribotu įrankių ciklu. Jis nenaudoja MCP Sampling arba nebenaudojamo GitHub Models
galinio taško. Pateikite teikėjo klaidas, o ne pakeiskite trūkstamus kredencialus
arba nepasiekiamus diegimus užkoduotu modeliu.

## Tyrimas, derinimas ir testavimas

Naudokite [bendras Inspector instrukcijas](../../inspector/README.md) su
`browser_server.py stdio` arba HTTP galiniu tašku. Iškvieskite `inspect_lesson_page`
naudodami `{}`. Jei Chromium neįdiegtas, įrankis pateiks klaidą: paleiskite naršyklės diegimo
komandą, o ne manykite, kad sistemos naršyklė yra suderinama.

Norėdami naudoti Python lūžio taškus, VS Code pasirinkite šią virtualiąją aplinką ir
paleiskite scenarijų per Python Debugger arba vykdykite:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Prijunkite derintuvą prie 5678 prievado, o klientą prijunkite atskirai.
Iš anksto sukonfigūruotas Toolkit derinimo profilis neįtrauktas.

Visiems testams sukurkite [modulio šakninio katalogo patvirtinimo aplinką](../../README.md#install-and-test-the-complete-module),
tada modulio kataloge vykdykite:

```powershell
& $python -m pytest -q tests
```

Tai apima tikrą naršyklės vykdymą, šiuolaikinę stdio/HTTP aptikimo ir perdavimo
metaduomenis, tipizuotus teikėjo įrankių pranešimus ir netinkamus teikėjo iškvietimus. Tiesioginiam
Foundry išvedimui ir vaizdinėms aplinkoms reikalingas atskiras interaktyvus patvirtinimas.

## Trikčių šalinimas

- Jei naršyklės įrankis praneša, kad trūksta Chromium, vykdykite
  `& $python -m playwright install chromium` toje pačioje aplinkoje.
- Jei nepavyksta prisijungti per HTTP, pirmiausia paleiskite serverį, patikrinkite URL ir prievadą,
  ir sustabdykite bet kurį kitą serverį, naudojantį tą prievadą.
- Jei `server/discover` baigiasi skirtasis laikas, patikrinkite pasirinktą Python versiją ir
  aplinką, taip pat peržiūrėkite serverio klaidas. Skirtasis laikas reiškia, kad aptikimas nebuvo
  baigtas; nelaikykite to sėkmingu paleidimu ir tyliai nenaudokite senesnio
  protokolo. Jei stdio vis dar nepasiekiamas, išbandykite vietinius
  [Streamable HTTP veiksmus](#use-streamable-http) vietoj jo.
- Jei `--model` praneša apie trūkstamus aplinkos kintamuosius, nustatykite tris pirmiau aprašytas
  `AZURE_OPENAI_...` reikšmes. Patikrinkite prieigą prie diegimo ir
  teikėjo klaidų informaciją, o ne įrašykite kredencialus į šaltinio failus.

Grįžkite į [2 laboratorinį darbą](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->