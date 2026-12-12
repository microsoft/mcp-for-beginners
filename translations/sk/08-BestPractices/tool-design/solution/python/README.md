# Návrh nástrojov v Pythone

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vytvorte objednávkový pult s nástrojmi, z ktorých si model môže vyberať a ktoré môže klient
overiť skôr, než im začne dôverovať. Prečítajte si [prehľad lekcie](../../README.md) najprv.

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS/Linux aktivujte pomocou `source .venv/bin/activate` namiesto toho.
`requirements.txt` uzamykáva verziu MCP SDK 2.3.0, ako aj Pydantic a `jsonschema`
verzie, na ktoré sa tieto závislosti vyriešia, takže vygenerované schémy a kontrolné súčty v
`tool_pins.json` zostanú stabilné.

## Spustenie

```powershell
python -W error demo.py
python pin_tools.py --check
```

Ukážka sa pripája k `server.py` a `untrusted_server.py` v rámci procesu a vypíše
a JSON report. Porovnajte ho s [očakávaným výstupom](../../README.md#run-the-lab).
Kontrola verzií vypíše `All 4 tool definitions match their pins.` a skončí s návratovým kódom
0. Skončí s návratovým kódom 1, ak sa zmenila definícia niektorého nástroja alebo poradie nástrojov.

Ak chcete spustiť objednávkový pult cez stdio, napríklad pomocou MCP Inspector, použite:

```powershell
python server.py
```

Ak zámerne zmeníte názov, titulok, opis, schémy alebo anotácie nástroja v
rámci zámernej zmeny skontrolujte novú definíciu a potom spustite `python pin_tools.py` na prepísanie
`tool_pins.json`.

## Overenie

```powershell
python -W error -m unittest -v test_tool_design
```

Očakávajte 37 úspešných testov. Väčšina sa pripája priamo k serveru v rámci procesu. Jeden
spustí `server.py` dvakrát ako podproces stdio, aby overil, že zoznam nástrojov zostáva
rovnaký aj po reštarte. Sieťový test blokuje vyhľadávanie DNS, pripojenia soketov mimo slučky spätnej väzby
a načítavanie URL adries, pričom kontroluje vzdialené `$ref` hodnoty.

Ak máte `pytest` nainštalovaný, spustí rovnakú sadu testov:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->