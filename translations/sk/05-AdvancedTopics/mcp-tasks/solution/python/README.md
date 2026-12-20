# Úlohy v Pythone

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zapnite si `io.modelcontextprotocol/tasks` rozšírenie, uložte identifikátor úlohy,
reštartujte a zisťujte stav toho istého identifikátora až do získania výsledku. Najprv si prečítajte
[prehľad lekcie](../../README.md) najprv.

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS/Linuxe aktivujte pomocou `source .venv/bin/activate` namiesto toho.
Jedinou pripnutou závislosťou je MCP SDK 2.3.0. SQLite je súčasťou Pythonu.

## Súbory

| Súbor | Funkcia |
| --- | --- |
| `server.py` | Reportovací server. `TasksExtension` sprístupňuje protokol Tasks a ukladá úlohy do SQLite. |
| `client.py` | Modely Tasks, `TaskClient`, `TasksClientExtension`a ukážku stdio, ktorá sa reštartuje uprostred úlohy. |
| `wire_trace.py` | Spúšťa server cez Streamable HTTP v pamäti s dvoma ukážkovými klientmi a zaznamenáva komunikáciu. |
| `fixtures/wire-trace-2026-07-28.json` | Zaznamenaný protokolový výpis. |
| `test_tasks.py` | 21 testov, po jednom pre každé správanie v [lekcii](../../README.md#verify-the-behavior). |

## Spustenie

```powershell
python -W error client.py
```

Klient spustí `server.py` trikrát cez stdio. Každý proces servera
používa ten istý súbor SQLite, takže tretí proces môže pokračovať v úlohe, ktorú druhý
vytvoril. Klient vypíše správu JSON. Porovnajte ju s
[očakávaným výstupom](../../README.md#run-the-lab).

Klient pri ukončení odstráni svoj stavový adresár. Ak chcete zachovať (`.task-state`) a
`tasks.db` aby ste si ich mohli prezrieť, spustite `handle.json` ich
`python -W error client.py --keep-state`.

## Kontrola protokolového výpisu

```powershell
python -W error wire_trace.py --check
```

Očakávajte riadok, ktorý začína na `Checked 8 exchanges` a končí na
`every request sent 2026-07-28.` Kontrola tiež potvrdzuje, že každá
`tasks/*` požiadavka obsahovala ID úlohy v `Mcp-Name` hlavičke.

Testovací súbor zaznamenáva vlastný názov a verziu klienta SDK. Po aktualizácii
SDK ho znova vygenerujte pomocou `python -W error wire_trace.py` a pred potvrdením si skontrolujte
rozdiely.

## Overenie

```powershell
python -W error -m unittest -v test_tasks
```

Očakávajte 21 úspešných testov. Väčšina sa spúšťa oproti serveru Streamable HTTP v pamäti
s falošnými hodinami, takže nič nečaká a nič nepočúva na porte. Test
reštartu zatvorí jeden server a klienta, potom spustí nový server a klienta
s tým istým súborom SQLite. Test zdokumentovaného klienta spúšťa `client.py` ako
podproces.

Rovnaké testy môžete spustiť aj pomocou pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Očakávajte `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->