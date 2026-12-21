# Nízkoúrovňový server Pythonu pro stdio

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Prozkoumejte server, který zpracovává požadavky na nástroje MCP prostřednictvím standardního vstupu a výstupu.
Hostitel spouští server jako podřízený proces a vyměňuje si zprávy JSON-RPC
(strukturované požadavky a odpovědi) prostřednictvím těchto streamů.

## Co se naučíte

Používat nízkoúrovňové obslužné funkce k výpisu nástrojů a ověřování volání.

## Předpoklady

Použijte CPython **3.13.17** a **mcp==2.3.0**.

## Nastavení a spuštění

Z tohoto adresáře:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

V systému macOS nebo Linux aktivujte prostředí pomocí `source .venv/bin/activate`.
Server čeká na stdin. Připojte moderního hostitele MCP pomocí spustitelného souboru Pythonu z tohoto prostředí a
absolutní cesty k `server.py`.
Diagnostický výstup ponechte na stderr: stdout obsahuje pouze JSON-RPC.
Server zapisuje dodané názvy a čísla do stderr. Používejte necitlivé
ukázkové hodnoty a před sdílením si zkontrolujte protokoly.

## Co se naučíte

Nízkoúrovňový `Server` přijímá `on_list_tools` a `on_call_tool` obslužné funkce,
nikoli zastaralé dekorátory. Zpřístupňuje `add`, `multiply`, `get_greeting`, a
`get_server_info`. Na rozdíl od `MCPServer`musí nízkoúrovňová obslužná funkce ověřit
argumenty; tento příklad ověřuje každé volání podle inzerovaného schématu JSON Schema.
Schéma popisuje očekávané názvy a typy argumentů.
Neplatné argumenty a neznámé nástroje vedou k explicitním chybovým výsledkům.
Například volání `add` s `{"a": 5, "b": 3}` vrací text `8`.

Spusťte [sdílené testy Pythonu](../../../tests/python/README.md) z kořenového adresáře
úložiště. Vyhledají skutečný podřízený proces, zavolají každý nástroj a
ověří metadata moderních výsledků a chyby nepodporovaných verzí.

Vzor implementace: [oficiální příručka k nízkoúrovňovému serveru](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Vyzkoušejte server

Po instalaci sdílených požadavků testů spusťte tento příkaz z kořenového adresáře úložiště
ve stejném prostředí Pythonu:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Vybrané testy by měly projít. Spouštějí vlastní podřízený proces serveru, takže
až skončíte, zastavte server v prvním terminálu.

## Řešení problémů

Pokud se importy nezdaří, aktivujte prostředí obsahující ukázku a sdílené
požadavky testů. Pokud se vyhledávání v systému Windows časově zpožďuje, zkuste nastavit
`PYTHONUNBUFFERED=1` v terminálu testů před opětovným spuštěním příkazu.
V PowerShellu ho nastavte pomocí `$env:PYTHONUNBUFFERED = "1"`.

## Ověřte své znalosti

Co musí tato nízkoúrovňová obslužná funkce udělat s argumenty nástroje? Ověřit je podle
inzerovaného schématu před spuštěním nástroje.

## Shrnutí

Server ověřuje vstupy nástrojů a vyměňuje si zprávy MCP prostřednictvím stdio.

## Co dál

Pokračujte tématem [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->