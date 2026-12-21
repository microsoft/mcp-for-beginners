# Seva ya kikokotoo kwa ajili ya mteja wa .NET

Somo hili linazingatia [specification ya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) pamoja na SDK rasmi ya C# SDK 2.4.1.

Jenga seva ya kikokotoo inayotumiwa na mteja wa .NET.

## Utajifunza nini

Anzisha seva ya stdio na uiunganishe na mteja mshirika.

## Mahitaji ya awali

Tumia [SDK ya .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (mazingira ya utekelezaji 10.0.15) na nakala kamili ya hazina.
Pitia [somo la kwanza la mteja](../../README.md).

## Jenga na uendeshe

Kutoka kwenye saraka hii:

```shell
dotnet build
dotnet run --no-build
```

Seva husubiri maombi ya stdio na huandika kumbukumbu kwenye stderr. SDK hushughulikia ugunduzi, metadata ya itifaki kwa kila ombi na bahasha za matokeo. Chombo chake `add` hupokea nambari kamili kama hoja `a` na `b`; `a=2, b=4` hurejesha `Sum 6`.

Mteja [msingi](../dotnet/README.md) huanzisha seva iliyojengwa kiotomatiki. Usiache mchakato tofauti wa seva ukiendelea kuiendesha.

## Jaribu

Kutoka kwenye mzizi wa hazina, fuata [maelekezo ya majaribio ya .NET](../../../tests/dotnet/README.md). Mkusanyiko wa majaribio hutumia mteja aliye na ukaguzi mkali `2026-07-28` kugundua seva, kuorodhesha na kuita `add`, na kuthibitisha makosa ya toleo lisilotumika bila kubadilishana salamu za uanzishaji.

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuanzisha seva, endesha `dotnet build` kwenye saraka hii
na uhakikishe kuwa SDK ya .NET 10 ndiyo iliyochaguliwa.

## Jipime

Je, unahitaji mchakato tofauti wa seva kwa ajili ya mteja wa .NET? Hapana. Mteja
huanzisha seva iliyokusanywa kiotomatiki.

## Muhtasari

Mteja mshirika huzindua seva hii iliyokusanywa kama mchakato mdogo.

## Hatua inayofuata

Endesha [mteja msingi wa .NET](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->