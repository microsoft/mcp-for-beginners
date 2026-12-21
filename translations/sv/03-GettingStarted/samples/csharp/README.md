# Grundläggande kalkylator-MCP-tjänst

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den officiella C# SDK 2.4.1.

Den här tjänsten tillhandahåller grundläggande kalkylatoroperationer via Model Context Protocol (MCP). Den är utformad som ett enkelt exempel för nybörjare som vill lära sig om MCP-implementationer.

Mer information finns i [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Det här får du lära dig

Anslut en värd till en lokal kalkylator och granska resultatet från ett verktyg.

## Förkunskaper och automatiserade tester

Använd [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (körningsmiljön 10.0.15). Från en fullständig klon av arkivet följer du [testinstruktionerna för .NET](../../tests/dotnet/README.md) för att bygga exemplet och köra aritmetiska enhetstester samt ett strikt `2026-07-28` stdio-röktest.
Läs igenom [lektionen om den första servern](../../01-first-server/README.md).

SDK:t hanterar upptäckt, metadata per begäran och resultatkuvert. Röktestet anropar alla verktyg och verifierar att division med noll returnerar ett verktygsfel.

## Funktioner

Den här kalkylatortjänsten har följande funktioner:

1. **Grundläggande aritmetiska operationer**:
   - Addition av två tal
   - Subtraktion av ett tal från ett annat
   - Multiplikation av två tal
   - Division av ett tal med ett annat (med kontroll av division med noll)

## Konfiguration

Följ [VS Code-lektionen](../../04-vscode/README.md)
för att lägga till en **kommando (stdio)** server. Använd `dotnet run --project` följt av
den absoluta sökvägen till `03-GettingStarted/samples/csharp/src/calculator.csproj`
i din lokala kopia. Om sökvägen innehåller blanksteg ska du omge den med citattecken.

Följande konfiguration som hanteras av redigeraren är avsedd för den föråldrade lokala
harnessen. Dess inmatningsprompt kan inte vidarebefordras till Copilot. Se
[konfigurationsreferensen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
innan du använder den igen.

1. **Konfigurera en äldre MCP-server**:
   - Öppna din arbetsyta i VS Code.
   - Skapa en `.vscode/mcp.json` fil i arbetsytemappen för att konfigurera MCP-servrar. Exempel på konfiguration:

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

   - Du blir ombedd att ange roten för GitHub-arkivet, som kan hämtas från kommandot, `git rev-parse --show-toplevel`.

## Använda tjänsten

Tjänsten exponerar följande API-slutpunkter via MCP-protokollet:

- `add(numberA, numberB)`: Addera två tal
- `subtract(numberA, numberB)`: Subtrahera det andra talet från det första
- `multiply(numberA, numberB)`: Multiplicera två tal
- `divide(numberA, numberB)`: Dividera det första talet med det andra (med kontroll av division med noll)
- `is_prime(number)`: Kontrollera om ett tal är ett primtal

## Testa med Github Copilot Chat i VS Code

1. Prova att skicka en begäran till tjänsten med MCP-protokollet. Du kan till exempel fråga:
   - ”Addera 5 och 3”
   - ”Subtrahera 10 från 4”
   - ”Multiplicera 6 med 7”
   - ”Dividera 8 med 2”
   - ”Är 37854 ett primtal?”
2. Välj den konfigurerade kalkylatorserverns verktyg i Copilot. Granska
   verktygsanropsinformationen och resultatet för att bekräfta att verktyget kördes.


## Containeriserad version

Den föregående lösningen är utmärkt när du har .NET SDK installerat och alla beroenden på plats. Om du däremot vill dela lösningen eller köra den i en annan miljö kan du använda den containeriserade versionen.

1. Starta Docker och kontrollera att det körs.
1. Navigera till mappen från en terminal `03-GettingStarted\samples\csharp\src` 
1. Kör följande för att skapa en lokal Docker-avbildning av kalkylatortjänsten:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Det är valfritt att publicera en avbildning och det kräver ett register och lämplig åtkomst.
Det lokala exemplet kräver ingen uppladdning.

## Använd den Docker-baserade versionen med äldre konfiguration

Följande `servers` och `envFile` exempel hanteras av redigeraren och är inte en
inbyggd Copilot-konfiguration. För en ny Copilot-session lägger du till kommandot
`docker run --rm -i mcp-calculator` med **MCP: Add Server** i stället.

1. I filen `.vscode/mcp.json` ersätter du serverkonfigurationen med följande:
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
   Flaggan `--rm` tar bort containern när den stoppas, medan `-i` håller
   standardindata öppen för MCP-meddelanden. Det sista argumentet är den lokala avbildningen.

## Testa den Docker-baserade versionen

I den äldre konfigurationen som hanteras av redigeraren startar du servern med dess
**Starta** åtgärd. I en Copilot-session använder du i stället det konfigurerade kommandot.
Be sedan kalkylatorn utföra en operation och granska verktygsresultatet.

## Felsökning

Om servern inte startar kontrollerar du projektsökvägen och den valda .NET SDK-versionen.
För containeralternativet kontrollerar du att Docker körs och att den lokala avbildningen
har skapats utan problem.

## Kontrollera dina kunskaper

Varför använder Docker-kommandot `-i`? Det håller standardindata öppen för MCP
meddelanden.

## Sammanfattning

Den lokala kalkylatorn tillhandahåller aritmetik- och primtalskontrollverktyg via stdio.

## Nästa steg

Fortsätt med [din första klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->