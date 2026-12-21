# Návrh nástrojů v Pythonu

> Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vytvořte objednávkový systém, jehož nástroje si model může vybírat a klient je může
ověřit, než jim začne důvěřovat. Nejprve si přečtěte [přehled lekce](../../README.md) až poté.

## Předpoklady a nastavení

Použijte Python 3.13.17. V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systémech macOS//Linuxu aktivujte pomocí `source .venv/bin/activate` místo toho.
`requirements.txt` uzamyká verzi MCP SDK 2.3.0 a také Pydantic a `jsonschema`
verze, které z něj vyplývají, takže generovaná schémata a hashe v
`tool_pins.json` zůstanou stabilní.

## Spusťte

```powershell
python -W error demo.py
python pin_tools.py --check
```

Ukázka se připojí k `server.py` a `untrusted_server.py` v rámci procesu a vypíše
zprávu JSON. Porovnejte ji s [očekávaným výstupem](../../README.md#run-the-lab).
Kontrola uzamčených verzí vypíše `All 4 tool definitions match their pins.` a skončí s kódem
0. Skončí s kódem 1, pokud se změnila definice nástroje nebo pořadí nástrojů.

Chcete-li spustit objednávkový systém přes stdio, například pomocí MCP Inspectoru, použijte:

```powershell
python server.py
```

Pokud záměrně změníte název, titulek, popis, schémata nebo anotace nástroje v
zkontrolujte novou definici a poté spusťte `python pin_tools.py` a přepište
`tool_pins.json`.

## Ověření

```powershell
python -W error -m unittest -v test_tool_design
```

Očekávejte 37 úspěšných testů. Většina se připojuje přímo k serveru v rámci procesu. Jeden
se spustí `server.py` dvakrát jako podproces stdio, aby ověřil, že seznam nástrojů je
po restartu stejný. Síťový test blokuje vyhledávání DNS, připojení soketů mimo loopback
a načítání URL při kontrole vzdálených `$ref` hodnot.

Pokud máte `pytest` nainstalovaný, spustí stejnou sadu testů:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->