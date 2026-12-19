# Ingizo la mizunguko mingi ya kwenda na kurudi lenye .NET

Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jifunze kuhusu `InputRequiredException`, hali iliyolindwa yenye muda wa ukomo, na SDK
kidhibiti cha elicitation kinachoomba uamuzi halisi kutoka kwa mtumiaji. Soma
[mipaka ya utambulisho na urudishaji wa ujumbe](../../README.md#protect-continuation-state).

## Masharti ya awali na usanidi

Tumia .NET SDK 10.0.404 na Python 3.13.17 kwa kikimbiza majaribio cha maktaba ya kawaida.
Katika saraka hii:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` na `ModelContextProtocol.AspNetCore` zimebainishwa kuwa
2.4.1, inayolenga `net10.0`. Kiwango cha chini cha usaidizi wa SDK ni 2.0.0; mfano huu unatumia
lengo jipya zaidi la hazina. Ukusanyaji huchukulia maonyo kama makosa.

## Endesha

```powershell
dotnet run --no-build -- --client
```

Tarajia `input_required: original request has ended`. Andika `brief` wakati
unapoombwa, kisha tarajia `complete: brief note about MCP`. Rudia ukitumia `decline`
au `cancel`; tarajia kusiwe na dokezo. SDK hurudisha hali na kujaribu tena tu baada ya
kidhibiti kurudisha uamuzi wa mtumiaji.

Kwa HTTP, iache seva hii ikiendelea kufanya kazi:

```powershell
dotnet run --no-build -- --http
```

Katika terminali nyingine:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Mwingiliano ni uleule. Simamisha seva kwa Ctrl+C.

## Thibitisha

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Tarajia majaribio matano yapite na zana ya `preview_note` Majaribio huwasha na kusimamisha
seva zao wenyewe. Inspector hukagua ugunduzi; majaribio ya mteja wa SDK hujaribu
mzunguko mzima wa kwenda na kurudi. Tazama [vyanzo vya API na ushahidi](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->