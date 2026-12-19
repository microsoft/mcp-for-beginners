# Vícekolová výměna v .NET

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte se `InputRequiredException`, časově omezený chráněný stav a obslužnou rutinu SDK pro
vyžádání informací, která žádá o skutečné rozhodnutí uživatele. Přečtěte si
[hranice identity a opakovaného přehrání](../../README.md#protect-continuation-state).

## Předpoklady a nastavení

Pro standardní testovací nástroj využijte .NET SDK 10.0.404 a Python 3.13.17.
V tomto adresáři:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` a `ModelContextProtocol.AspNetCore` jsou připnuty na verzi
2.4.1, určené pro `net10.0`. Minimální podporovaná verze SDK je 2.0.0; tato ukázka používá
novější cíl tohoto repozitáře. Při kompilaci se upozornění považují za chyby.

## Spusťte

```powershell
dotnet run --no-build -- --client
```

Očekávejte `input_required: original request has ended`. Zadejte `brief` po zobrazení výzvy a poté očekávejte
; poté očekávejte `complete: brief note about MCP`Opakujte s `decline`
nebo `cancel`; očekávejte, že se nezobrazí žádná poznámka. SDK zopakuje stav a další pokus provede až poté, co
obslužná rutina vrátí rozhodnutí uživatele.

V případě HTTP nechte tento server spuštěný:

```powershell
dotnet run --no-build -- --http
```

V jiném terminálu:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Interakce je stejná. Server zastavíte stisknutím Ctrl+C.

## Ověřte

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Očekávejte, že projde pět testů, a také `preview_note` nástroj. Testy spustí a zastaví
vlastní servery. Inspector ověřuje zjišťování; klientské testy SDK ověřují
celý průchod tam a zpět. Viz [zdroje API a důkazy](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->