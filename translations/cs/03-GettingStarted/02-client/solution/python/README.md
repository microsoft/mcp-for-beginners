# Klient MCP v Pythonu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spusťte klienta, který spustí místní server MCP a komunikuje s ním.

## Co se naučíte

Objevte možnosti serveru, načtěte zdroj a zavolejte nástroj.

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
Klient spustí `server.py` přes stdio pomocí `sys.executable`, objeví
server, vypíše nástroje a zdroje a přečte `greeting://World`a zavolá
`add(1, 7)`. Výsledek nástroje je `{"result": 8}`.
Stdio znamená, že si procesy vyměňují zprávy prostřednictvím standardního vstupu a výstupu;
`sys.executable` označuje interpret Pythonu, který spouští klienta.

## Co se naučíte

`Client(..., mode="2026-07-28")` zabraňuje automatickému návratu k zastaralému
navázání spojení (počáteční výměna při vyjednávání protokolu). Režim připnutí ukládá do mezipaměti
syntetický výsledek zjišťování: hodnotu vytvořenou
lokálně, nikoli přijatou ze serveru. Díky tomu,
`session.discover()` může vrátit výsledek, aniž by kontaktoval server. Klient
výslovně používá `send_discover("2026-07-28")`, ověřuje `DiscoverResult`, a
přebírá vrácený výsledek pro následné požadavky.
Objekty s typovanými výsledky zpřístupňují `.tools`, `.resources`, a `.resource_templates`;
nejde o prosté seznamy.

Z kořenového adresáře repozitáře spusťte
[sdílené testy Pythonu](../../../tests/python/README.md).
Spouštějí také klienta z jiného pracovního adresáře.

Volitelné místní cvičení zaměřené na vyhledávání v kódu najdete v
[vyhledávání kódu přes stdio](./code-lookup/README.md). Ukazuje rozdíl
mezi výběrem složky, oprávněními procesu a zpřístupněním dat modelu.

Zdrojový vzor: [transporty oficiálních klientů SDK](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Řešení problémů

Pokud klient nemůže importovat `mcp`, aktivujte prostředí, ve kterém jste nainstalovali
závislosti. Pokud se zjišťování nezdaří, zkontrolujte chybový výstup a ověřte, zda jsou
soubory klienta a serveru přítomné v tomto adresáři řešení.

## Ověřte si své porozumění

Proč tento klient odesílá explicitní požadavek na zjištění? Samotný režim připnutí může
vrátit syntetický výsledek z mezipaměti místo kontaktování serveru.

## Shrnutí

Klient spustí server, zjistí jeho schopnosti a zavolá nástroj.

## Co dál

Pokračujte s [lekcí klienta LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->