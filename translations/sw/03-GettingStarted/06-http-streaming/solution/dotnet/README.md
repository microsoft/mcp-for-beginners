# Seva ya .NET ya Streamable HTTP

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) kwa kutumia C rasmi# SDK 2.4.1.

Endesha seva ya kikokotoo ya ndani kupitia Streamable HTTP.

## Utajifunza nini

Kugundua na kuita zana ya kujumlisha ya seva ya HTTP.

## Mahitaji ya awali

Tumia [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) na [Node.js 26.14.0 LTS](https://nodejs.org/) (kwa Inspector 2.18.0).
Tekeleza amri zilizo hapa chini kutoka saraka hii.
Kagua [somo la Streamable HTTP](../../README.md).

SDK huhudumia maombi yasiyo na hali kwa kutumia `server/discover`, metadata ya toleo na uwezo kwa kila ombi, pamoja na `resultType` sehemu. Wateja wa sasa wa HTTP hutuma `Mcp-Method` na, kwa miito ya zana, `Mcp-Name`; hakuna mazungumzo ya awali ya uanzishaji wala kipindi cha itifaki.

## -1- Sakinisha vitegemezi

```bash
dotnet restore
```

## -2- Endesha mfano

```bash
dotnet run
```

Seva hufungamana na `127.0.0.1:3001` kwa chaguomsingi na huhudumia MCP kupitia Streamable
HTTP katika `/mcp`. Orodha chaguomsingi ya Host inaruhusu majina ya loopback pekee na
anwani. Maombi yasiyo na kichwa cha `Origin` hukubaliwa; kilichotolewa
`Origin` lazima kilingane kabisa na mpango na mamlaka ya ombi. Onyesho hili la ndani
halina uthibitishaji. Ongeza HTTPS na idhini, na usanidi
`AllowedHosts` kwa jina la mpangishi wa utumaji kabla ya kulionyesha kwa mbali.

## -3- Jaribu mfano

Anzisha terminali tofauti kabla ya kutekeleza yaliyo hapa chini ili (uhakikishe seva bado inaendelea).

Seva ikiwa inaendelea katika terminali moja, fungua terminali nyingine na utekeleze amri ifuatayo:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Hii inapaswa kuanzisha seva ya wavuti yenye kiolesura cha kuona kinachokuwezesha kujaribu mfano.

> Chagua **Streamable HTTP** kama aina ya usafirishaji na uweke URL kuwa `http://127.0.0.1:3001/mcp`.

Baada ya seva kuunganishwa: 

- jaribu kuorodhesha zana na utekeleze `add_numbers`, ukiwa na hoja 2 na 4, unapaswa kuona 6 kwenye matokeo.

> [!NOTE]
> C# method inaitwa `AddNumbers`; MCP C# SDK huichapisha katika snake_case kama `add_numbers`.

### Kujaribu katika hali ya CLI

Unaweza kuizindua moja kwa moja katika hali ya CLI kwa kutekeleza amri ifuatayo:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Orodha inapaswa kujumuisha `add_numbers` pamoja na ingizo kamili `a` na `b`. Majibu kamili ya
pia yanajumuisha `resultType`, `ttlMs`, na `cacheScope`.

Ili kuita zana, andika:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Matokeo ya zana yanapaswa kuwa na `3`.

> [!TIP]
> Soma zaidi kuhusu [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Jaribio la itifaki la kiotomatiki

Kutoka kwenye nakala kamili ya hazina, fuata [maelekezo ya majaribio ya .NET](../../../tests/dotnet/README.md). Seti ya majaribio hukagua ugunduzi, uorodheshaji, `add_numbers`, hitilafu za toleo lisilotumika, vichwa vya metadata vya HTTP, kutokuwepo kwa vipindi vya itifaki, na kukataliwa kwa asili zisizoaminika, wapangishi wasiorodheshwa na mitiririko ya GET ya pekee.

Ikiwa sajili yako ya npm haina toleo mahususi la Inspector,
maelekezo ya majaribio yaliyounganishwa yanaeleza jinsi ya kuijenga kutoka kwenye msimbo chanzo. Tumia
`--protocol-era modern` ili kuepuka chaguomsingi ya zamani ya CLI.

## Utatuzi wa matatizo

Ikiwa Inspector haiwezi kuunganishwa, hakikisha seva inaendelea kwenye porti 3001 na
kwamba umechagua Streamable HTTP pamoja na mwisho ulioonyeshwa hapo juu.

## Jipime uelewa wako

Je, onyesho hili la loopback huwathibitisha wapigaji? Hapana. Ongeza idhini inayofaa
na vidhibiti vya utumaji kabla ya kulifanya lipatikane kwa mbali.

## Muhtasari

Seva ya ndani hushughulikia miito ya zana ya kikokotoo kupitia Streamable HTTP.

## Nini kinafuata

Endelea na [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->