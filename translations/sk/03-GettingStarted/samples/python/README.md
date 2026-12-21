# Ukážková kalkulačka MCP v Pythone

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite CPython **3.13.17** a **mcp==2.3.0**.

Táto voliteľná ukážka dopĺňa lekciu [váš prvý server](../../01-first-server/README.md).
Poskytuje štyri aritmetické nástroje cez lokálne pripojenie stdio; nevyžaduje
službu AI ani kľúč API.

## Čo sa naučíte

Spustíte lokálnu kalkulačku a zistíte, ako oznamuje neplatné delenie.

## Predpoklady

Prejdite si vyššie uvedenú lekciu o prvom serveri a použite CPython 3.13.17 so súpravou
MCP Python SDK.

## Nastavenie a spustenie

V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

V systéme macOS alebo Linux ju aktivujte pomocou `source .venv/bin/activate`.
Server čaká na JSON-RPC na štandardnom vstupe. Nakonfigurujte moderného hostiteľa MCP pomocou
spustiteľného súboru Pythonu z tohto prostredia a absolútnej cesty k skriptu.
Je normálne, že proces čaká na klienta, namiesto toho, aby zobrazil webovú stránku.
Zastavíte ho stlačením Ctrl+C.

## Čo sa naučíte a overíte

SDK generuje schémy pre `add`, `subtract`, `multiply`, a `divide`.
Každá schéma opisuje očakávané vstupy nástroja. Pri stdio klient a server
komunikujú prostredníctvom štandardného vstupu a výstupu.
Delenie nulou vráti `isError: true`; nejde o reťazec, ktorý by vyzeral ako úspešný výsledok.
Ukážka používa natívne zisťovanie a metadáta SDK, nie vlastné obaly prúdov
na vkladanie verzií alebo úpravu chybových odpovedí.

Z koreňového adresára repozitára:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Pozrite si [spoločnú testovaciu maticu](../../tests/python/README.md) pre pokrytie prenosového protokolu
a obmedzenia. `test_calculator.py` sa tiež spúšťa samostatne pomocou pytest.

## Riešenie problémov

Ak Python nedokáže importovať `mcp`, aktivujte virtuálne prostredie a nainštalujte
`requirements.txt` z adresára tejto ukážky. Ak chýba `pytest` , nainštalujte
testovacie požiadavky uvedené vyššie. Hostiteľ by mal spúšťať server ako podproces stdio,
nie sa pripájať k portu HTTP.

Vzor zdrojového kódu: [nástroje oficiálneho SDK](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Overte si, čo ste sa naučili

Čo sa stane, keď je deliteľ nula? Nástroj vráti chybový výsledok.

## Zhrnutie

Lokálny server poskytuje štyri aritmetické nástroje a odmieta delenie nulou.

## Čo ďalej

Pokračujte lekciou [váš prvý klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->