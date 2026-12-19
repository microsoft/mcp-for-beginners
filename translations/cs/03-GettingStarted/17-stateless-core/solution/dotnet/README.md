# Bezstavové jádro s .NET

Tato lekce se zaměřuje na specifikaci [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučte se skutečné zjišťování, metadata pro každý požadavek, explicitní handly a
autorizaci napříč replikami. Před spuštěním režimu HTTP si přečtěte [lekci a upozornění, že identita je dostupná pouze lokálně](../../README.md)
.

## Předpoklady a nastavení

Pro standardní testovací spouštěč využijte .NET SDK 10.0.404 a Python 3.13.17.
V tomto adresáři:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` a `ModelContextProtocol.AspNetCore` jsou připnuty k verzi
2.4.1 s cílovou platformou `net10.0`. Minimální podporovaná verze SDK je 2.0.0; tato ukázka používá
novější cílovou verzi repozitáře. Při kompilaci se upozornění považují za chyby.

## Spusťte

```powershell
dotnet run --no-build -- --client
```

Očekávejte `Discovered 2026-07-28`, oba názvy nástrojů a výsledek obsahující `guide`.
Klient připne revizi a provede skutečné zjišťování bez zpětného přechodu na starší způsob.

Pro HTTP ponechte tento server spuštěný:

```powershell
dotnet run --no-build -- --http
```

V jiném terminálu:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Očekávejte výsledek JSON obsahující `guide`. Testy ověřují, že vytvoření a
pokračování používají různé repliky. Server zastavte stisknutím Ctrl+C.

## Ověření

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Očekávejte pět úspěšných testů a dva uvedené nástroje. Testy spouštějí a zastavují vlastní servery. Informace o původu API a omezeních důkazů najdete v
lekci [lekci](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->