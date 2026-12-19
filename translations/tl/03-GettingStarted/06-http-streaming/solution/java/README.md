# I-stream ang progreso ng pagkalkula ng MCP sa HTTP

Para sa araling ito, gamitin ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng Java server at client na nag-i-stream ng progreso ng pagkalkula sa HTTP.

## Mga kailangan

Gamitin ang Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 at MCP Java SDK 2.2.0.
Pag-aralan muna ang [aralin tungkol sa Streamable HTTP](../../README.md) .

## Matututuhan mo

- Ilantad ang arithmetic bilang tunay na MCP tool sa Streamable HTTP.
- Magpadala ng mga abiso sa progreso bago matapos ang pagkalkula.
- Gamitin ang opisyal na SDK para matanggap ang naka-stream na progreso at pinal na resulta.
- Magbalik ng mga tahasang error ng tool para sa mga di-wastong operasyon.

**Paalala tungkol sa legacy:** Ang naunang ad hoc na `GET /calculate` demonstrasyon ng SSE ay
pinalitan na ng `POST /mcp`. Ginagamit pa rin ang SSE para i-frame ang tugon ng naka-stream na POST;
hindi ito hiwalay na legacy transport o resumable na koneksiyong GET.

## Pagse-set up

Sa `calculator-server` direktoryo:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Naka-bind ang server sa `127.0.0.1:8080` at pinapayagan lamang nito ang mga loopback na header na Host at Origin
. Hindi ito nangangailangan ng session o initialization handshake.
Walang authentication ang lokal na halimbawang ito; huwag itong ilantad sa publiko.

Sa ibang terminal, mula sa `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Sa macOS at Linux, gamitin ang `/` sa mga path ng JAR.

## Paano gumagana ang streaming

`CalculatorController.calculate` ay isang `@McpTool` method. Sinasabi ng
`McpSyncNotifier` parameter nito sa Spring AI na i-stream ang tugon.
`notifier.progress` naglalabas ng mga abiso sa progreso bago magbalik ang tool ng
pinal na resulta ng MCP. Pinangangasiwaan ng SDK ang HTTP framing at metadata ng request.

Tinutuklas ng client ang server at tinatawag ang:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Makikita mo ang `Calculating: 7.0 mul 5.0`, `Calculation complete`, at ang pinal na
resulta ng tool na naglalaman ng `35.0`. Taglay ng bawat resulta ang `resultType`.

## Mga operasyon at error

Nangangailangan ang `calculate` tool ng numerikong `a`, numerikong `b`, at isang `op` string:
`add`, `sub`, `mul`, o `div`. Nagbubunga ng
mga error ng tool ang paghahati sa sero at mga hindi kilalang operasyon sa halip na matagumpay na `NaN`.

## Mga pagsusuri

`mvn clean verify` sa server ay nagsisimula sa random na lokal na port at nagpapatakbo ng
opisyal na SDK client. Sinusuri nito ang pagtuklas, listahan ng mga tool, lahat ng apat na operasyon,
mga nakaayos na kaganapan ng progreso, mga kaso ng error, at mga walang lamang listahan ng resource na/prompt.
Hindi kailangan ng mga kredensyal o panlabas na serbisyo.

Habang tumatakbo ang server, siyasatin ang tool mula sa command line:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Iniiwasan ng tahasang protocol era ang mas lumang default ng Inspector para sa mga ad hoc na
target. Ang nilalaman ng pinal na tool ay `35.0`.

Ginagamit ng client ang `127.0.0.1:8080` bilang nakapirming endpoint nito. Kung
abala ang port 8080, ihinto ang ibang serbisyong pag-aari mo, saka paandarin ang server. Ihinto ang
mga application gamit ang Ctrl+C sa kani-kanilang terminal.

## Pag-troubleshoot

Kung hindi makakonekta ang client, tingnan kung tumatakbo ang server sa
`127.0.0.1:8080`. Kung hindi makita ang mga utos ng Maven, i-install ang Maven 3.9.16 at
tingnan kung nasa path ito.

## Suriin ang iyong pagkaunawa

Kailan natatanggap ng client ang mga abiso sa progreso? Habang isinasagawa ang request,
bago ang pinal na resulta ng tool.

## Buod

Nag-i-stream ang server ng mga abiso sa progreso bago magbalik ng resulta ng tool.

## Ano ang susunod

Magpatuloy sa [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->