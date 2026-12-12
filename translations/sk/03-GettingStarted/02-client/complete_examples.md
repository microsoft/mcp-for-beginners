# Samostatné príklady klientov MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tieto samostatné príklady dopĺňajú [tutoriál pre klienta](./README.md).
Vyberte si jeden jazyk a pozrite sa, ako klient vyhľadá server a zavolá jeho nástroje.
Jednotlivé príklady neponúkajú rovnaké operácie.

## Čo sa naučíte

Určiť transport, spustiť klienta a preskúmať výsledky jeho nástrojov.

## Predpoklady

Dokončite lekcie [prvý server](../01-first-server/README.md) a
[prvý klient](./README.md) . Nainštalujte runtime daného jazyka a
závislosti uvedené pre vybraný príklad. Java sa pripája k už
spustenému serveru; ostatné príklady spúšťajú svoj server cez štandardný vstup a
výstup (stdio).

## Dostupní klienti

### 1. Klient Java (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Cieľový server**: `http://127.0.0.1:8080/mcp`
- **Funkcie**:
  - Moderné vyhľadávanie a možnosti servera
  - Zoznam nástrojov
  - Operácie kalkulačky (sčítanie, odčítanie, násobenie, delenie, pomoc)
  - Vypíše výsledky nástrojov

**Spustenie:**

Súbor deklaruje `SDKClient` a používa oficiálne moderné Java SDK 2.2.0.
Spustite prvý server Java a potom z tohto priečinka skompilujte túto samostatnú kópiu pomocou Java 25
a Maven 3.9.16. Tento príklad v PowerShelli používa dočasný
výstupný priečinok bez prepísania zdrojového kódu riešenia:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Po dokončení odstráňte tento konkrétny dočasný priečinok.
Výstup obsahuje dostupné nástroje a výsledky operácií
kalkulačky a nástroja pomoci.

### 2. C# Klient (`client_example_csharp.cs`)

- **Transport**: stdio (štandardný vstup/výstup)
- **Cieľový server**: Skompilovaný server .NET z lekcie prvého servera, spustený pomocou `dotnet`
- **Funkcie**:
  - Automatické spustenie servera cez transport stdio
  - Zoznam nástrojov
  - Nástroj `add` nástroj (ktorý C# SDK zverejňuje metódu `Add` ako `add`)
  - Extrahovanie textového výsledku z `CallToolResult`

**Spustenie:** použite .NET SDK 10.0.404. Z tohto priečinka zostavte server,
a potom vytvorte vedľa príkladu konzolový projekt:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Zoznam nástrojov a `Add 5 + 3 = Sum 8` sa zobrazia vo výstupe.
Vyberte nový `csharp-example` priečinok, aby ste neprepísali existujúce súbory.

### 3. Klient TypeScript (`client_example_typescript.ts`)

- **Transport**: stdio (štandardný vstup/výstup)
- **Cieľový server**: Server TypeScript z projektu `01-first-server/solution/typescript`
- **Funkcie**:
  - Zoznam nástrojov a nástroj `add` nástroj
  - Zoznam šablón zdrojov a ich čítanie `greeting://World`
  - Zoznam pokynov a pokyn `review-code` pokyn
  - Zatvorí pripojenie, aby sa proces ukončil

**Spustenie:** s Node.js 26.14.0 klient spustí server pomocou
`node build/index.js`, preto ho spúšťajte z projektu TypeScript first-server.
Skontrolujte, či `src/client_example_typescript.ts` neexistuje, ešte pred kopírovaním:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Výstup obsahuje `Add 5 + 3 = 8`, uvítací zdroj a pokyn na kontrolu.
Kópia zostane v priečinku projektu `src` first-server.

### 4. Klient Python (`client_example_python.py`)

- **Transport**: stdio (štandardný vstup/výstup)  
- **Cieľový server**: Server Python z projektu `01-first-server/solution/python`
- **Funkcie**:
  - Asynchrónny vzor/await pre operácie
  - Vyhľadávanie nástrojov a `add` a `subtract` nástroje
  - Zoznam šablón zdrojov a ich čítanie `greeting://World`

**Spustenie:** z tohto priečinka použite CPython 3.13.17 a virtuálne prostredie
s nainštalovaným MCP Python SDK. Pozrite si
[príručku Python first-server](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Výstup obsahuje zoznam nástrojov, výsledky sčítania a odčítania a uvítaciu správu.
Presná reprezentácia štruktúrovaných výsledkov závisí od SDK.

## Kľúčové rozdiely medzi implementáciami

| Jazyk | Transport | Spustenie servera | Vykonávanie | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Externé | Synchrónne | Java MCP SDK |
| C## | stdio | Automatické | Asynchrónne/await | .NET MCP SDK |
| TypeScript | stdio | Automatické | Asynchrónne/await | Node MCP SDK |
| Python | stdio | Automatické | AsyncIO | Python MCP SDK |

## Overte si porozumenie

Ktorý príklad vyžaduje samostatné spustenie servera? Klient Java; klienti používajúci stdio
spúšťajú svoje servery.

## Zhrnutie

Tieto klienti demonštrujú vyhľadávanie a volanie nástrojov cez HTTP alebo stdio.

## Čo ďalej

Pokračujte na lekciu [klienta LLM](../03-llm-client/README.md).

## Riešenie problémov

### Bežné problémy

1. **Pripojenie odmietnuté**: V prípade Javy skontrolujte server a koncový bod.
2. **Modul sa nenašiel**: Nainštalujte požadované MCP SDK pre svoj jazyk
3. **Prístup zamietnutý**: Skontrolujte oprávnenia súborov pre transport stdio
4. **Nástroj sa nenašiel**: Overte, či server implementuje očakávané nástroje

### Tipy na ladenie

1. **Povoľte podrobné protokolovanie** vo svojom MCP SDK
2. **Skontrolujte protokoly servera** a vyhľadajte chybové hlásenia
3. **Overte, či sa názvy a signatúry nástrojov** zhodujú na strane klienta aj servera
4. **Najprv otestujte pomocou MCP Inspector** a overte funkčnosť servera

## Súvisiaca dokumentácia

- [Hlavný tutoriál pre klienta](./README.md)
- [Príklady serverov MCP](../01-first-server/README.md)
- [MCP s integráciou LLM](../03-llm-client/README.md)
- [Oficiálna dokumentácia MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->