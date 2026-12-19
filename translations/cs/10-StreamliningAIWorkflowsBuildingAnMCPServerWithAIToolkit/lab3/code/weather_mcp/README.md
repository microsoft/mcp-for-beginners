# Server MCP pro počasí

Seznamte se s typovanými nástroji, prostředky a promptami.
Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte CPython **3.13.17**, SDK MCP **2.3.0**, volitelný debugpy **1.8.22**,
a volitelný Inspector **2.18.0**. Data o počasí jsou deterministická testovací data,
nikoli aktuální předpověď; není potřeba žádný externí účet pro počasí.

Toto je spustitelný doprovodný materiál k [Laboratoři 3](../../README.md). Nástroj provádí
vyhledávání počasí, prostředek vysvětluje testovací data a prompt poskytuje
opakovaně použitelný požadavek pro model.

## Instalace a spuštění

V PowerShellu z tohoto adresáře:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Nechte server běžet. Jeho koncový bod je `http://127.0.0.1:3001/mcp`.
Místo toho pro stdio spusťte `& $python .\src\__init__.py stdio` prostřednictvím klienta MCP
; stdout je vyhrazen pro zprávy protokolu. Po dokončení zastavte HTTP server pomocí
Ctrl+C.

Pro uv nastavte `UV_PROJECT_ENVIRONMENT` na krátkou vyhrazenou cestu, například
`$env:TEMP\mcp10-weather-uv`. Chcete-li použít zafixované tranzitivní závislosti, spusťte
`uv sync --frozen --extra dev
--python 3.13.17`, potom `uv run --frozen python src/__init__.py http`.
Viz [poznámky k nastavení a platformám modulu](../../../README.md#install-and-test-the-complete-module).

## Vyzkoušejte všechny funkce

Postupujte podle [sdíleného nastavení Inspectoru](../../../inspector/README.md) místo
instalace starého balíku závislostí Inspector 2.0. Je volitelný a není
součástí běhových závislostí serveru.

| Operace | Vstup | Očekávaný výsledek |
| --- | --- | --- |
| `server/discover` | Bez argumentů | Obsahuje `2026-07-28` a identitu serveru |
| `tools/list` | Bez argumentů | `get_weather` se schématy vstupu a výstupu |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, a zdrojem syntetických dat |
| `resources/read` | `weather://guide` | Vysvětluje testovací data |
| `prompts/get` | `weather_report`, Seattle | Upozornění na syntetická data |

Před čtením vypište prostředky a prompty. Prázdné lokality vracejí
výsledek nástroje s `isError: true`; chybějící prostředky vyvolají chybu JSON-RPC
`-32602`. SDK poskytuje povinné `resultType`, metadata identity a
nápovědu mezipaměti bez vlastní serializace protokolu.

Pro Agent Builder ručně přidejte místní koncový bod Streamable HTTP a
vyberte vlastní dostupné nasazení. Není poskytována žádná `.aitk` konfigurace ani automatické
připojení. Agent hostovaný v cloudu nemůže přistupovat k vašemu serveru na loopback adrese.

## Ladění a testování

Zastavte stávající server, vyberte toto prostředí ve VS Code a spusťte:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Připojte Python Debugger k `127.0.0.1:5678`, nastavte zarážku v `get_weather`,
a připojte Inspector samostatně. Není přednastaven žádný složený profil spuštění
. Pro automatizované ověření nainstalujte
[testovací prostředí v kořeni modulu](../../../README.md#install-and-test-the-complete-module),
a pak spusťte z adresáře modulu:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testy pokrývají nástroj počasí, prostředek a prompt prostřednictvím skutečného SDK.
Vizuální ladění a připojení Agent Builder vyžadují interaktivní kontrolu.

## Bezpečné nastavení HTTP

Nastavte `PORT` před spuštěním, chcete-li vybrat jiný port, a aktualizujte URL klienta.
Server přijímá pouze odpovídající hlavičky Host/a Origin pro loopback adresu. Nemá
ověřování: nezveřejňujte jej přes tunel ani jej nenavazujte na veřejné rozhraní.
Informace o autorizaci, TLS, izolaci a oprávněních pro jednotlivé uživatele v produkčním prostředí najdete v
dokumentu [Hranice nasazení](../../../README.md#connect-and-deploy-safely).

## Řešení problémů

- Pokud se server nemůže spustit, protože port 3001 je obsazený, zastavte jiný
  server nebo nastavte `PORT` a aktualizujte URL klienta.
- Pokud se Inspector nemůže připojit, zkontrolujte, zda server běží a zda jste
  pro URL loopback vybrali HTTP, nebo pro příkaz Pythonu stdio.
- Pokud nástroj hlásí neplatnou lokalitu, zadejte neprázdný řetězec o délce nejvýše
  120 znaků. Chybějící prostředek je chyba protokolu, nikoli údaj o počasí.

Návrat na [Laboratoř 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->