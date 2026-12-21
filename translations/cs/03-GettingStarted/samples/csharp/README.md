# Základní kalkulační služba MCP

Tato lekce je určena pro [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) s oficiálním C# SDK 2.4.1.

Tato služba poskytuje základní operace kalkulačky prostřednictvím protokolu Model Context Protocol (MCP). Je navržena jako jednoduchý příklad pro začátečníky, kteří se učí pracovat s implementacemi MCP.

Další informace najdete v [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Co se naučíte

Připojit hostitele k místní kalkulačce a prohlédnout si výsledek nástroje.

## Předpoklady a automatizované testy

Použijte [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). V úplném klonu úložiště postupujte podle [pokynů k testování .NET](../../tests/dotnet/README.md) a sestavte ukázku, spusťte jednotkové testy aritmetických operací a přísný test `2026-07-28` smoke testu stdio.
Projděte si lekci [prvního serveru](../../01-first-server/README.md).

SDK se stará o zjišťování, metadata pro jednotlivé požadavky a obálky výsledků. Smoke test zavolá každý nástroj a ověří, že dělení nulou vrátí chybu nástroje.

## Funkce

Tato kalkulační služba nabízí následující možnosti:

1. **Základní aritmetické operace**:
   - Sčítání dvou čísel
   - Odčítání jednoho čísla od druhého
   - Násobení dvou čísel
   - Dělení jednoho čísla druhým (s kontrolou dělení nulou)

## Konfigurace

V nové relaci Copilotu postupujte podle [lekce pro VS Code](../../04-vscode/README.md)
a přidejte **příkazový (server stdio. Použijte)** následovaný `dotnet run --project` a za ním
absolutní cestu k `03-GettingStarted/samples/csharp/src/calculator.csproj`
ve vašem klonu úložiště. Pokud cesta obsahuje mezery, uzavřete ji do uvozovek.

Následující konfigurace spravovaná editorem je určena pro zastaralý Local
harness. Jeho vstupní výzvu nelze předat Copilotu. Než konfiguraci znovu použijete, přečtěte si
[referenční příručku ke konfiguraci](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
.

1. **Konfigurace staršího serveru MCP**:
   - Otevřete pracovní prostor ve VS Code.
   - Vytvořte `.vscode/mcp.json` soubor ve složce pracovního prostoru a nakonfigurujte v něm servery MCP. Příklad konfigurace:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Budete vyzváni k zadání kořenové složky úložiště GitHub, kterou lze získat pomocí příkazu `git rev-parse --show-toplevel`.

## Použití služby

Služba zpřístupňuje prostřednictvím protokolu MCP následující koncové body API:

- `add(numberA, numberB)`: Sečte dvě čísla
- `subtract(numberA, numberB)`: Odečte druhé číslo od prvního
- `multiply(numberA, numberB)`: Vynásobí dvě čísla
- `divide(numberA, numberB)`: Vydělí první číslo druhým (s kontrolou dělení nulou)
- `is_prime(number)`: Ověří, zda je číslo prvočíslo

## Testování pomocí Github Copilot Chat ve VS Code

1. Zkuste odeslat službě požadavek pomocí protokolu MCP. Můžete například požádat:
   - „Sečti 5 a 3“
   - „Odečti 10 od 4“
   - „Vynásob 6 a 7“
   - „Vyděl 8 dvěma“
   - „Je 37854 prvočíslo?“
2. V Copilotu vyberte nástroje nakonfigurovaného kalkulačního serveru. Prohlédněte si
   podrobnosti volání nástroje a výsledek a ověřte, že se nástroj spustil.


## Kontejnerizovaná verze

Předchozí řešení je skvělé, když máte nainstalované .NET SDK a připravené všechny závislosti. Pokud však chcete řešení sdílet nebo spustit v jiném prostředí, můžete použít kontejnerizovanou verzi.

1. Spusťte Docker a ujistěte se, že běží.
1. V terminálu přejděte do složky `03-GettingStarted\samples\csharp\src` 
1. Chcete-li sestavit místní obraz Dockeru pro kalkulační službu, spusťte:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Publikování obrazu je volitelné a vyžaduje registr a příslušná přístupová oprávnění.
Místní příklad nevyžaduje nahrání.

## Použití verze v Dockeru se starší konfigurací

Následující `servers` a `envFile` příklad spravovaný editorem není
nativní konfigurací Copilotu. V nové relaci Copilotu přidejte příkaz
`docker run --rm -i mcp-calculator` pomocí **MCP: Přidat server** místo toho.

1. V `.vscode/mcp.json` souboru nahraďte konfiguraci serveru následujícím obsahem:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Příznak `--rm` po zastavení kontejner odstraní a `-i` ponechá
   standardní vstup otevřený pro zprávy MCP. Poslední argument je místní obraz.

## Testování verze v Dockeru

Ve starší konfiguraci spravované editorem spusťte server pomocí akce
**Spustit** . V relaci Copilotu místo toho použijte nakonfigurovaný příkaz.
Poté požádejte kalkulačku o provedení operace a prohlédněte si výsledek nástroje.

## Řešení problémů

Pokud se server nespustí, zkontrolujte cestu k projektu a vybrané .NET SDK.
U kontejnerové varianty ověřte, že Docker běží a že místní obraz
byl úspěšně sestaven.

## Ověřte si své znalosti

Proč příkaz Docker používá `-i`? Udržuje standardní vstup otevřený pro zprávy MCP
.

## Shrnutí

Místní kalkulačka zpřístupňuje přes stdio nástroje pro aritmetické operace a ověřování prvočísel.

## Co dál

Pokračujte lekcí [svého prvního klienta](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->