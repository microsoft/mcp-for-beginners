# „GitHub“ darbo eigos MCP serveris

Sužinokite, kaip aiškiai autorizuoti „Git“ saugyklų klonavimą ir redaktoriaus paleidimą.
Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
naudokite CPython **3.13.17**, MCP SDK **2.3.0**, pasirinktinį debugpy **1.8.22**,
ir pasirinktinį Inspector **2.18.0**. Šie vietiniai mokomieji įrankiai nėra
autentifikuota produkcinė paslauga.

Tai yra vykdomas [4 laboratorinio darbo](../../README.md)papildinys. Serveris pateikia
du įrankius, tačiau operatorius turi aiškiai autorizuoti jų šalutinius poveikius.
Leidžiamųjų sąrašas – tai saugyklų URL, kuriuos operatorius leidžia naudoti, rinkinys.

## Įdiegimas ir paleidimas

Šiame kataloge, naudodami „PowerShell“:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Galinis taškas yra `http://127.0.0.1:3001/mcp`. Jei naudojate stdio klientus, nurodykite tą patį
interpretatorių su `src\__init__.py stdio`. Abu įrankiai iškart pateikiami sąraše,
tačiau šalutiniai poveikiai neleidžiami, kol operatorius nesukonfigūruoja leidimų.
Baigę sustabdykite HTTP serverį paspausdami Ctrl+C.

Jei naudojate uv, nustatykite `UV_PROJECT_ENVIRONMENT` į trumpą atskirą kelią, pavyzdžiui,
`$env:TEMP\mcp10-github-uv`. Norėdami užfiksuoti patvirtintą priklausomybių sprendinį, vykdykite
`uv sync --frozen --extra dev
--python 3.13.17`, tada `uv run --frozen python src/__init__.py http`.
Žr. [modulio sąrankos ir platformų pastabas](../../../README.md#install-and-test-the-complete-module).

## Autorizuokite konkrečią darbo eigą

Prieš keisdami aplinką, sustabdykite klausyklę. Savo terminale
pasirinkite atskirą jau esamą darbo sritį, kuri nėra mokymo medžiagos kopija.
Naudokite HTTPS „GitHub“ saugyklą, kurią turite teisę skaityti:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Pirmiausia susikurkite `C:\mcp-workshop` patys; serveris nepasirinks darbo srities
macOS/Linux naudokite absoliutų vietinį VS Code vykdomojo failo kelią, o ne
apvalkalo apvalkalą. „Insiders“ naudoja `MCP_VSCODE_INSIDERS_EXE` ir
`use_insiders: true` įrankio argumentą.

| Įrankis | Argumentai | Sėkmingas struktūrizuotas rezultatas |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Aplankas ir URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Aplankas ir redaktorius |

Klonavimui naudokite tikslų URL iš leidžiamųjų sąrašo ir naują santykinį tikslinį aplanką.
Redaktoriui paleisti reikia esamo santykinio aplanko ir pasirinktinio `use_insiders`.
Kelias patvirtintas saugyklų URL galima atskirti kableliais. Nepriimami pakaitos simboliai,
kredencialai URL, vietiniai „Git“ URL ar savavališki serveriai.
Submoduliai neklo­nuojami rekursyviai. Aplankų keliai turi būti tikrai
darbo srities viduje. Neleiskite nepatikimiems vietiniams naudotojams rašyti į šią
darbo sritį: kelių patikros neapsaugo nuo vienalaikių failų sistemos pakeitimų.

Pirmiausia patikrinkite įrankių aptikimą ir atsisakymo veikimą, naudodami
[bendras Inspector instrukcijas](../../../inspector/README.md). Tikras klonavimas
reikalauja operatoriaus patvirtinimo ir prieigos prie tinklo. Įrankio rezultatas, patvirtinantis redaktoriaus
paleidimą, neįrodo, kad grafinė sąsaja buvo parodyta ar kad projektas yra patikimas.
Peržiūrėkite klonuotą kodą ir prieš įjungdami plėtinius, užduotis
ar projekto scenarijus, pasinaudokite „VS Code“ darbo srities patikimumo funkcija.

## Derinimas ir testavimas

Sustabdykite klausyklę ir paleiskite ją su debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

„VS Code“ pasirinkite aplinką ir prisijunkite prie 5678 prievado naudodami „Python Debugger“.
MCP klientą prijunkite atskirai; automatinio „Toolkit“ paleidimo profilio nėra.

Norėdami išbandyti įrankius neatlikdami išorinių veiksmų su „GitHub“ ar darbalaukiu, naudokite
[modulio šakninio katalogo tikrinimo aplinką](../../../README.md#install-and-test-the-complete-module).
Modulio kataloge vykdykite:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testai naudoja laikiną „Git“ saugyklą, perimtą redaktoriaus procesą ir tikrą MCP
įrankių iškvietimą. Jie neklonuoja iš „GitHub“, nekeičia mokymo medžiagos kopijos
ir nepaleidžia tikro redaktoriaus.

## Diegimo ribos

HTTP susiejamas su grįžtamojo ryšio sąsaja, naudojant tikslų „Host“/„Origin“ leidžiamųjų sąrašą. Nustatykite `PORT` norėdami jį pakeisti,
ir atnaujinkite visų klientų URL. Neskelbkite neautentifikuotos klausyklės viešai.
Darbalaukio programoms teikite pirmenybę stdio. Produkciniam naudojimui būtinos
[autorizavimo ir izoliavimo priemonės,](../../../README.md#connect-and-deploy-safely)
aprašytos modulio apžvalgoje.

## Trikčių šalinimas

- Jei klonavimas atmetamas, patikrinkite, ar URL tiksliai atitinka įrašą
  `MCP_ALLOWED_REPOSITORIES`ir ar `MCP_WORKSPACE` egzistuoja. Iš naujo paleiskite
  serverį, pakeitę aplinkos kintamuosius.
- Jei tikslinis aplankas jau yra, pasirinkite kitą santykinį aplanką. Pasibaigus
  skirtojo laiko limitui, prieš bandydami dar kartą patikrinkite, ar nėra dalinio tikslo.
- Jei redaktoriaus paleidimas atmetamas, patvirtinkite, kad turite leidimą, `MCP_ALLOW_EDITOR`,
  nurodytas vietinis vykdomojo failo kelias ir aplankas egzistuoja. Bandymas paleisti
  neįrodo, kad atsidarė redaktoriaus langas.
- Jei 3001 prievadas užimtas, sustabdykite kitą klausyklę arba nustatykite `PORT` ir atnaujinkite
  kliento URL.

Grįžti į [4 laboratorinį darbą](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->