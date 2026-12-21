# První server .NET

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálním C# SDK 2.4.1.

Spusťte místní server .NET, který zpřístupňuje nástroj pro sčítání.

## Co se naučíte

Spustit server přes stdio a prohlédnout si jeho nástroj.

## Předpoklady

Použijte [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Pro Inspector 2.18.0 nainstalujte [Node.js 26.14.0 LTS](https://nodejs.org/).
Spusťte níže uvedené příkazy z tohoto adresáře.
Projděte si lekci [prvního serveru](../../README.md).

SDK zajišťuje `server/discover`, metadata verze a schopností pro každý požadavek a `resultType` pole. Automatický test nastavuje verzi protokolu tak, aby nemohlo dojít k tichému přechodu na starší navázání spojení.

## -1- Instalace závislostí

```bash
dotnet restore
```

## -2- Spuštění ukázky

```bash
dotnet run
```

Server používá přenos stdio: čeká na klienta na stdin a zprávy protokolu zapisuje na stderr. Stisknutím `Ctrl+C` jej zastavíte.

## -3- Testování ukázky

Inspector spustí vlastní kopii serveru, takže nemusíte nechávat běžet server z kroku 2. Spusťte následující příkaz:

Nejprve proveďte sestavení a potom spusťte zkompilovaný server, aby obnova balíčků ani výstup sestavení nenarušily protokol:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Tím by se měl spustit webový server s vizuálním rozhraním, které vám umožní ukázku otestovat.

Po připojení serveru zkuste vypsat nástroje a spusťte `add`, s argumenty 2 a 4 by se měl zobrazit výsledek `Sum 6` .

### Testování v režimu CLI

Můžete jej spustit přímo v režimu CLI spuštěním následujícího příkazu:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Seznam by měl obsahovat `add` a jeho celočíselné argumenty `a` a `b`. Úplné
odpovědi obsahují pole protokolu, jako například `resultType`, `ttlMs`a
`cacheScope`. Protokoly serveru se mohou zobrazit také na stderr.

> [!NOTE]
> Metoda C# se nazývá `Add`, ale MCP C# SDK zveřejňuje názvy nástrojů v snake_case, takže se nástroj nazývá `add`.

Chcete-li vyvolat nástroj, zadejte:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Výsledek nástroje by měl obsahovat `Sum 3`.

> [!TIP]
> Další informace o [MCP Inspectoru](https://github.com/modelcontextprotocol/inspector).

### Automatický test protokolu

V úplném klonu repozitáře postupujte podle pokynů [k testování .NET](../../../tests/dotnet/README.md). Sestaví tento server a ověří jeho zjištění, výpis nástrojů, `add`a odmítnutí nepodporované verze protokolu.

Pokud váš registr npm neobsahuje připnutou verzi Inspectoru, v odkazovaných
pokynech k testování najdete informace o sestavení ze zdrojového kódu. Ponechte
`--protocol-era modern` , abyste se vyhnuli zastaralému výchozímu nastavení CLI.

## Řešení problémů

Pokud Inspector nedokáže spustit server, zkontrolujte, zda bylo `dotnet build` dokončeno a zda
zkompilovaná knihovna DLL existuje v cestě uvedené výše.

## Ověřte si své znalosti

Proč před spuštěním Inspectoru provést sestavení? Spuštění zkompilovaného serveru zabrání
zápisu výstupu sestavení do proudu protokolu stdio.

## Shrnutí

Inspector spustí server a zavolá jeho nástroj pro sčítání přes stdio.

## Co dál

Pokračujte lekcí [prvního klienta](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->