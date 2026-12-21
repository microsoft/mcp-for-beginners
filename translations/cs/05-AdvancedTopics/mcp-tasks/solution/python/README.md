# Úlohy v Pythonu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Povolte `io.modelcontextprotocol/tasks` rozšíření, uložte identifikátor úlohy,
restartujte a dotazujte se na stejný identifikátor, dokud nezískáte výsledek. Nejprve si přečtěte
[přehled lekce](../../README.md) jako první.

## Předpoklady a nastavení

Použijte Python 3.13.17. V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systému macOS/Linuxu aktivujte pomocí `source .venv/bin/activate` místo toho.
Jediným připnutým balíčkem je MCP SDK 2.3.0. SQLite je součástí Pythonu.

## Soubory

| Soubor | K čemu slouží |
| --- | --- |
| `server.py` | Server reportů. `TasksExtension` zajišťuje protokol Tasks a ukládá úlohy do SQLite. |
| `client.py` | Modely Tasks, `TaskClient`, `TasksClientExtension`, a ukázka stdio, která se restartuje uprostřed úlohy. |
| `wire_trace.py` | Spouští server přes Streamable HTTP v paměti se dvěma ukázkovými klienty a zaznamenává komunikaci. |
| `fixtures/wire-trace-2026-07-28.json` | Potvrzený záznam komunikace. |
| `test_tasks.py` | 21 testů, jeden pro každé chování v [lekci](../../README.md#verify-the-behavior). |

## Spuštění

```powershell
python -W error client.py
```

Klient spustí `server.py` třikrát přes stdio. Každý proces serveru
používá stejný soubor SQLite, takže třetí proces může obnovit úlohu, kterou vytvořil druhý
. Klient vypíše zprávu JSON. Porovnejte ji s
[očekávaným výstupem](../../README.md#run-the-lab).

Klient při ukončení smaže svůj adresář se stavem (`.task-state`) při ukončení. Chcete-li zachovat
`tasks.db` a `handle.json` abyste si je mohli prohlédnout, spusťte
`python -W error client.py --keep-state`.

## Kontrola záznamu komunikace

```powershell
python -W error wire_trace.py --check
```

Očekávejte řádek začínající `Checked 8 exchanges` a končící
`every request sent 2026-07-28.` Kontrola také potvrzuje, že každý
`tasks/*` požadavek předával ID své úlohy v `Mcp-Name` hlavičce.

Fixture zaznamenává název a verzi klienta používaného samotným SDK. Po aktualizaci
SDK jej znovu vygenerujte pomocí `python -W error wire_trace.py` a zkontrolujte
diff před potvrzením změn.

## Ověření

```powershell
python -W error -m unittest -v test_tasks
```

Očekávejte 21 úspěšných testů. Většina běží proti serveru Streamable HTTP v paměti
s falešnými hodinami, takže se nikde nečeká a nic nenaslouchá na portu. Test
restartu zavře jeden server a klienta a poté spustí nový server a klienta
se stejným souborem SQLite. Test zdokumentovaného klienta spustí `client.py` jako
podproces.

Stejné testy můžete spustit také pomocí pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Očekávejte `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->