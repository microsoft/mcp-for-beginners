# C# kalkylator över HTTP

Den här lektionen följer [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med det officiella C# SDK 2.4.1.

Använd [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(körtidsversion 10.0.15) och en fullständig klon av kodarkivet. Ett SDK är en uppsättning verktyg och
bibliotek för att skapa programvara. Det automatiserade testet använder en hjälpfunktion tillsammans med
modul 03, så det räcker inte att bara kopiera den här katalogen.

Det här är ett alternativ i den [praktiska implementeringslektionen](../../README.md),
som beräknas ta 60–120 minuter, exklusive installation och nedladdningar. Börja med att slutföra
[den första serverlektionen](../../../03-GettingStarted/01-first-server/README.md) lektionen
och lär dig hur du kör ett .NET-projekt.
Du kör kalkylatorn över HTTP, anropar dess verktyg och identifierar vilka
ytterligare skyddsåtgärder som behövs för fjärråtkomst.

Till skillnad från en server som startas via standard in/utdata (`stdio`), lyssnar det här exemplet
lokalt via HTTP. En nätverkstransport gör inte i sig en server
säker att exponera på distans.

Projektet `src/Calculator` återanvänder den tidigare exempelappens aritmetikverktyg
och lägger till `next_five_prime_numbers`. Den använder `ModelContextProtocol.AspNetCore`
för att hantera HTTP-förfrågningar. Hjälpfunktionen för primtal är privat i stället för
att exponeras som ett verktyg. Primtalsverktyget godtar starttal upp till 1 000 000;
större värden ger ett verktygsfel. Negativa indata startar sökningen vid 2.
Varje förfrågan kontrollerar högst 1 000 kandidater och stöder avbrytning, så
extrema indata inte kan orsaka en obegränsad sökning.

Aspire [Aspire](https://aspire.dev/get-started/what-is-aspire/) projekten
samordnar den lokala servern och tillhandahåller en instrumentpanel. Aspire krävs inte
för att köra kalkylatorn direkt.

Med hjälp av upptäckt kan en klient ta reda på vilka funktioner servern stöder. SDK:t hanterar
upptäckt och oberoende förfrågningar: varje förfrågan innehåller protokolldetaljer och
de HTTP `Mcp-Method`/`Mcp-Name` -huvuden som krävs. Ett huvud är information
som bifogas en HTTP-förfrågan. Det aktuella protokollet upprättar ingen
session på anslutningsnivå.

## Bygg och testa utan Azure

Från kodarkivets rotkatalog:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testerna kontrollerar aritmetiken och använder en officiell SDK-klient via HTTP på loopback-adressen,
så kommunikationen stannar på din dator. De upptäcker servern, listar och anropar alla
verktyg samt kontrollerar fel och HTTP-huvuden. De kontrollerar även cachefält, som
anger om en klient får återanvända ett resultat. Servern exponerar inte
resurser eller promptar.

Testsviten startar `Calculator` direkt och startar sedan Aspire AppHost och
upprepar kontrollerna via den tilldelade HTTP-adressen.

Om du använder ett portabelt SDK anger du `DOTNET_HOST_PATH` dess körbara fil som `DOTNET_ROOT` installationskatalogen och lägger till den katalogen i början av den aktuella processens `PATH`. Aspires underordnade processer anropar `dotnet`; `DOTNET_ROOT` ensamt väljer inte SDK:ts körbara fil. Ändra inte inställningen för hela `PATH`.

Förväntad sammanfattning:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Om du vill köra enbart kalkylatorn utan Aspire använder du det här kommandot från den här katalogen:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Standardadressen är `http://127.0.0.1:5058/mcp`. Servern godtar endast
konfigurerade lokala värdnamn och adresser. Ett `Origin` huvud identifierar
schemat, värden och porten för sidan som startade en webbläsarförfrågan. En förfrågan
kan utelämna `Origin`; om den skickar ett sådant måste det stämma överens med förfrågans schema och
adress. Det här är en lokal demo utan autentisering. Lägg till
auktorisering och
en lämplig policy för ursprung. Ange `AllowedHosts` till värdnamnet för din driftsättning
i stället för `*`.

Låt terminalen vara öppen medan du testar och tryck på Ctrl+C för att stoppa servern. Om
porten används stoppar du den andra processen eller konfigurerar en annan
loopback-port och använder sedan samma port i klienten. Om bygget rapporterar
ett SDK-fel kontrollerar du `dotnet --list-sdks` att rätt SDK finns.

## Starta servern lokalt

1. Gå till katalogen `04-PracticalImplementation/samples/csharp` i en terminal.
1. Kör följande kommando för att starta servern:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profilen `http` kräver inget HTTPS-certifikat. Om du i stället vill använda standardprofilen `https` måste du först lita på .NET-utvecklingscertifikatet med `dotnet dev-certs https --trust`.

1. Öppna Aspire-instrumentpanelen med inloggningslänken som skrivs ut i terminalen.
   I listan **Resources** noterar du slutpunktsadressen för `calc-mcp`. Porten
   kan skilja sig från den fristående serverns port.

   ![Skärmbild av Aspire-instrumentpanelen som visar den körande kalkylatorn och dess slutpunkt.](../../../../../translated_images/sv/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testa Streamable HTTP med MCP Inspector

Använd [Node.js 26.14.0](https://nodejs.org/) och den
[källbyggda Inspector CLI](../../README.md#inspector-cli-setup). När den
fristående kalkylatorn körs öppnar du en andra PowerShell-terminal, anger
`INSPECTOR_CLI` enligt beskrivningen i den konfigurationen och kör:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Listan innehåller fem verktyg; anropet av primtalsverktyget returnerar `[11,13,17,19,23]`.
Använd instrumentpanelens faktiska slutpunkt och lägg till `/mcp` om du testar Aspire
i stället. Om anslutningen misslyckas kontrollerar du att servern körs och att
porten stämmer.

## Testa med GitHub Copilot Chat i VS Code

När den fristående servern körs väljer du Copilot-hanteraren i VS Code.
Kör **Chat: Open Customizations**, välj **MCP Servers**, och sedan **Add Server**.
Välj en HTTP-server och ange `http://127.0.0.1:5058/mcp`. Välj
arbetsytsroten `.mcp.json` som mål när alternativet visas, eller **Global** >
**Copilot Global** för din personliga konfiguration.

Du kan också lägga till följande post i objektet `mcpServers` i arbetsytans rotkatalog
`.mcp.json` eller i Copilot-användarkonfigurationen. Behåll eventuella befintliga poster;
se [konfigurationsreferensen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
för information om filplatser och konfiguration:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

Det äldre `.vscode/mcp.json` använder det editorhanterade `servers` formatet för
lokal kompatibilitet; definitioner som uppfyller kraven kan vidarebefordras till Copilot, men
Copilot-hanteraren läser inte den filen direkt.

Be i chatten om ”3 primtal efter 6780” och godkänn verktygsanropet om du
ombeds göra det. Kontrollera de returnerade värdena: verktyget returnerar fem primtal, så
assistenten måste välja de tre första. Om verktyget inte är tillgängligt kontrollerar du att
servern körs och granskar serverns status under **MCP Servers**.
Att bara lägga till en konfiguration bekräftar inte att ett verktygsanrop fungerar.
Du kan också be om sju primtal efter 111 eller fråga hur 24 godisbitar kan
fördelas lika mellan tre barn och kontrollera vilka verktyg assistenten använder.

## Överväg driftsättning i Azure

De lokala testerna driftsätter inte till Azure och testar inte anrop till aktiva molntjänster. Driftsättning
kan medföra kostnader. Konfigurera auktorisering innan du gör den här demon offentligt
tillgänglig och verifiera molnbeteendet separat.

Den medföljande `azure.yaml` beskriver en driftsättning till Azure Container Apps, men
det lokala exemplet tillhandahåller inte fjärrautentisering eller auktorisering.
Publicera det inte som det är och använd inte en exempeladress för driftsättning som din egen. Följ
den [checklista för fjärrdriftsättning](../../README.md#secure-a-remote-deployment),
för att konfigurera och verifiera åtkomstkontroller samt ordna resursrensning innan
du etablerar resurser.

## Vad händer härnäst?

**Kontrollera:** Ger en HTTP-adress en anropare behörighet att använda dessa verktyg? Nej.
HTTP överför förfrågningarna; en server som är tillgänglig på distans måste också
autentisera anropare och auktorisera deras åtgärder.

HTTP-servern exponerar aritmetikverktyg lokalt; HTTP i sig skyddar dem inte
för fjärranvändare. Gå tillbaka till [lektionsövningen](../../README.md#exercise)
eller fortsätt till [bästa praxis](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->