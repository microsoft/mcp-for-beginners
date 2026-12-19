# Maombi yasiyo na hali na vishikizo vilivyo wazi

Somo hili linazingatia [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Unda kikapu kwenye seva A, kisha ongeza hati kwenye seva B. Lango la kawaida
la round-robin hubadilisha maombi kati ya seva bila uelekezaji wa kudumu. Kikapu ni
data ya programu, si kipindi cha itifaki.

## Malengo ya kujifunza

- Gundua seva kupitia STDIO na uchague toleo la itifaki linalotumika.
- Tuma metadata huru ya ombi na vichwa vinavyolingana vya uelekezaji wa HTTP.
- Pitisha kishikizo kilichoundwa na seva kati ya miito na uidhinishe kila matumizi.
- Badilisha Roots kwa hoja ya hati iliyo kwenye orodha ya zinazoruhusiwa.
- Angalia `resultType`, vidokezo vya akiba ya faragha, na makosa ya toleo katika mawasiliano.

## Mahitaji ya awali

Kamilisha [seva yako ya kwanza](../01-first-server/README.md) na
[mteja wako wa kwanza](../02-client/README.md). Chagua utekelezaji mmoja wa ndani:

| Lugha | Mazingira ya uendeshaji | SDK yenye toleo maalumu | Maelekezo |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Suluhisho la Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Vifurushi vya moduli 2.4.0; adapta ya Node 2.1.2 | [Suluhisho la TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` na ujumuishaji wa ASP.NET Core 2.4.1 | [C# suluhisho](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (API ya kisasa) | [Suluhisho la Java](solution/java/README.md) |
| Rust | Rust 1.100.1, toleo la 2024 | `rmcp` 3.12.1 | [Suluhisho la Rust](solution/rust/README.md) |

Hakuna rasilimali za wingu, API ya modeli, au vitambulisho vya siri vinavyohitajika. Matoleo ya kwanza
thabiti ya SDK yanayosaidia yameorodheshwa kwenye
[jedwali la matoleo ya chini yanayotumika](../../working/mcp-2026-07-28-migration.md#sdk-support).
Sampuli hizi zinaweka matoleo mapya zaidi yanayolengwa na hazishushi hadi
viwango hivyo vya chini. Seva zote tano hupita ukaguzi uleule wa `test_protocol.py` na
`test_transcript.py` wa mawasiliano. Utekelezaji wa Java na Rust unashughulikia ubadilishanaji
wa msingi tu: ugunduzi, kwa kila ombi `_meta`, `-32022`, zilizopangwa `tools/list`,
na kishikizo cha kikapu. Faili zao za README zinaorodhesha mambo ambayo hazishughulikii.

## Endesha zoezi

Katika folda ya suluhisho ulilochagua, fuata amri zake za usanidi. Endesha mteja kwanza:
huanzisha seva halisi ya STDIO na kujaribu ugunduzi, badala ya kudhani kuwa
toleo maalumu la kifurushi linathibitisha uoanifu. Katika hali ya HTTP, anzisha seva kwenye terminal moja
na uendeshe mteja kwa `--url http://127.0.0.1:8017/mcp` kwenye terminal nyingine.

Programu ya HTTP huanzisha visikilizaji viwili huru vya MCP na lango katika
mchakato mmoja. Visikilizaji vyote viwili vinatumia hifadhi ya programu yenye kikomo. Huchapisha:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Mteja huunda kikapu na kupitisha `basket_id` yake isiyotabirika kwa
`add_document` kwa kutumia `document: "guide"`. Matokeo yanajumuisha `guide`; Python pia
huchapisha `Created on A; continued on B` (mpangilio unaweza kubadilishwa).
Majaribio ya itifaki yanathibitisha kuwa uundaji na uendelezaji hufikia
nakala tofauti katika kila lugha.

Kila ombi la HTTP hubeba `Mcp-Method`, `MCP-Protocol-Version`, na, kwa
`tools/call`, `Mcp-Name`. Lango huhifadhi vichwa hivi; SDK huvihakiki
dhidi ya bahasha ya JSON-RPC. Metadata ina toleo la itifaki, uwezo wa mteja,
na taarifa za mteja katika **kila** mwito.

## Mipaka muhimu

> [!WARNING]
> Mifuatano ya umma `Bearer local-alice` na `Bearer local-bob` ni vitambulisho vya
> kufundishia, si uthibitishaji wa matumizi halisi. Mtumiaji yeyote wa ndani anayevijua anaweza
> kuiga mojawapo ya vitambulisho hivyo. Visikilizaji vyote hujifunga kwenye loopback, huwekea Host vikwazo,
> na hukubali vichwa vya Origin vya `http` pekee kwa `localhost` au `127.0.0.1`.
> Origin tupu, zenye muundo usio sahihi na nyingine hukataliwa. Usionyeshe au kupitisha kwa handaki
> vituo hivi.

Mpaka wa mchakato wa STDIO hutoa utambulisho usiobadilika `local-process`.
Wala `clientInfo` wala hoja ya zana haithibitishi utambulisho. Kitambulisho kisichojulikana
cha kufundishia cha HTTP hukataliwa kabla ya kufikia kidhibiti cha SDK.

Kikapu ni cha aliyekiunda, muda wake huisha baada ya dakika tano, na kina
funguo za hati zilizo kwenye orodha ya zinazoruhusiwa pekee. Utambulisho mwingine hauwezi kukitumia. Fikiria
`basket_id` kama tiketi ya kudai, si ufunguo wa kikapu cha mtu mwingine: huiambia
seva ni kikapu gani unachomaanisha, lakini si uthibitisho kwamba unaruhusiwa kukitumia.
Seva hukagua utambulisho wa mwitaji dhidi ya mmiliki wa kikapu katika kila mwito.
`../private.txt`
si njia ya kufungua: ni ufunguo usiojulikana. Kurudia uongezaji hakutengenezi
nakala rudufu. Hifadhi ina vikapu hai visivyozidi 100 na hupotea inapowashwa upya.

Huu **si** mfano wa uhifadhi wa kudumu uliosambazwa: michakato tofauti
ingehitaji hifadhidata ya pamoja yenye uidhinishaji na masasisho ya atomiki. Uundaji wa kishikizo
si idempotent; usiujaribu tena bila tahadhari baada ya jibu lisilo na uhakika.

## Chunguza uoanifu, uhifadhi wa akiba, na hitilafu

Matokeo ya kawaida hubeba `resultType: "complete"`. Ugunduzi/matokeo ya orodha yanaonyesha
vidokezo vya akiba vya SDK; zoezi hili huweka orodha za zana katika `ttlMs: 0`,
`cacheScope: "private"`. Halitekelezi akiba wala kudai
utenganishaji wa matumizi ya akiba. Usishiriki kamwe data iliyohifadhiwa kwenye akiba inayomhusu mwitaji fulani kwa sababu tu jina la
mbinu linalingana.

Majaribio hutuma toleo lisilotumika katika mchakato mpya wa STDIO na kutarajia
`-32022`, kisha huonyesha ombi halali la HTTP baada ya toleo kukataliwa.
Mteja wa Python pia huonyesha moja kwa moja urejeshaji huu wa kusoma pekee.
Majadiliano ya kiotomatiki ya TypeScript yanaruhusu tu `2026-07-28`; C# huweka toleo hilo.
Hakuna inayorudi kimyakimya kwenye handshake ya zamani.

Majaribio hayohayo hukagua mpangilio thabiti wa zana, metadata inayokosekana (`-32602`),
vichwa vilivyotajwa visivyolingana (`-32020`), umiliki wa faragha, funguo za hati
zisizoruhusiwa, uongezaji unaorudiwa, na metadata ya HTTP ya wateja halisi wa SDK.
Kirekodi cha majaribio kisichoingilia hutuma maombi kwa seva halisi za SDK;
hakibadilishi seva ya MCP kwa ya kuiga. Maombi tofauti yaliyogawanywa katika vipande hupitia moja kwa moja
kwenye lango bila kirekodi. Kinapohifadhi ombi kwa muda, lango la TypeScript
huondoa vichwa vya uundaji wa fremu vinavyoingia ili `fetch` iunde fremu kwa hatua inayofuata.

## Inspector na asili ya vyanzo

Tumia amri za Inspector 2.18.0 zilizo kwenye README ya lugha. Chagua hali ya kisasa
waziwazi: chaguo-msingi la Inspector ni la zamani. `tools/list` inapaswa kuonyesha
`create_basket` na `add_document`; `tools/call create_basket` hurejesha kishikizo.
Amri ya Inspector huanzisha mchakato mpya wa STDIO, kwa hiyo kishikizo hakidumu
kati ya miito tofauti ya CLI. Tumia mteja wa SDK au majaribio kwa mtiririko huo.

Vyanzo vya API vinavyotumika:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` na
  `src/mcp/server/mcpserver/server.py`
  ([toleo](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([chanzo](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([chanzo](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Angalia [kanuni za matoleo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
na [rejista ya vipengele vilivyopitwa na wakati](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Matokeo ya uendeshaji yaliyorekodiwa na vikwazo viko kwenye [ripoti ya uhamishaji](../../working/mcp-2026-07-28-migration.md).

## Hatua inayofuata

Endelea na [ingizo la mtumiaji lenye mizunguko mingi ya maombi na majibu](../18-multi-round-trip/README.md),
rudi kwenye [njia ya kujifunza ya moduli](../README.md#your-learning-path), au jifunze kuhusu
[wateja wa watoa huduma wa moja kwa moja](../03-llm-client/README.md) kwa ujumuishaji wa modeli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->