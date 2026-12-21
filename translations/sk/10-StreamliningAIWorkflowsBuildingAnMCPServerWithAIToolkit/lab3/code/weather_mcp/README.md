# Server MCP počasia

Naučte sa pracovať s typovanými nástrojmi, zdrojmi a promptmi.
Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite CPython **3.13.17**, MCP SDK **2.3.0**, voliteľný debugpy **1.8.22**,
a voliteľný Inspector **2.18.0**. Údaje o počasí sú deterministické testovacie údaje,
nejde o aktuálnu predpoveď; externý účet na počasie nie je potrebný.

Toto je spustiteľný sprievodný materiál k [Laboratóriu 3](../../README.md). Nástroj vykoná
vyhľadávanie počasia, zdroj vysvetľuje testovacie údaje a prompt poskytuje
opakovane použiteľnú požiadavku pre model.

## Inštalácia a spustenie

V PowerShelli z tohto adresára:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Server nechajte spustený. Jeho koncový bod je `http://127.0.0.1:3001/mcp`.
Ak namiesto toho chcete použiť stdio, spustite `& $python .\src\__init__.py stdio` cez klienta MCP
; stdout je vyhradený pre správy protokolu. Po dokončení zastavte HTTP server stlačením
Ctrl+C.

Ak používate uv, nastavte `UV_PROJECT_ENVIRONMENT` na krátku vyhradenú cestu, napríklad
`$env:TEMP\mcp10-weather-uv`. Ak chcete použiť uložené tranzitívne rozlíšenie závislostí, spustite
`uv sync --frozen --extra dev
--python 3.13.17`, potom `uv run --frozen python src/__init__.py http`.
Pozrite si [poznámky k nastaveniu a platforme pre modul](../../../README.md#install-and-test-the-complete-module).

## Vyskúšajte všetky funkcie

Postupujte podľa [zdieľaného nastavenia Inspector](../../../inspector/README.md) namiesto
inštalácie starého balíka závislostí Inspector 2.0. Je voliteľný a nie je
súčasťou závislostí servera za behu.

| Operácia | Vstup | Očakávaný výsledok |
| --- | --- | --- |
| `server/discover` | Bez argumentov | Zahŕňa `2026-07-28` a identitu servera |
| `tools/list` | Bez argumentov | `get_weather` so schémami vstupu a výstupu |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, a zdroj syntetických údajov |
| `resources/read` | `weather://guide` | Vysvetľuje testovacie údaje |
| `prompts/get` | `weather_report`, Seattle | Upozornenie k syntetickým údajom |

Pred čítaním najprv vypíšte zdroje a prompty. Prázdne lokality vracajú
výsledok nástroja s `isError: true`; pri chýbajúcich zdrojoch sa použije chyba JSON-RPC
`-32602`. SDK poskytuje povinné `resultType`, metadáta identity a
rady na ukladanie do vyrovnávacej pamäte bez vlastnej serializácie protokolu.

V Agent Builder ručne pridajte lokálny koncový bod Streamable HTTP a
vyberte vlastné dostupné nasadenie. Nie je k dispozícii konfigurácia `.aitk` ani automatické
pripojenie. Agent hostovaný v cloude nemá prístup k vášmu loopback serveru.

## Ladenie a testovanie

Zastavte existujúci poslucháč, vyberte toto prostredie vo VS Code a spustite:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Pripojte Python Debugger k `127.0.0.1:5678`, nastavte zarážku v `get_weather`,
a samostatne pripojte Inspector. Nie je predkonfigurovaný žiadny zložený profil spustenia. Na automatizované overenie nainštalujte
modulové
[testovacie prostredie v koreňovom adresári](../../../README.md#install-and-test-the-complete-module),
a potom spustite z adresára modulu:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testy pokrývajú nástroj počasia, zdroj a prompt prostredníctvom skutočného SDK.
Vizuálne ladenie a pripojenia Agent Builder vyžadujú interaktívnu kontrolu.

## Bezpečná konfigurácia HTTP

Nastavte `PORT` pred spustením, ak chcete vybrať iný port, a aktualizujte URL klienta.
Server prijíma iba príslušný loopback Host/Origin. Nemá
autentifikáciu: nezverejňujte ho cez tunel ani ho neviažte na verejnú adresu.
Informácie o autorizácii pre produkčné prostredie, TLS, izolácii a oprávneniach jednotlivých používateľov nájdete v
dokumente [hranice nasadenia](../../../README.md#connect-and-deploy-safely).

## Riešenie problémov

- Ak sa poslucháč nedá spustiť, pretože port 3001 je obsadený, zastavte druhý
  server alebo nastavte `PORT` a aktualizujte URL klienta.
- Ak sa Inspector nedokáže pripojiť, skontrolujte, či server beží a či ste
  pre adresu loopback zvolili HTTP alebo pre príkaz Pythonu stdio.
- Ak nástroj hlási neplatnú lokalitu, zadajte neprázdny reťazec s dĺžkou najviac
  120 znakov. Chýbajúci zdroj je chyba protokolu, nie údaj o počasí.

Späť na [Laboratórium 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->