# Ukázkový agent prohlížeče

Použijte CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, a volitelný debugpy **1.8.22**.
Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Server přímo obaluje Playwright, místo aby spouštěl externí
server MCP.

Toto je spustitelný doprovod k [Laboratoři 2](../README.md). Spouští server MCP
pro přibalenou stránku a klienta, který volá jeho jediný nástroj pouze pro čtení.
Před spuštěním níže uvedených příkazů nainstalujte Python 3.13.17.

## Instalace a spuštění

V PowerShellu z tohoto adresáře:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Výchozí varianta bez přihlašovacích údajů používá stdio. Výslovně zjistí informace o serveru,
vypíše protokol `2026-07-28`a vrátí souhrn stránky s názvem
`MCP browser lesson` a třemi nadpisy. Chromium přejde na stránku
`https://lesson.invalid/`, ale Playwright tento požadavek obslouží z
`lesson.html`; všechny ostatní síťové požadavky jsou zrušeny.

Pro uv nastavte `UV_PROJECT_ENVIRONMENT` na krátkou vyhrazenou cestu
`$env:TEMP\mcp10-browser-uv` před synchronizací. Spusťte tyto příkazy:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Viz
[pokyny k nastavení modulu a poznámky k platformám](../../README.md#install-and-test-the-complete-module).

## Použití Streamable HTTP

V jednom terminálu se vraťte do adresáře této ukázky a nastavte `$python` na
interpret pro prostředí, které jste vytvořili. Pro pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Pro uv nastavte projektové prostředí na stejnou cestu, kterou jste použili pro `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Spusťte server:

```powershell
& $python .\browser_server.py http
```

V druhém terminálu se vraťte do adresáře této ukázky a nastavte `$python` na
interpret pro prostředí, které jste vytvořili. Pro pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Pro uv nastavte projektové prostředí na stejnou cestu, kterou jste použili pro `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Potom spusťte klienta v kterémkoli z těchto prostředí:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` změní naslouchající adresu a seznam povolených hodnot Host/a Origin současně. Aktualizujte také
adresu URL klienta. Server se váže pouze na rozhraní loopback; nevystavujte tento
neautentizovaný výukový server veřejně. Po dokončení jej zastavte pomocí Ctrl+C.

## Volitelné odvozování inference pomocí Microsoft Foundry

Použijte existující nasazení podporující nástroje. Koncovým bodem musí být základní adresa URL prostředku HTTPS,
nikoli adresa URL projektu ani adresa URL končící na `/openai/v1/`.
Přihlašovací údaje nastavte v terminálu nebo ve schváleném správci tajných údajů, nikdy ve zdrojovém
kódu. Například:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Tím se povolí placená inference. Klient volá API
[v1 chat-completions](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
s názvem vašeho nasazení, asynchronními voláními, bez automatického opakování inference
a s omezenou smyčkou nástrojů. Nepoužívá MCP Sampling ani zastaralý koncový bod GitHub Models.
Chyby poskytovatele oznamte, místo abyste chybějící přihlašovací údaje
nebo nedostupná nasazení nahrazovali napevno zadaným modelem.

## Prohlížení, ladění a testování

Použijte [sdílené pokyny k Inspectoru](../../inspector/README.md) s
`browser_server.py stdio` nebo koncovým bodem HTTP. Zavolejte `inspect_lesson_page`
s `{}`. Pokud Chromium chybí, nástroj vrátí chybu: spusťte příkaz k instalaci prohlížeče
místo předpokladu, že je systémový prohlížeč kompatibilní.

Pro ladicí body v Pythonu vyberte toto virtuální prostředí ve VS Code a
spusťte skript prostřednictvím Python Debuggeru nebo spusťte:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Připojte ladicí program k portu 5678 a klienta připojte samostatně.
Není zahrnut žádný předkonfigurovaný ladicí profil Toolkit.

Pro všechny testy vytvořte validační prostředí v kořenu [modulu](../../README.md#install-and-test-the-complete-module),
a potom spusťte z adresáře modulu:

```powershell
& $python -m pytest -q tests
```

Tím se ověří skutečné spuštění prohlížeče, moderní vyhledávání přes stdio/i HTTP a metadata přenosového protokolu
, typované zprávy nástrojů poskytovatele a neplatná volání poskytovatele. Živá
inference Foundry a vizuální hostitelé vyžadují samostatné interaktivní ověření.

## Řešení problémů

- Pokud nástroj prohlížeče hlásí, že chybí Chromium, spusťte
  `& $python -m playwright install chromium` ve stejném prostředí.
- Pokud se HTTP nepodaří připojit, nejprve spusťte server, zkontrolujte adresu URL a port
  a zastavte všechny ostatní servery používající tento port.
- Pokud `server/discover` vyprší časový limit, zkontrolujte vybranou verzi Pythonu a
  prostředí a hledejte chyby serveru. Vypršení časového limitu znamená, že zjišťování nebylo
  dokončeno; nepovažujte takový běh za úspěšný ani potichu nepoužívejte starší
  protokol. Pokud stdio stále není dostupné, vyzkoušejte místní postup pro
  [Streamable HTTP](#use-streamable-http) .
- Pokud `--model` hlásí chybějící proměnné prostředí, nastavte tři
  `AZURE_OPENAI_...` výše popsané hodnoty. Ověřte přístup k nasazení a
  podrobnosti o chybě poskytovatele místo ukládání přihlašovacích údajů do zdrojových souborů.

Vraťte se k [Laboratoři 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->