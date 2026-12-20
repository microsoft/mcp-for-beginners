# Kör det här exemplet

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den officiella C# SDK 2.4.1.

Kör en .NET-klient som ansluter en modell till en lokal kalkylators server.

## Det här får du lära dig

Konvertera MCP-verktyg till verktygsdefinitioner för modellen och kör ett valt verktyg.

## Förkunskaper

> [!NOTE]
> Distribuera en aktiv modell, till exempel `gpt-5.1` i Microsoft Foundry och konfigurera
> dess slutpunkt, API-nyckel och distributionsnamn.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Använd [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (körningsmiljö 10.0.15).
Använd en fullständig klon av kodarkivet och kör kommandona från den här katalogen. Anrop till providern
kan medföra kostnader. Den fasta aritmetikprompten och verktygsdefinitionerna
skickas till modellprovidern. Använd exempel som inte innehåller känslig information om du ändrar dem.
Argument för verktygsanrop skrivs ut, så granska utdata innan du delar dem.

MCP-klienten låser protokollversionen `2026-07-28` så att identifiering och metadata för enskilda förfrågningar inte i tysthet faller tillbaka på en äldre handskakning. OpenAI-klienten anropar modellen direkt; det här exemplet använder inte MCP-sampling som initieras av servern.

## Bygg servern

Klienten startar den kompilerade .NET-servern från `02-client/solution/server`, så bygg den först:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Installera bibliotek

```sh
dotnet restore
```

Det här installerar OpenAI .NET-klienten och Model Context Protocol SDK.

## Kör

```sh
dotnet run
```

Med en modell som väljer `add` verktyget granskar du dess namn och argument och
skriver `y` för att godkänna. Ett avslag eller icke-interaktiv inmatning leder till att åtgärden nekas. Utdata
kan likna följande; modellens val och svar kan variera.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Klienten listar serverns verktyg, skickar deras definitioner till modellen
och skriver ut resultatet när modellen väljer ett verktyg. Det här exemplet skickar inte
verktygsresultatet tillbaka till modellen för ytterligare ett svar.

## Testa utan molnuppgifter

Följ instruktionerna [för .NET-testerna](../../../tests/dotnet/README.md). i en fullständig klon av kodarkivet. Testsviten startar en lokal mock-slutpunkt för modellen, kontrollerar den genererade verktygsdefinitionen och verifierar att ett icke-interaktivt verktygsanrop avvisas. Den gör inga molnanrop och kräver inga autentiseringsuppgifter.

Körning mot Microsoft Foundry kräver autentiseringsuppgifter och en aktiv distribution.
Mocken verifierar inte molnautentisering eller modellens tillgänglighet.

## Felsökning

Om klienten inte kan starta servern kontrollerar du att `dotnet build` har slutförts
i serverkatalogen. Kontrollera slutpunkten, distributionsnamnet
och API-nyckeln i samma terminal vid providerfel. Dela inte nyckeln.

## Kontrollera dina kunskaper

Verifierar den offlinebaserade mocken åtkomst till din molndistribution? Nej. Den testar
klienten och MCP-servern utan att göra något molnanrop.

## Sammanfattning

Klienten tillhandahåller MCP-verktygsdefinitioner till modellen och anropar servern.

## Nästa steg

Fortsätt med [att använda en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->