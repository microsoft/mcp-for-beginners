# Mteja wa kikokotoo cha .NET

Somo hili linalenga [Maalumizi ya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) pamoja na C rasmi# SDK 2.4.1.

Endesha mteja anayeanzisha seva ya kikokotoo ya .NET ya ndani.

## Utajifunza nini

Gundua seva na uite zana yake ya kujumlisha kupitia stdio.

## Mahitaji ya awali

Tumia [SDK ya .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime ya 10.0.15).
Tumia nakala kamili ya hazina na utekeleze amri kutoka kwenye saraka hii.
Pitia [somo la kwanza la mteja](../../README.md).

Mteja hufunga toleo la itifaki `McpClientOptions.ProtocolVersion` kuwa `2026-07-28`, jambo linalozuia kurejea kwenye utaratibu wa zamani wa mawasiliano ya awali. SDK hugundua seva na kutuma metadata ya toleo na uwezo pamoja na kila ombi.

## -1- Jenga seva

Mteja huanzisha seva iliyokusanywa kutoka kwenye mradi wa jirani
[seva](../server/README.md) ; kwa hivyo, ijenge kwanza:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Sakinisha vitegemezi

```bash
dotnet restore
```

## -3- Endesha mfano

```bash
dotnet run
```

Mteja huorodhesha zana ya `add` na kuripoti `Result: Sum 4`. Ujumbe wa kumbukumbu za seva
unaweza pia kuonekana kwenye stderr.

## Jaribio la kiotomatiki

Kutoka kwenye nakala kamili ya hazina, fuata [maelekezo ya majaribio ya .NET](../../../tests/dotnet/README.md). Seti ya majaribio huendesha mteja huyu na hukagua `Result: Sum 4` pamoja na majibu ya itifaki ya seva.

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuanzisha seva, jenga mradi wa jirani wa `server` kama
ilivyoonyeshwa hapo juu na uhakiki toleo la SDK. Kisha endesha mteja kutoka kwenye saraka hii.

## Jipime uelewa wako

Kwa nini ujenge seva kwanza? Mteja huyu huanzisha mkusanyiko wa seva uliokusanywa.

## Muhtasari

Mteja huanzisha seva, hugundua zana yake na kuiita.

## Hatua inayofuata

Endelea na somo la [mteja wa LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->