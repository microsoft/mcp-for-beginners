# Ukážka agenta prehliadača

Použite CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, a voliteľný debugpy **1.8.22**.
Táto lekcia vychádza z [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Server priamo používa Playwright namiesto spustenia nepripnutého externého
servera MCP.

Toto je spustiteľný sprievodný materiál k [Laboratóriu 2](../README.md). Spúšťa server MCP
pre pribalenú stránku a klienta, ktorý volá jeho jediný nástroj iba na čítanie.
Pred spustením nižšie uvedených príkazov nainštalujte Python 3.13.17.

## Inštalácia a spustenie

V tomto adresári v prostredí PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Predvolené nastavenie nevyžaduje prihlasovacie údaje a používa stdio. Explicitne vyhľadá server,
vypíše informácie o protokole `2026-07-28`a vráti súhrn stránky s názvom
`MCP browser lesson` a tromi nadpismi. Chromium prejde na adresu
`https://lesson.invalid/`, no Playwright túto požiadavku vybaví z
`lesson.html`; všetky ostatné sieťové požiadavky sa zablokujú.

V prípade uv nastavte `UV_PROJECT_ENVIRONMENT` na krátku vyhradenú cestu
`$env:TEMP\mcp10-browser-uv` pred synchronizáciou. Spustite tieto príkazy:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Pozrite si
[poznámky k nastaveniu a platformám v module](../../README.md#install-and-test-the-complete-module).

## Použitie Streamable HTTP

V jednom termináli sa vráťte do adresára tejto ukážky a nastavte `$python` na
interpret vytvorený pre toto prostredie. V prípade pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

V prípade uv nastavte prostredie projektu na rovnakú cestu, akú ste použili pre `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Spustite server:

```powershell
& $python .\browser_server.py http
```

V druhom termináli sa vráťte do adresára tejto ukážky a nastavte `$python` na
interpret vytvorený pre toto prostredie. V prípade pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

V prípade uv nastavte prostredie projektu na rovnakú cestu, akú ste použili pre `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Potom spustite klienta v ktoromkoľvek z prostredí:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` spoločne mení nastavenie počúvania aj zoznam povolených hlavičiek Host/Origin
tiež. Aktualizujte aj adresu URL klienta. Server sa viaže iba na loopback; nevystavujte tento
neautentifikovaný výukový server verejnosti. Po dokončení ho zastavte stlačením Ctrl+C.

## Voliteľné inferovanie cez Microsoft Foundry

Použite existujúce nasadenie podporujúce nástroje. Koncový bod musí byť základná HTTPS
adresa URL zdroja, nie adresa URL projektu ani adresa končiaca na `/openai/v1/`.
Nastavte poverenia v termináli alebo v schválenom správcovi tajných údajov, nikdy nie v zdrojovom
kóde. Napríklad:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Týmto sa povoľuje platené inferovanie. Klient volá rozhranie API
[v1 na dokončovanie chatu](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
s názvom vášho nasadenia, asynchrónnymi volaniami, bez automatického opakovania inferovania
a s ohraničenou slučkou nástrojov. Nepoužíva MCP Sampling ani zastaraný koncový bod GitHub Models.
Nahláste chyby poskytovateľa namiesto nahrádzania chýbajúcich poverení
alebo nedostupných nasadení natvrdo zakódovaným modelom.

## Kontrola, ladenie a testovanie

Použite [spoločné pokyny pre Inspector](../../inspector/README.md) spolu s
`browser_server.py stdio` alebo koncovým bodom HTTP. Zavolajte `inspect_lesson_page`
s `{}`. Ak chýba Chromium, nástroj vráti chybu: spustite príkaz na inštaláciu prehliadača
namiesto predpokladu, že systémový prehliadač je kompatibilný.

Ak chcete používať zarážky v Pythone, vyberte toto virtuálne prostredie vo VS Code a
spustite skript cez Python Debugger alebo použite príkaz:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Pripojte debugger k portu 5678 a klienta pripojte samostatne.
Nie je zahrnutý žiadny vopred nakonfigurovaný profil ladenia Toolkit.

Pri všetkých testoch vytvorte [validačné prostredie v koreňovom adresári modulu](../../README.md#install-and-test-the-complete-module),
a potom spustite príkaz z adresára modulu:

```powershell
& $python -m pytest -q tests
```

Tým sa overí skutočné spustenie prehliadača, moderné vyhľadávanie cez stdio/a HTTP a metadáta na úrovni protokolu, typované správy nástrojov poskytovateľa aj neplatné volania poskytovateľa. Živé
inferovanie cez Foundry a vizuálne hostiteľské prostredia si vyžadujú samostatné interaktívne overenie.
Vyžadujú samostatné interaktívne overenie.

## Riešenie problémov

- Ak nástroj prehliadača hlási, že chýba Chromium, spustite
  `& $python -m playwright install chromium` v rovnakom prostredí.
- Ak sa HTTP nedokáže pripojiť, najprv spustite server, skontrolujte adresu URL a port
  a zastavte každý iný server používajúci daný port.
- Ak `server/discover` vyprší časový limit, skontrolujte vybranú verziu Pythonu a
  prostredie a pozrite sa, či sa nevyskytli chyby servera. Časový limit znamená, že vyhľadávanie sa nedokončilo;
  nepovažujte ho za úspešné spustenie ani potichu nepoužívajte starší
  protokol. Ak stdio stále nie je dostupné, skúste namiesto toho miestny postup pre
  [Streamable HTTP](#use-streamable-http) .
- Ak `--model` hlási chýbajúce premenné prostredia, nastavte tri
  `AZURE_OPENAI_...` vyššie uvedené hodnoty. Skontrolujte prístup k nasadeniu a
  podrobnosti o chybe poskytovateľa namiesto ukladania poverení do zdrojových súborov.

Vráťte sa na [Laboratórium 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->