# Příklady samostatných klientů MCP

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tyto samostatné příklady doplňují [tutoriál pro klienta](./README.md).
Vyberte jeden jazyk a podívejte se, jak klient zjišťuje server a volá jeho nástroje.
Příklady nenabízejí všechny stejné operace.

## Co se naučíte

Určit přenos, spustit klienta a prozkoumat výsledky jeho nástrojů.

## Předpoklady

Dokončete lekce [prvního serveru](../01-first-server/README.md) a
[prvního klienta](./README.md) . Nainstalujte běhové prostředí daného jazyka a
závislosti uvedené pro vybraný příklad. Java se připojuje k již
spuštěnému serveru; ostatní příklady spouštějí server přes standardní vstup a
výstup (stdio).

## Dostupní klienti

### 1. Klient Java (`client_example_java.java`)

- **Přenos**: Streamable HTTP
- **Cílový server**: `http://127.0.0.1:8080/mcp`
- **Funkce**:
  - Moderní zjišťování a možnosti serveru
  - Výpis nástrojů
  - Operace kalkulačky (sčítání, odčítání, násobení, dělení, nápověda)
  - Vypíše výsledky nástrojů

**Spuštění::**

Soubor deklaruje `SDKClient` a používá oficiální moderní Java SDK 2.2.0.
Spusťte první server Java a potom z tohoto adresáře zkompilujte tuto samostatnou kopii pomocí Javy 25
a Mavenu 3.9.16. Tento příklad v PowerShellu používá dočasný
výstupní adresář, aniž by nahradil zdrojové soubory řešení:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Po dokončení odstraňte tento konkrétní dočasný adresář.
Výstup obsahuje dostupné nástroje a výsledky operací kalkulačky
a nástroje nápovědy.

### 2. Klient# C# (`client_example_csharp.cs`)

- **Přenos**: stdio (Standardní vstup/výstup)
- **Cílový server**: Zkompilovaný první server .NET, spuštěný pomocí `dotnet`
- **Funkce**:
  - Automatické spuštění serveru přes přenos stdio
  - Výpis nástrojů
  - Nástroj `add` nástroj (C# SDK zveřejňuje metodu `Add` jako `add`)
  - Extrakce textového výsledku z `CallToolResult`

**Spuštění::** použijte .NET SDK 10.0.404. V tomto adresáři sestavte server,
potom vedle příkladu vytvořte konzolový projekt:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Výpis nástrojů a `Add 5 + 3 = Sum 8` se objeví ve výstupu.
Vyberte nový `csharp-example` adresář, abyste nepřepsali existující soubory.

### 3. Klient TypeScript (`client_example_typescript.ts`)

- **Přenos**: stdio (Standardní vstup/výstup)
- **Cílový server**: Server TypeScript z projektu `01-first-server/solution/typescript`
- **Funkce**:
  - Výpis nástrojů a `add` nástroj
  - Výpis a načítání šablon prostředků `greeting://World`
  - Výpis pokynů a `review-code` pokyn
  - Uzavře připojení, aby proces skončil

**Spuštění::** s Node.js 26.14.0 klient spustí server pomocí
`node build/index.js`, proto jej spusťte z projektu TypeScript prvního serveru.
Před kopírováním ověřte, že `src/client_example_typescript.ts` neexistuje:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Výstup obsahuje `Add 5 + 3 = 8`, uvítací prostředek a pokyn ke kontrole.
Kopie zůstane v adresáři `src` projektu prvního serveru.

### 4. Klient Python (`client_example_python.py`)

- **Přenos**: stdio (Standardní vstup/výstup)  
- **Cílový server**: Server Python z projektu `01-first-server/solution/python`
- **Funkce**:
  - Asynchronní/vzor await pro operace
  - Zjišťování nástrojů a nástroje `add` a `subtract` nástroje
  - Výpis a načítání šablon prostředků `greeting://World`

**Spuštění::** v tomto adresáři použijte CPython 3.13.17 a virtuální prostředí
s nainstalovaným MCP Python SDK. Viz
[příručka k prvnímu serveru Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Výstup vypíše nástroje, výsledky sčítání a odčítání a uvítání.
Přesná podoba strukturovaných výsledků závisí na SDK.

## Klíčové rozdíly mezi implementacemi

| Jazyk | Přenos | Spuštění serveru | Provedení | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Externí | Synchronní | Java MCP SDK |
| C## | stdio | Automatické | Asynchronní/await | .NET MCP SDK |
| TypeScript | stdio | Automatické | Asynchronní/await | Node MCP SDK |
| Python | stdio | Automatické | AsyncIO | Python MCP SDK |

## Ověřte své znalosti

Který příklad vyžaduje samostatné spuštění serveru? Klient Java; klienti používající stdio
spouštějí své servery sami.

## Shrnutí

Tito klienti předvádějí zjišťování a volání nástrojů přes HTTP nebo stdio.

## Co dál

Pokračujte na lekci [klienta LLM](../03-llm-client/README.md).

## Řešení potíží

### Běžné problémy

1. **Připojení odmítnuto**: U Javy zkontrolujte server a koncový bod.
2. **Modul nebyl nalezen**: Nainstalujte požadované MCP SDK pro svůj jazyk
3. **Přístup odepřen**: Zkontrolujte oprávnění souborů pro přenos stdio
4. **Nástroj nebyl nalezen**: Ověřte, že server implementuje očekávané nástroje

### Tipy pro ladění

1. **Povolte podrobné protokolování** ve svém MCP SDK
2. **Zkontrolujte protokoly serveru** a vyhledejte chybová hlášení
3. **Ověřte, že názvy a signatury nástrojů** se shodují na straně klienta i serveru
4. **Nejprve otestujte pomocí MCP Inspectoru** a ověřte tak funkčnost serveru

## Související dokumentace

- [Hlavní tutoriál pro klienta](./README.md)
- [Příklady serverů MCP](../01-first-server/README.md)
- [MCP s integrací LLM](../03-llm-client/README.md)
- [Oficiální dokumentace MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->