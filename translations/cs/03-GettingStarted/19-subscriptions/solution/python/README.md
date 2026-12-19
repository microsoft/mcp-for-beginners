# Odběry v Pythonu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sledujte změny na nástěnce, při každé události znovu načtěte data a obnovte spojení poté, co server
zavře stream. Přečtěte si [přehled lekce](../../README.md) jako první.

## Předpoklady a nastavení

Použijte Python 3.13.17. V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V macOS//Linuxu aktivujte pomocí `source .venv/bin/activate` místo toho.
Jedinou pevně určenou závislostí je MCP SDK 2.3.0.

## Spusťte

```powershell
python -W error client.py
```

Klient se spustí `server.py` přes stdio, projde jedním životním cyklem odběru
a vytiskne JSON report. Porovnejte jej s
[očekávaným výstupem](../../README.md#run-the-lab).

## Ověřte

```powershell
python -W error -m unittest -v test_subscriptions
```

Očekávejte 14 úspěšných testů. Většina se připojuje přímo k serveru běžícímu v procesu.
Test ztráty přenosu naopak spouští dispečer JSON-RPC SDK přes paměťové
streamy, zavře výstup serveru bez výsledku dokončení a otevře nové
Ověřuje `SubscriptionLost`, opětovné naslouchání, nový snímek
po zmeškané změně, žádné přehrání událostí a doručení nových událostí.
Testy opakování směrují server přes `recording_relay` z
`wire_recorder.py`a zahodí první `add_task` odpověď a zkoušejí opakování s daným i bez daného
parametru `operation_key`. Test klienta podle dokumentace spouští klienta stdio jako
podproces se `--record`, pak kontroluje zaznamenanou trasu.

## Zaznamenejte provozní trasu

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Chcete-li zaznamenat libovolný server stdio v jakémkoli jazyce, umístěte záznamník před jeho
příkaz: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Viz [Rozlišujte stream listen od streamu call](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->