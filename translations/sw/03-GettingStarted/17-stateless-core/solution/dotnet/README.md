# Kiini kisichohifadhi hali kwa .NET

Somo hili linalenga [Vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jifunze ugunduzi halisi, metadata kwa kila ombi, vishikio vilivyo wazi, na uidhinishaji katika nakala mbalimbali
idhini. Soma [somo na onyo kuhusu utambulisho wa ndani pekee](../../README.md)
kabla ya kuendesha hali ya HTTP.

## Masharti ya awali na usanidi

Tumia .NET SDK 10.0.404 na Python 3.13.17 kwa kitumiaji cha majaribio cha maktaba sanifu.
Katika saraka hii:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` na `ModelContextProtocol.AspNetCore` zimefungwa kwa
2.4.1, zikilenga `net10.0`. Kiwango cha chini cha usaidizi wa SDK ni 2.0.0; sampuli hii hutumia
lengo jipya zaidi la hazina. Ukompilishaji huchukulia maonyo kama makosa.

## Endesha

```powershell
dotnet run --no-build -- --client
```

Tarajia `Discovered 2026-07-28`, majina yote mawili ya zana, na matokeo yenye `guide`.
Mteja hufunga toleo na kutekeleza ugunduzi halisi bila kutumia njia mbadala ya zamani.

Kwa HTTP, acha seva hii ikiendelea kufanya kazi:

```powershell
dotnet run --no-build -- --http
```

Katika kituo kingine:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Tarajia matokeo ya JSON yenye `guide`. Majaribio yanathibitisha kuwa uundaji na
mwendelezo hutumia nakala tofauti. Simamisha seva kwa Ctrl+C.

## Thibitisha

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Tarajia majaribio matano yaliyofaulu na zana mbili zilizoorodheshwa. Majaribio huanzisha na kusimamisha
seva zao wenyewe. Asili ya API na mipaka ya ushahidi imeelezwa katika [somo](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->