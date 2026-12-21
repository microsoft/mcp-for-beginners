# Seva ya kwanza ya .NET

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) kwa kutumia C rasmi# SDK 2.4.1.

Endesha seva ya .NET ya ndani inayotoa zana ya kujumlisha.

## Utajifunza nini

Kuanzisha seva kupitia stdio na kukagua zana yake.

## Mahitaji ya awali

Tumia [SDK ya .NET 10 ya 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime ya 10.0.15). Kwa Inspector 2.18.0, sakinisha [Node.js 26.14.0 LTS](https://nodejs.org/).
Endesha amri zilizo hapa chini kutoka kwenye saraka hii.
Pitia [somo la seva ya kwanza](../../README.md).

SDK hushughulikia `server/discover`, metadata ya toleo na uwezo kwa kila ombi, pamoja na `resultType` sehemu. Jaribio la kiotomatiki hubainisha toleo la itifaki ili lisirudi kimyakimya kwenye mchakato wa kupeana mikono wa zamani.

## -1- Sakinisha vitegemezi

```bash
dotnet restore
```

## -2- Endesha mfano

```bash
dotnet run
```

Seva hutumia usafirishaji wa stdio: husubiri mteja kwenye stdin na kuandika ujumbe wake wa kumbukumbu kwenye stderr. Bonyeza `Ctrl+C` ili kuisimamisha.

## -3- Jaribu mfano

Inspector huanzisha nakala yake yenyewe ya seva, kwa hiyo huhitaji kuacha ile ya hatua ya 2 ikiendelea kufanya kazi. Endesha amri ifuatayo:

Jenga kwanza, kisha uzindue seva iliyokusanywa ili urejeshaji wa vifurushi au matokeo ya ujenzi yasiingilie itifaki:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Hii inapaswa kuanzisha seva ya wavuti yenye kiolesura cha kuona kinachokuruhusu kujaribu mfano.

Seva ikiunganishwa, jaribu kuorodhesha zana na uendeshe `add`, ukiweka hoja 2 na 4, unapaswa kuona `Sum 6` kwenye matokeo.

### Kujaribu katika hali ya CLI

Unaweza kuizindua moja kwa moja katika hali ya CLI kwa kuendesha amri ifuatayo:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Orodha inapaswa kujumuisha `add` na hoja zake za nambari kamili `a` na `b`. Majibu kamili
yanajumuisha sehemu za itifaki kama vile `resultType`, `ttlMs`, na
`cacheScope`. Kumbukumbu za seva zinaweza pia kuonekana kwenye stderr.

> [!NOTE]
> C# mbinu inaitwa `Add`, lakini MCP C# SDK huchapisha majina ya zana katika snake_case, kwa hiyo zana inaitwa `add`.

Ili kuita zana, andika:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Matokeo ya zana yanapaswa kuwa na `Sum 3`.

> [!TIP]
> Soma zaidi kuhusu [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Jaribio la kiotomatiki la itifaki

Kutoka kwenye nakala kamili ya hazina, fuata [maagizo ya majaribio ya .NET](../../../tests/dotnet/README.md). Yanajenga seva hii na kukagua ugunduzi, uorodheshaji wa zana, `add`, na kukataa toleo la itifaki lisilotumika.

Ikiwa sajili yako ya npm haina toleo la Inspector lililobainishwa, maagizo ya majaribio yaliyounganishwa
yanaeleza jinsi ya kuijenga kutoka kwenye msimbo chanzo. Hakikisha unatumia
`--protocol-era modern` ili kuepuka chaguo-msingi la zamani la CLI.

## Utatuzi wa matatizo

Ikiwa Inspector haiwezi kuanzisha seva, hakikisha kwamba `dotnet build` imekamilika na
faili ya DLL iliyokusanywa ipo kwenye njia iliyoonyeshwa hapo juu.

## Kagua uelewa wako

Kwa nini ujenge kabla ya kuanzisha Inspector? Kuzindua seva iliyokusanywa huepusha
kuingiza matokeo ya ujenzi kwenye mtiririko wa itifaki ya stdio.

## Muhtasari

Inspector huanzisha seva na kuita zana yake ya kujumlisha kupitia stdio.

## Hatua inayofuata

Endelea na [mteja wako wa kwanza](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->