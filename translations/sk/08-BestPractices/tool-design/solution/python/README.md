# Návrh nástrojov v Pythone

> Táto lekcia vychádza zo [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vytvorte objednávkový pult s nástrojmi, z ktorých si môže model vyberať a ktoré môže klient
skontrolovať, než im začne dôverovať. Najprv si prečítajte [prehľad lekcie](../../README.md) .

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS//Linux aktivujte pomocou `source .venv/bin/activate` namiesto toho.
`requirements.txt` uzamyká verziu MCP SDK 2.3.0, ako aj verzie Pydantic a `jsonschema`
ktoré z nej vyplynú, takže generované schémy a haše v
`tool_pins.json` zostanú stabilné.

## Spustenie

```powershell
python -W error demo.py
python pin_tools.py --check
```

Ukážka sa pripája k `server.py` a `untrusted_server.py` v tom istom procese a vypíše
správu JSON. Porovnajte ju s [očakávaným výstupom](../../README.md#run-the-lab).
Kontrola uzamknutých verzií vypíše `All 4 tool definitions match their pins.` a skončí s návratovým kódom
0. Ak sa zmenila definícia niektorého nástroja alebo ich poradie, skončí s kódom 1.

Ak chcete spustiť objednávkový pult cez stdio, napríklad pomocou MCP Inspector, použite:

```powershell
python server.py
```

Ak zmeníte názov, titulok, opis, schémy alebo anotácie nástroja
zámerne, skontrolujte novú definíciu a potom spustite `python pin_tools.py` na prepísanie
`tool_pins.json`.

## Overenie

```powershell
python -W error -m unittest -v test_tool_design
```

Očakávajte 37 úspešných testov. Väčšina sa pripája priamo k serveru v tom istom procese. Jeden
spustí sa `server.py` dvakrát ako podproces stdio, aby sa overilo, že zoznam nástrojov je
rovnaký aj po reštarte. Sieťový test blokuje vyhľadávania DNS, pripojenia k soketom mimo loopbacku
a načítania URL pri kontrole vzdialených `$ref` hodnôt.

Ak máte `pytest` nainštalovaný, spustí rovnakú sadu:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->