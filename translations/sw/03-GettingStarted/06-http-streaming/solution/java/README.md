# Tiririsha maendeleo ya ukokotoaji wa MCP kupitia HTTP

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha seva na mteja wa Java wanaotiririsha maendeleo ya ukokotoaji kupitia HTTP.

## Mahitaji ya awali

Tumia Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 na MCP Java SDK 2.2.0.
Pitia [somo la Streamable HTTP](../../README.md) kwanza.

## Utajifunza nini

- Fichua hesabu kama zana halisi ya MCP kupitia Streamable HTTP.
- Tuma arifa za maendeleo kabla ya ukokotoaji kukamilika.
- Tumia SDK rasmi kupokea maendeleo yanayotiririshwa na matokeo ya mwisho.
- Rejesha hitilafu za zana zilizo wazi kwa shughuli zisizo sahihi.

**Dokezo kuhusu toleo la zamani:** Onyesho la awali lisilo rasmi la `GET /calculate` SSE lime
badilishwa na `POST /mcp`. SSE bado hutumika kuweka fremu kwenye jibu la POST linalotiririshwa; si
usafirishaji tofauti wa zamani wala muunganisho wa GET unaoweza kurejeshwa.

## Usanidi

Katika `calculator-server` saraka:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Seva husikiliza kwenye `127.0.0.1:8080` na huruhusu vichwa vya Host na Origin vya loopback pekee
. Haihitaji kipindi wala mabadilishano ya uanzishaji.
Mfano huu wa ndani hauna uthibitishaji; usiuweke wazi kwa umma.

Katika terminali nyingine, kutoka `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Kwenye macOS na Linux, tumia `/` katika njia za JAR.

## Jinsi utiririshaji unavyofanya kazi

`CalculatorController.calculate` ni `@McpTool` mbinu. Kigezo chake
`McpSyncNotifier` huiambia Spring AI itiririshe jibu.
`notifier.progress` hutuma arifa za maendeleo kabla zana haijarejesha
matokeo ya mwisho ya MCP. SDK hushughulikia uwekaji wa fremu za HTTP na metadata ya ombi.

Mteja hugundua seva na kuita:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Utaona `Calculating: 7.0 mul 5.0`, `Calculation complete`, na matokeo ya mwisho ya
zana yenye `35.0`. Kila matokeo yana `resultType`.

## Shughuli na hitilafu

Zana ya `calculate` inahitajia thamani ya nambari kwa `a`, thamani ya nambari kwa `b`, na thamani ya `op` aina ya mfuatano wa maandishi:
`add`, `sub`, `mul`, au `div`. Kugawanya kwa sufuri na shughuli zisizojulikana husababisha
hitilafu za zana badala ya matokeo yenye mafanikio ya `NaN`.

## Majaribio

`mvn clean verify` ndani ya seva huanzisha mlango wa ndani wa nasibu na kuendesha mteja wa
SDK rasmi. Hupima ugunduzi, orodha ya zana, shughuli zote nne,
matukio ya maendeleo kwa mpangilio, hali za hitilafu na orodha tupu za rasilimali/na vidokezo.
Hakuna vitambulisho vya kuingia au huduma za nje zinazohitajika.

Seva ikiwa inaendelea kufanya kazi, kagua zana kutoka kwenye mstari wa amri:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Kutumia enzi bayana ya itifaki huepusha chaguo-msingi la zamani la Inspector kwa
lengwa. Maudhui ya mwisho ya zana ni `35.0`.

Mteja hutumia `127.0.0.1:8080` kama endpoint yake isiyobadilika. Ikiwa mlango wa 8080 ume
kataliwa na unamiliki huduma nyingine inayoutumia, isimamishe kisha uanzishe seva. Simamisha
programu kwa kubonyeza Ctrl+C katika terminali zilipoanzishwa.

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuunganisha, hakikisha seva inaendelea kufanya kazi kwenye
`127.0.0.1:8080`. Ikiwa amri za Maven hazipatikani, sakinisha Maven 3.9.16 na
hakikisha iko kwenye njia yako.

## Jipime uelewa wako

Mteja hupokea arifa za maendeleo lini? Wakati wa ombi,
kabla ya matokeo ya mwisho ya zana.

## Muhtasari

Seva hutiririsha arifa za maendeleo kabla ya kurejesha matokeo ya zana.

## Hatua inayofuata

Endelea na [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->