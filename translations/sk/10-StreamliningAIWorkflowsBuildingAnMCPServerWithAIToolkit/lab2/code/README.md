# Ukážka agenta prehliadača

Použite CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, a voliteľný debugpy **1.8.22**.
Táto lekcia sa zameriava na [Špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Server priamo obaľuje Playwright namiesto spúšťania nepripnutého externého
MCP servera.

Toto je spustiteľný sprievodný materiál k [Laboratóriu 2](../README.md). Spúšťa MCP
server pre pribalenú stránku a klienta, ktorý volá jeho jediný nástroj iba na čítanie.
Nainštalujte Python 3.13.17 pred spustením nižšie uvedených príkazov.

## Inštalácia a spustenie

V tomto adresári v PowerShelli:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Predvolené nastavenie bez poverení používa stdio. Explicitne vyhľadá server,
vypíše protokol `2026-07-28`, a vráti súhrn stránky s názvom
`MCP browser lesson` a tromi nadpismi. Chromium prejde na stránku
`https://lesson.invalid/`, ale Playwright vybaví túto požiadavku z
`lesson.html`; každá iná sieťová požiadavka sa zruší.

Pre uv nastavte `UV_PROJECT_ENVIRONMENT` na krátku vyhradenú cestu
`$env:TEMP\mcp10-browser-uv` pred synchronizáciou. Spustite tieto príkazy:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Pozrite si
[poznámky k nastaveniu a platformám modulu](../../README.md#install-and-test-the-complete-module).

## Použitie Streamable HTTP

V jednom termináli sa vráťte do adresára tejto ukážky a nastavte `$python` na
interpret pre vytvorené prostredie. Pre pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Pre uv nastavte prostredie projektu na rovnakú cestu, ktorú ste použili pre `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Spustite server:

```powershell
& $python .\browser_server.py http
```

V druhom termináli sa vráťte do adresára tejto ukážky a nastavte `$python` na
interpret pre vytvorené prostredie. Pre pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Pre uv nastavte prostredie projektu na rovnakú cestu, ktorú ste použili pre `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Potom spustite klienta v ktoromkoľvek prostredí:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` mení listener a zoznam povolených hodnôt Host/a Origin spoločne. Aktualizujte aj
adresu URL klienta. Server sa viaže iba na loopback; nevystavujte tento
neautentifikovaný výukový server verejne. Po dokončení ho zastavte pomocou Ctrl+C.

## Voliteľné odvodzovanie pomocou Microsoft Foundry

Použite existujúce nasadenie podporujúce nástroje. Koncový bod musí byť HTTPS
základná URL prostriedku, nie URL projektu ani URL končiaca na `/openai/v1/`.
Nastavte poverenia v termináli alebo schválenom správcovi tajomstiev, nikdy nie v zdrojovom
kóde. Napríklad:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Týmto sa povoľuje platené odvodzovanie. Klient volá
[rozhranie API v1 chat completions](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
s názvom vášho nasadenia, asynchrónnymi volaniami, bez automatických opakovaných pokusov o odvodzovanie
a s ohraničenou slučkou nástrojov. Nepoužíva MCP Sampling ani zastaraný koncový bod GitHub Models.
Nahláste chyby poskytovateľa namiesto nahrádzania chýbajúcich poverení
alebo nedostupných nasadení natvrdo zakódovaným modelom.

## Kontrola, ladenie a testovanie

Použite [spoločné pokyny pre Inspector](../../inspector/README.md) s
`browser_server.py stdio` alebo koncovým bodom HTTP. Zavolajte `inspect_lesson_page`
s `{}`. Ak chýba Chromium, nástroj vráti chybu: spustite príkaz na inštaláciu prehliadača
namiesto predpokladu, že systémový prehliadač je kompatibilný.

Pri bodoch prerušenia v Pythone vyberte toto virtuálne prostredie vo VS Code a
spustite skript cez Python Debugger alebo spustite:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Pripojte debugger k portu 5678 a pripojte klienta samostatne.
Nie je zahrnutý žiadny predkonfigurovaný profil ladenia Toolkit.

Pri všetkých testoch vytvorte [validačné prostredie v koreňovom adresári modulu](../../README.md#install-and-test-the-complete-module),
potom spustite z adresára modulu:

```powershell
& $python -m pytest -q tests
```

Zahŕňa to skutočné spustenie prehliadača, moderné stdio,/vyhľadávanie HTTP a metadáta prenosového protokolu
, typované správy nástrojov poskytovateľa a neplatné volania poskytovateľa. Aktívne
odvodzovanie Foundry a vizuálne hostiteľské prostredia vyžadujú samostatnú interaktívnu validáciu.

## Riešenie problémov

- Ak nástroj prehliadača hlási, že Chromium chýba, spustite
  `& $python -m playwright install chromium` v rovnakom prostredí.
- Ak sa HTTP nepripojí, najprv spustite server, skontrolujte URL a port
  a zastavte všetky ostatné servery používajúce tento port.
- Ak `server/discover` vyprší časový limit, skontrolujte vybranú verziu Pythonu a
  prostredie a vyhľadajte chyby servera. Časový limit znamená, že vyhľadávanie sa nedokončilo;
  nepovažujte ho za úspešné spustenie ani potichu nepoužívajte starší
  protokol. Ak stdio stále nie je dostupné, skúste miestne
  [kroky pre Streamable HTTP](#use-streamable-http) namiesto toho.
- Ak `--model` hlási chýbajúce premenné prostredia, nastavte tri
  `AZURE_OPENAI_...` vyššie uvedené hodnoty. Skontrolujte prístup k nasadeniu a
  podrobnosti o chybe poskytovateľa namiesto vkladania poverení do zdrojových súborov.

Vráťte sa na [Laboratórium 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->