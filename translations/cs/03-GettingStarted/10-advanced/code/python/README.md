# Registrace nástrojů Pythonu se schématy

Tato lekce odpovídá specifikaci [MCP z 28. 7. 2026](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte nízkoúrovňový server Pythonu, který popisuje a ověřuje argumenty nástroje.
Schéma popisuje očekávané názvy a typy argumentů.

## Co se naučíte

Zaregistrovat nástroj se schématem a zavolat ho z klienta MCP.

## Předpoklady

Použijte CPython **3.13.17** a **mcp==2.3.0**.

## Nastavení a spuštění

Z tohoto adresáře:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

V systému macOS nebo Linux aktivujte pomocí `source .venv/bin/activate`.
Klient spustí nízkoúrovňový server stdio a zavolá `add(5, 3)`.
Výstup vypíše `add` nástroj a obsah výsledku obsahuje `8.0`.

## Co se naučíte

`tools/schema.py` definuje vstupní model pomocí Pydantic, knihovny Pythonu pro
validaci dat;
`tools/add.py` spáruje schéma s obslužnou funkcí. Server inzeruje
úplné `model_json_schema()` místo ručního sestavování ztrátového schématu.
Registruje obslužné funkce SDK `on_*` a při neplatných vstupech vrací chyby nástroje.

Spusťte [sdílené testy Pythonu](../../../tests/python/README.md) z
kořene úložiště. Ověřují zjišťování nástrojů, správná i neplatná volání a stabilitu seznamu
a spouštění klienta mimo tento adresář.

Vzor zdrojového kódu: [oficiální průvodce nízkoúrovňovým serverem](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Řešení problémů

Pokud Python nedokáže importovat `mcp` nebo `pydantic`, aktivujte virtuální prostředí a
znovu spusťte `python -m pip install -r requirements.txt` z tohoto adresáře.

## Ověřte své porozumění

Proč poskytovat úplné vstupní schéma? Říká klientům, jaké argumenty nástroj
přijímá, a umožňuje ověřování.

## Shrnutí

Server ověřuje argumenty nástroje podle schématu a zpracovává každé volání.

## Co dál

Vraťte se k [pokročilé lekci o serverech](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->