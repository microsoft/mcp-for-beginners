# Ukázka kalkulačky MCP v Pythonu

Tato lekce odpovídá specifikaci [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte CPython **3.13.17** a **mcp==2.3.0**.

Tato volitelná ukázka doplňuje lekci [o vašem prvním serveru](../../01-first-server/README.md).
Zpřístupňuje čtyři aritmetické nástroje prostřednictvím místního připojení stdio; ne
vyžaduje službu AI ani klíč API.

## Co se naučíte

Spusťte místní kalkulačku a zjistěte, jak hlásí neplatné dělení.

## Předpoklady

Projděte si výše uvedenou lekci o prvním serveru a použijte CPython 3.13.17 se sadou
MCP SDK pro Python.

## Nastavení a spuštění

Z tohoto adresáře:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

V systému macOS nebo Linux aktivujte prostředí pomocí `source .venv/bin/activate`.
Server čeká na JSON-RPC na stdin. Nakonfigurujte moderního hostitele MCP pomocí
spustitelného souboru Pythonu z tohoto prostředí a absolutní cesty ke skriptu.
Je normální, že proces čeká na klienta, místo aby zobrazil webovou stránku.
Zastavíte ho stisknutím Ctrl+C.

## Co se naučíte a ověříte

SDK generuje schémata pro `add`, `subtract`, `multiply`, a `divide`.
Každé schéma popisuje očekávané vstupy nástroje. Při použití stdio klient a
server komunikují prostřednictvím standardního vstupu a výstupu.
Dělení nulou vrací `isError: true`; nejde o řetězec, který by vypadal jako úspěšný výsledek.
Ukázka používá nativní zjišťování a metadata SDK, nikoli vlastní obálky
proudů, které vkládají verze nebo přepisují chybové odpovědi.

Z kořenového adresáře repozitáře:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Viz [společná testovací matice](../../tests/python/README.md) pro pokrytí na úrovni protokolu
a omezení. `test_calculator.py` také běží samostatně pomocí pytest.

## Řešení problémů

Pokud Python nedokáže importovat `mcp`, aktivujte virtuální prostředí a nainstalujte
`requirements.txt` z adresáře této ukázky. Pokud chybí `pytest` , nainstalujte
testovací požadavky uvedené výše. Hostitel by měl spouštět server jako podproces stdio,
nikoli se připojovat k portu HTTP.

Vzor zdrojového kódu: [oficiální nástroje SDK](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Ověřte si, co jste se naučili

Co se stane, když je dělitel nula? Nástroj vrátí chybový výsledek.

## Shrnutí

Místní server zpřístupňuje čtyři aritmetické nástroje a odmítá dělení nulou.

## Co dál

Pokračujte lekcí [o vašem prvním klientovi](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->