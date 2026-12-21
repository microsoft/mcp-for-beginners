# Böngészőügynök-minta

Használja a CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, és az opcionális debugpy **1.8.22**.
Ez a lecke a következőre készült: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
A kiszolgáló közvetlenül csomagolja be a Playwrightot, nem pedig egy rögzítetlen verziójú külső
MCP-kiszolgálót indít el.

Ez a [2. labor](../README.md)futtatható kiegészítője. Egy MCP
kiszolgálót indít egy csomagban mellékelt oldalhoz, valamint egy klienst, amely meghívja annak egyetlen, csak olvasásra szolgáló eszközét.
Az alábbi parancsok futtatása előtt telepítse a Python 3.13.17-et.

## Telepítés és futtatás

Ebből a könyvtárból, PowerShellben:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Az alapértelmezett, hitelesítő adatok nélküli beállítás stdio-t használ. Kifejezetten felderíti a kiszolgálót,
kiírja a protokoll `2026-07-28`verzióját, és visszaadja az oldal összefoglalóját a címmel
`MCP browser lesson` és három címsorral. A Chromium odanavigál,
`https://lesson.invalid/`de a Playwright ezt a kérést innen szolgálja ki:
`lesson.html`; minden más hálózati kérést megszakít.

uv esetén állítsa be a `UV_PROJECT_ENVIRONMENT` rövid, erre a célra fenntartott útvonalra
`$env:TEMP\mcp10-browser-uv` a szinkronizálás előtt. Futtassa ezeket a parancsokat:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Lásd a
[modul beállítási és platformra vonatkozó megjegyzéseit](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP használata

Az egyik terminálban lépjen vissza ebbe a mintakönyvtárba, és állítsa be a `$python` értékét a
létrehozott környezet értelmezőjére. pip használata esetén:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv használata esetén állítsa be a projektkörnyezetet ugyanarra az útvonalra, amelyet a következőhöz használt: `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Indítsa el a kiszolgálót:

```powershell
& $python .\browser_server.py http
```

A második terminálban lépjen vissza ebbe a mintakönyvtárba, és állítsa be a `$python` értékét a
létrehozott környezet értelmezőjére. pip használata esetén:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv használata esetén állítsa be a projektkörnyezetet ugyanarra az útvonalra, amelyet a következőhöz használt: `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Ezután indítsa el a klienst bármelyik környezetben:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` együtt módosítja a figyelő és a Host/Origin engedélyezési listáját. Frissítse a
kliens URL-címét is. A kiszolgáló csak a loopback interfészhez kötődik; ne tegye közzé ezt a
hitelesítés nélküli oktatási kiszolgálót. Ha végzett, állítsa le a Ctrl+C billentyűkombinációval.

## Opcionális következtetés a Microsoft Foundry használatával

Használjon meglévő, eszközöket kezelni képes üzembe helyezést. A végpontnak HTTPS-es
erőforrás-alap URL-nek kell lennie, nem projekt-URL-nek, és nem végződhet már a következőre: `/openai/v1/`.
A hitelesítő adatokat a terminálban vagy egy jóváhagyott titokkezelőben állítsa be, soha ne a forráskódban
. Például:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Ezzel bekapcsolja a díjköteles következtetést. A kliens meghívja a
[v1 chat-completions API-t](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
az üzembe helyezés nevével, aszinkron hívásokkal, automatikus következtetési újrapróbálkozások nélkül,
valamint korlátozott eszközciklussal. Nem használ MCP Samplinget vagy megszűnt GitHub Models
végpontot. A szolgáltató hibáit jelezze, ahelyett hogy a hiányzó hitelesítő adatokat
vagy az elérhetetlen üzembe helyezéseket beégetett modellel helyettesítené.

## Vizsgálat, hibakeresés és tesztelés

Használja a [megosztott Inspector-útmutatót](../../inspector/README.md) a következővel:
`browser_server.py stdio` vagy a HTTP-végponttal. Hívja meg a `inspect_lesson_page`
következővel: `{}`. Ha a Chromium hiányzik, az eszköz hibát jelez: futtassa a böngészőtelepítő
parancsot, ne feltételezze, hogy egy rendszerböngésző kompatibilis.

Python-töréspontok használatához válassza ki ezt a virtuális környezetet a VS Code-ban, és
indítsa el a szkriptet a Python Debuggerrel, vagy futtassa a következőt:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Csatlakoztassa a hibakeresőt az 5678-as porthoz, a klienst pedig külön kapcsolja össze.
Nincs előre beállított Toolkit hibakeresési profil.

Az összes teszthez hozza létre a [modul gyökérkönyvtárában lévő validációs környezetet](../../README.md#install-and-test-the-complete-module),
majd futtassa a következőt a modul könyvtárából:

```powershell
& $python -m pytest -q tests
```

Ez a valódi böngésző-végrehajtást, a modern stdio/és HTTP-felderítést, valamint a vezetékprotokoll metaadatait, a típusos szolgáltatói eszközüzeneteket és az érvénytelen szolgáltatói hívásokat fedi le. Az élő
Foundry-következtetés és a vizuális gazdagépek külön interaktív validálást igényelnek.
A

## Hibaelhárítás

- Ha a böngészőeszköz azt jelzi, hogy hiányzik a Chromium, futtassa a
  `& $python -m playwright install chromium` parancsot ugyanabban a környezetben.
- Ha a HTTP-kapcsolat nem jön létre, először indítsa el a kiszolgálót, ellenőrizze az URL-címet és a portot,
  és állítson le minden másik, ugyanazt a portot használó kiszolgálót.
- Ha a `server/discover` időtúllépés miatt leáll, ellenőrizze a kiválasztott Python-verziót és a
  környezetet, és keresse a kiszolgáló hibáit. Az időtúllépés azt jelenti, hogy a felderítés nem
  fejeződött be; ne tekintse sikeres futtatásnak, és ne használjon csendben egy régebbi
  protokollt. Ha a stdio továbbra sem érhető el, próbálja meg a helyi
  [Streamable HTTP lépéseit](#use-streamable-http) helyette.
- Ha a `--model` hiányzó környezeti változókat jelez, állítsa be a fent ismertetett három
  `AZURE_OPENAI_...` értéket. Ellenőrizze az üzembe helyezéshez való hozzáférést és
  a szolgáltató hibaadatait, ahelyett hogy hitelesítő adatokat tenne a forrásfájlokba.

Vissza a következőhöz: [2. labor](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->