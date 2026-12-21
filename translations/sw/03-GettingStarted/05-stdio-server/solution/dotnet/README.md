# Seva ya MCP stdio - suluhisho la .NET

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) pamoja na C rasmi# SDK 2.4.1.

## Muhtasari

Suluhisho hili huwasiliana kupitia ingizo na towe la kawaida badala ya kufungua kisikilizaji cha HTTP. SDK hutekeleza ugunduzi, metadata ya toleo na uwezo kwa kila ombi, na `resultType` sehemu.

## Utakachojifunza

Anzisha seva ya stdio na ukague zana zake nne.

## Mahitaji ya awali

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) kwa Inspector 2.18.0
- Uelewa wa msingi wa uingizaji wa utegemezi wa .NET
- Pitia [somo la stdio](../../README.md).

## Maagizo ya usanidi

Tekeleza amri hizi ukiwa kwenye saraka hii.

### Hatua ya 1: Rejesha vitegemezi

```bash
dotnet restore
```

### Hatua ya 2: Jenga mradi

```bash
dotnet build
```

## Kuendesha seva

Seva ya stdio huendeshwa tofauti na seva ya zamani inayotumia HTTP. Badala ya kuanzisha seva ya wavuti, huwasiliana kupitia stdin/stdout:

```bash
dotnet run
```

**Muhimu**: Seva itaonekana kana kwamba imekwama - hili ni la kawaida! Inasubiri ujumbe wa JSON-RPC kutoka stdin.
Seva huandika majina na nambari zilizotolewa kwenye stderr. Tumia mifano isiyo na taarifa nyeti
na ukague kumbukumbu kabla ya kuzishiriki.

## Kujaribu seva

Kwa ukaguzi wa kiotomatiki, fuata [maagizo ya majaribio ya .NET](../../../tests/dotnet/README.md) kutoka kwenye nakala kamili ya hazina. Yanaweka toleo la itifaki `2026-07-28` na kujaribu ugunduzi pamoja na zana zote nne.

### Mbinu ya 1: Kutumia MCP Inspector (Inapendekezwa)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Hii itafanya yafuatayo:
1. Kuanzisha seva yako kama mchakato mdogo
2. Kufungua kiolesura cha wavuti kwa ajili ya majaribio
3. Kukuwezesha kujaribu zana zote za seva kwa maingiliano

### Mbinu ya 2: Kujaribu moja kwa moja kupitia mstari wa amri

Orodhesha zana bila kufungua kiolesura shirikishi:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Ikiwa sajili yako ya npm haina toleo maalum la Inspector,
[maagizo ya majaribio ya .NET](../../../tests/dotnet/README.md) yanaeleza jinsi ya
kuijenga kutoka kwenye msimbo chanzo. Hifadhi `--protocol-era modern` ili kuepuka chaguomsingi ya zamani ya CLI
ya kawaida.

### Zana zinazopatikana

Seva hutoa zana hizi:

- **add_numbers(a, b)**: Jumlisha nambari mbili
- **multiply_numbers(a, b)**: Zidisha nambari mbili
- **get_greeting(name)**: Tengeneza salamu ya kibinafsi
- **get_server_info()**: Pata taarifa kuhusu seva

Mbinu za C# huitwa `AddNumbers`, `MultiplyNumbers`, na kadhalika; SDK ya MCP C# huzichapisha katika snake_case, kwa hiyo tumia majina haya unapozitumia zana.

### Kujaribu kwa kutumia Claude Desktop

Ili kutumia seva hii na Claude Desktop, ongeza usanidi huu kwenye `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Jenga kwanza, kisha utumie njia kamili ya DLL iliyokusanywa, kwa sababu Claude
Desktop haiwashi seva kutoka kwenye folda hii. Hili pia huweka matokeo ya ujenzi
nje ya mtiririko wa itifaki ya stdio.

## Muundo wa mradi

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Chaguo la usafirishaji

Programu hii ya kiweko hutumia `Host.CreateApplicationBuilder()` na `WithStdioServerTransport()`. Kwa huduma ya mtandao, tumia mfano tofauti wa [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), unaotumia ASP.NET Core na `app.MapMcp()`.

**Dokezo kuhusu ya zamani:** HTTP+SSE imepitwa na wakati. Streamable HTTP bado inaungwa mkono; si usafirishaji sawa na mbinu ya HTTP+SSE iliyopitwa na wakati.

## Vipengele vya uendelezaji

- **Uingizaji wa Utegemezi**: Usaidizi kamili wa DI kwa huduma na ukataji kumbukumbu
- **Ukataji Kumbukumbu Uliopangwa**: Ukataji kumbukumbu unaofaa kwenye stderr kwa kutumia `ILogger<T>`
- **Sifa za Zana**: Ufafanuzi safi wa zana kwa kutumia `[McpServerTool]` sifa
- **Usaidizi wa Async**: Zana zote zinaunga mkono shughuli za async
- **Ushughulikiaji wa Hitilafu**: Ushughulikiaji wa hitilafu na ukataji kumbukumbu unaofanyika kwa utaratibu

## Vidokezo vya uendelezaji

- Tumia `ILogger` kwa ajili ya ukataji kumbukumbu (usiandike moja kwa moja kwenye stdout kamwe)
- Jenga kwa kutumia `dotnet build` kabla ya kujaribu
- Jaribu kwa Inspector ili utatue hitilafu kwa kuona
- Ukataji kumbukumbu wote huenda kwenye stderr: `Program.cs` huweka `LogToStandardErrorThreshold = LogLevel.Trace` kwenye kirekodi kumbukumbu cha kiweko, ambacho lengwa lake chaguomsingi ni stdout
- Seva hushughulikia ishara za kuzima kwa utaratibu

Suluhisho hili linaonyesha usafirishaji wa stdio kwa kutumia .NET na MCP ya sasa
specification.

## Utatuzi wa matatizo

Ikiwa Inspector haiwezi kuwasha seva, hakikisha kwamba `dotnet build` imekamilika na
DLL iliyokusanywa ipo kwenye njia iliyoonyeshwa hapo juu.

## Pima uelewa wako

Kwa nini kumbukumbu za seva zinapaswa kwenda kwenye stderr? Stdout hubeba ujumbe wa MCP kwenda kwa mteja.

## Muhtasari

Seva hushughulikia miito ya zana kupitia stdio bila kufungua mlango wa HTTP.

## Kinachofuata

Endelea na [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->