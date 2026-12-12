# Server MCP s údajmi o počasí

Zoznámte sa s typovanými nástrojmi, zdrojmi a promptmi.
Táto lekcia vychádza zo [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite CPython **3.13.17**, MCP SDK **2.3.0**, voliteľný debugpy **1.8.22**,
a voliteľný Inspector **2.18.0**. Údaje o počasí sú deterministické testovacie údaje,
nejde o aktuálnu predpoveď; účet u externej meteorologickej služby nepotrebujete.

Toto je spustiteľný sprievodný materiál k [Cvičeniu 3](../../README.md). Nástroj vykonáva
vyhľadávanie počasia, zdroj vysvetľuje testovacie údaje a prompt poskytuje
opakovane použiteľnú požiadavku pre model.

## Inštalácia a spustenie

V tomto adresári spustite v PowerShelli:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Server nechajte spustený. Jeho koncový bod je `http://127.0.0.1:3001/mcp`.
Ak chcete namiesto toho použiť stdio, spustite `& $python .\src\__init__.py stdio` prostredníctvom
klienta MCP; stdout je vyhradený pre správy protokolu. Po dokončení zastavte HTTP server stlačením
Ctrl+C.

Ak používate uv, nastavte `UV_PROJECT_ENVIRONMENT` na krátku vyhradenú cestu, napríklad
`$env:TEMP\mcp10-weather-uv`. Ak chcete použiť uložené tranzitívne závislosti, spustite
`uv sync --frozen --extra dev
--python 3.13.17`, potom `uv run --frozen python src/__init__.py http`.
Pozrite si [poznámky k nastaveniu modulu a platformám](../../../README.md#install-and-test-the-complete-module).

## Vyskúšajte všetky funkcie

Postupujte podľa [spoločného nastavenia Inspectoru](../../../inspector/README.md) namiesto toho, aby ste
inštalovali starý balík závislostí Inspector 2.0. Je voliteľný a nie je
súčasťou závislostí potrebných na spustenie servera.

| Operácia | Vstup | Očakávaný výsledok |
| --- | --- | --- |
| `server/discover` | Bez argumentov | Obsahuje `2026-07-28` a identitu servera |
| `tools/list` | Bez argumentov | `get_weather` so schémami vstupu a výstupu |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`a zdroj syntetických údajov |
| `resources/read` | `weather://guide` | Vysvetľuje testovacie údaje |
| `prompts/get` | `weather_report`, Seattle | Upozornenie týkajúce sa syntetických údajov |

Pred čítaním si vypíšte zdroje a prompty. Prázdne lokality vracajú
výsledok nástroja s `isError: true`; pri chýbajúcich zdrojoch sa vráti chyba JSON-RPC
`-32602`. SDK poskytuje povinné `resultType`, metadáta identity a
nápovedy k vyrovnávacej pamäti bez vlastnej serializácie protokolu.

V Agent Builderi manuálne pridajte lokálny koncový bod Streamable HTTP a
vyberte nasadenie, ku ktorému máte prístup. Neposkytuje sa žiadna `.aitk` konfigurácia ani automatické
pripojenie. Agent hostovaný v cloude nemá prístup k serveru na vašom loopback rozhraní.

## Ladenie a testovanie

Zastavte existujúci poslucháč, vyberte toto prostredie vo VS Code a spustite:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Pripojte Python Debugger k `127.0.0.1:5678`, nastavte bod prerušenia v `get_weather`,
a samostatne sa pripojte k Inspectoru. Nie je k dispozícii predkonfigurovaný zložený profil spustenia
. Ak chcete vykonať automatizované overenie, nainštalujte
[testovacie prostredie v koreňovom adresári modulu](../../../README.md#install-and-test-the-complete-module),
a potom spustite z adresára modulu:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testy overujú nástroj počasia, zdroj aj prompt prostredníctvom skutočného SDK.
Vizuálne ladenie a pripojenia k Agent Builderu treba skontrolovať interaktívne.

## Bezpečné nastavenie HTTP

Nastavte `PORT` pred spustením na výber iného portu a aktualizujte URL klienta.
Hlavičky Host/a Origin musia zodpovedať príslušnej adrese loopback. Server nemá
autentifikáciu: nezverejňujte ho cez tunel ani ho neviažte na verejné rozhranie.
Informácie o autorizácii, TLS, izolácii a oprávneniach jednotlivých používateľov v produkčnom prostredí nájdete v časti
o [hraniciach nasadenia](../../../README.md#connect-and-deploy-safely).

## Riešenie problémov

- Ak sa poslucháč nedá spustiť, pretože port 3001 je obsadený, zastavte druhý
  server alebo nastavte `PORT` a aktualizujte URL klienta.
- Ak sa Inspector nedokáže pripojiť, skontrolujte, či server beží a či ste
  pre URL loopback vybrali HTTP alebo pre príkaz Pythonu stdio.
- Ak nástroj hlási neplatnú lokalitu, zadajte neprázdny reťazec s najviac
  120 znakmi. Chýbajúci zdroj je chyba protokolu, nie údaj o počasí.

Späť na [Cvičenie 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->