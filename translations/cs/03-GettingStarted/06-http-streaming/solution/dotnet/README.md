# Server .NET Streamable HTTP

Tato lekce odpovídá specifikaci [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) a používá oficiální C# SDK 2.4.1.

Spusťte místní kalkulačkový server přes Streamable HTTP.

## Co se naučíte

Vyhledat a zavolat nástroj pro sčítání na serveru HTTP.

## Předpoklady

Použijte [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) a [Node.js 26.14.0 LTS](https://nodejs.org/) (pro Inspector 2.18.0).
Následující příkazy spusťte z tohoto adresáře.
Projděte si lekci [o Streamable HTTP](../../README.md).

SDK obsluhuje bezstavové požadavky s `server/discover`, metadaty verze a funkcí pro každý požadavek a poli `resultType` Současní klienti HTTP odesílají `Mcp-Method` a při volání nástrojů také `Mcp-Name`; neprobíhá žádné inicializační navázání spojení ani protokolová relace.

## -1- Instalace závislostí

```bash
dotnet restore
```

## -2- Spuštění ukázky

```bash
dotnet run
```

Server se ve výchozím nastavení naváže na `127.0.0.1:3001` a obsluhuje MCP přes Streamable
HTTP na adrese `/mcp`. Výchozí seznam povolených hostitelů povoluje pouze názvy pro loopback a adresy
. Požadavky bez hlavičky `Origin` jsou přijímány; zadaná hlavička
`Origin` se musí přesně shodovat se schématem a autoritou požadavku. Tato místní
ukázka nepoužívá ověřování. Před vzdáleným zpřístupněním přidejte HTTPS a autorizaci a nakonfigurujte
`AllowedHosts` pro název hostitele svého nasazení.

## -3- Testování ukázky

Před spuštěním následujícího příkazu otevřete samostatný terminál, abyste (ověřili, že server stále běží).

Když server běží v jednom terminálu, otevřete další terminál a spusťte následující příkaz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Tím by se měl spustit webový server s vizuálním rozhraním, které vám umožní ukázku otestovat.

> Vyberte **Streamable HTTP** jako typ přenosu a nastavte URL na `http://127.0.0.1:3001/mcp`.

Po připojení serveru: 

- zkuste vypsat nástroje a spustit `add_numbers`, s argumenty 2 a 4 by se ve výsledku mělo zobrazit 6.

> [!NOTE]
> Metoda C# se volá `AddNumbers`; MCP C SDK ji publikuje# v podobě snake_case snake_case jako `add_numbers`.

### Testování v režimu CLI

Můžete jej spustit přímo v režimu CLI následujícím příkazem:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Seznam by měl obsahovat `add_numbers` s celočíselnými vstupy `a` a `b`. Úplné
odpovědi obsahují také `resultType`, `ttlMs`a `cacheScope`.

Nástroj vyvoláte zadáním:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Výsledek nástroje by měl obsahovat `3`.

> [!TIP]
> Další informace o nástroji [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatizovaný test protokolu

V úplné kopii repozitáře postupujte podle [pokynů k testování .NET](../../../tests/dotnet/README.md). Testovací sada ověřuje vyhledání, výpis, `add_numbers`, chyby nepodporované verze, hlavičky metadat HTTP, absenci protokolových relací a odmítnutí nedůvěryhodných originů, neuvedených hostitelů a samostatných streamů GET.

Pokud váš registr npm neobsahuje připnutou verzi Inspectoru, odkazované
pokyny k testování vysvětlují, jak jej sestavit ze zdrojového kódu. Ponechte
`--protocol-era modern` beze změny, abyste se vyhnuli zastaralému výchozímu nastavení CLI.

## Řešení potíží

Pokud se Inspector nemůže připojit, zkontrolujte, že server běží na portu 3001 a
že jste vybrali Streamable HTTP s výše uvedeným koncovým bodem.

## Ověřte své porozumění

Ověřuje tato ukázka na loopbacku volající? Ne. Před vzdáleným zpřístupněním přidejte vhodnou autorizaci
a opatření pro nasazení.

## Shrnutí

Místní server zpracovává volání kalkulačkového nástroje přes Streamable HTTP.

## Co dál

Pokračujte lekcí [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->