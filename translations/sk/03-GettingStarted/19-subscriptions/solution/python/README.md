# Odbery v Pythone

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Počúvajte zmeny na tabuli, pri každej udalosti znova načítajte údaje a obnovte spojenie, keď server
uzavrie prúd. Prečítajte si [prehľad lekcie](../../README.md) ako prvé.

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS/v systéme Linux aktivujte pomocou `source .venv/bin/activate` namiesto toho.
Jedinou pripnutou závislosťou je MCP SDK 2.3.0.

## Spustenie

```powershell
python -W error client.py
```

Klient sa spustí `server.py` cez stdio, prejde jedným životným cyklom odberu
a vypíše report JSON. Porovnajte ho s
[očakávaným výstupom](../../README.md#run-the-lab).

## Overenie

```powershell
python -W error -m unittest -v test_subscriptions
```

Očakávajte 14 úspešných testov. Väčšina sa pripája priamo k serveru spustenému v procese.
Test straty spojenia namiesto toho spúšťa dispečer JSON-RPC súpravy SDK cez prúdové spojenia v pamäti
a uzavrie výstup servera bez výsledku dokončenia a otvorí nové
spojenie. Overuje `SubscriptionLost`, opätovné prihlásenie na odber, čerstvý stavový snímok
po zmeškanej zmene, žiadne opakovanie udalostí a doručenie nových udalostí.
Testy opakovania smerujú server cez `recording_relay` z
`wire_recorder.py`, zahodia prvú `add_task` odpoveď a zopakujú pokus s aj bez
idempotency kľúča `operation_key`. Test dokumentovaného klienta spúšťa klienta stdio ako
podproces s `--record`, a potom kontroluje zaznamenaný priebeh.

## Zaznamenanie stopy komunikácie

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Ak chcete zaznamenať ľubovoľný server stdio v ľubovoľnom jazyku, umiestnite záznamník pred jeho
príkaz: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Pozrite si [Ako odlíšiť prúd počúvania od prúdu volaní](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->