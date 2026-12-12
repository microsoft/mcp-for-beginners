# Ukážka MCP kalkulačky v Pythone

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite CPython **3.13.17** a **mcp==2.3.0**.

Táto voliteľná ukážka dopĺňa [lekciu o vašom prvom serveri](../../01-first-server/README.md).
Sprístupňuje štyri aritmetické nástroje cez lokálne pripojenie stdio; nevyžaduje
službu umelej inteligencie ani kľúč API.

## Čo sa naučíte

Spustite lokálnu kalkulačku a zistite, ako hlási neplatné delenie.

## Predpoklady

Prejdite si vyššie uvedenú lekciu o prvom serveri a použite CPython 3.13.17 s MCP
SDK pre Python.

## Nastavenie a spustenie

V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

V systéme macOS alebo Linux ho aktivujte pomocou `source .venv/bin/activate`.
Server čaká na správy JSON-RPC na štandardnom vstupe. Nakonfigurujte moderného hostiteľa MCP tak, aby používal
interpreta Pythonu z tohto prostredia a absolútnu cestu k skriptu.
Je normálne, že proces čaká na klienta namiesto zobrazenia webovej stránky.
Zastavte ho stlačením klávesov Ctrl+C.

## Čo sa naučíte a overíte

SDK generuje schémy pre `add`, `subtract`, `multiply`, a `divide`.
Každá schéma opisuje očakávané vstupy nástroja. Pri stdio klient a
server komunikujú prostredníctvom štandardného vstupu a výstupu.
Delenie nulou vedie k `isError: true`; nejde o reťazec, ktorý by signalizoval úspech.
Ukážka využíva natívne mechanizmy SDK na zisťovanie nástrojov a prácu s metadátami, nie vlastné obaly streamov
ktoré vkladajú verzie alebo prepisujú chybové odpovede.

Z koreňového adresára repozitára:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Pozrite si [spoločnú testovaciu maticu](../../tests/python/README.md) pre pokrytie protokolu
a obmedzenia. `test_calculator.py` sa tiež spúšťa samostatne pomocou pytest.

## Riešenie problémov

Ak Python nedokáže importovať `mcp`, aktivujte virtuálne prostredie a nainštalujte
`requirements.txt` z adresára tejto ukážky. Ak chýba `pytest` , nainštalujte
požiadavky na testovanie uvedené vyššie. Hostiteľ by mal spustiť server ako podproces stdio, nie sa pripájať k portu HTTP.
Zdrojový vzor:

Vzor zdrojového kódu: [oficiálne nástroje SDK](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Overte si svoje porozumenie

Čo sa stane, keď je deliteľ nula? Nástroj vráti chybový výsledok.

## Zhrnutie

Lokálny server sprístupňuje štyri aritmetické nástroje a odmieta delenie nulou.

## Čo ďalej

Pokračujte lekciou [o svojom prvom klientovi](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->