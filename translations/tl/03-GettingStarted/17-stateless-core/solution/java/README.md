# Walang-state na core gamit ang Java

> Tinutumbok ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Alamin ang discovery, metadata sa bawat kahilingan, mga tahasang handle, at cross-replica
authorization gamit ang opisyal na MCP Java SDK. Basahin ang
[aralin at babala tungkol sa lokal na identity lamang](../../README.md) bago patakbuhin ang HTTP
mode.

Ang port na ito ay gumagamit lamang ng modernong API ng SDK, `io.modelcontextprotocol.modern`. Hindi ito
gumagamit ng legacy na `io.modelcontextprotocol.server` at
`io.modelcontextprotocol.client` mga package o Spring. Kumikilos ito gaya ng mga solusyon sa Python,
TypeScript, at C# at pumapasa sa parehong mga pagsubok na walang kaugnayan sa wika.

## Mga kinakailangan at pag-setup

Gamitin ang Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x, at Python 3.13.17 para sa
mga test runner na gumagamit ng standard library. Sa direktoryong ito:

```powershell
mvn -B -ntp clean verify
```

Kinokompile ito gamit ang `--release 25`, nagpapatakbo ng tatlong JUnit test, at gumagawa ng dalawang
jar na maaaring patakbuhin: `target\server.jar` at `target\client.jar`. Itinuturing ng compilation na mga error ang
mga babala.

Ang mga naka-pin na bersyon ay:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` kasama ang Jackson 3 JSON
  mapper).
- `tomcat-embed-core` 11.0.29, ang servlet container na nagpapatakbo sa
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20 ng SDK, na nagla-log sa stderr para manatiling malinis ang STDIO.
- JUnit 6.1.3.

Isinasama mismo ng SDK ang `reactor-core` 3.9.0-RC1, na siyang bersyong
`mcp-core` idineklara ng 2.2.0. Hindi ito ino-override ng halimbawang ito.

Nasa `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` ang dalawang tool at ang pinagsasaluhang basket store:
  mga handle na ibinibigay ng server at nakatali sa tumatawag, 300 segundong expiration, at
  limitasyong 100 basket.
- `StatelessServer.java` nagpapatakbo ng isang SDK `McpServer` sa STDIO, o kaya, gamit ang `--http`
  nagpapatakbo ng dalawang Tomcat replica sa likod ng gateway.
- `LocalBoundary.java` ay isang servlet filter na may mga pagsusuri sa Origin, Host, at
  teaching token. Ipinapasa nito ang tumatawag sa SDK sa pamamagitan ng konteksto ng
  transport.
- `Gateway.java` ay isang HTTP gateway na salit-salitang nagpapadala sa bawat replica at nagdaragdag ng `X-Replica` header
  sa bawat tugon.
- `StatelessClient.java` ay ang SDK client: discovery, probe para sa hindi sinusuportahang bersyon, mga cache hint, at handle na nagpapatuloy sa ibang replica.
  ay ang SDK client: discovery, probe para sa hindi sinusuportahang bersyon, mga cache hint, at handle na nagpapatuloy sa ibang replica.

## Patakbuhin

```powershell
java -jar target\client.jar
```

Inilulunsad ng client ang `target\server.jar` sa STDIO at ipinapakita ang:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Itinatakda ng client ang revision at nagsasagawa ng aktuwal na discovery, nang walang legacy na
fallback.

Para sa HTTP, panatilihing tumatakbo ang server na ito:

```powershell
java -jar target\server.jar --http
```

Ipinapakita nito ang `{"url":"http://127.0.0.1:8017/mcp"}`. Gamitin ang `--port 0` upang pumili ng
libreng port. Sa ibang terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Asahan ang `Created on A; continued on B` (o `B` at pagkatapos ay `A`) at
`Documents: guide`. Ihinto ang server gamit ang Ctrl+C.

## Beripikahin

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Asahan ang:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Pagsubok sa protocol:** limang pagsubok ang pumasa.
- **Pagsubok sa transcript:** isang pagsubok na pumasa at muling nagpapatakbo sa lahat ng siyam na hakbang ng
  pinagsasaluhang wire transcript.
- **Inspector:** dalawang tool na nakalista, ayon sa pagkakasunod-sunod: `create_basket` pagkatapos ay
  `add_document`.

Ang mga pagsubok ang naglulunsad at naghihinto sa sarili nilang mga server. Nasa
aralin ang pinagmulan ng API at mga limitasyon ng ebidensiya [aralin](../../README.md#inspector-and-source-provenance).

## Mga ginagawa at hindi ginagawa rito ng Java SDK

Hinahawakan ng SDK ang core ng protocol. Umaasa rito ang halimbawang ito para sa:

- `server/discover` at ang envelope sa bawat kahilingan. Ang kahilingang walang `_meta` ay nakakakuha ng Invalid Params
  `_meta` . Ang hindi sinusuportahang bersyon ay nakakakuha ng (`-32602`), kasama ang mga sinusuportahang bersyong nakalista sa
  `-32022`. `data.supported`.
- Mga cache hint. `ToolsFeature.ofSync` Ang mga default `tools/list` ay `ttlMs=0` at
  `cacheScope=private`. Ibinabalik ng repository ang mga tool sa nakapirming pagkakasunod-sunod.
- Pagsusuri na ang mga `Mcp-Method` at `Mcp-Name` header ay tumutugma sa body, at nagbabalik ng
  `-32020` kapag hindi nagtugma.
- Pagpapatunay sa mga argumento ng tool at mga nakaayos na resulta ayon sa mga input
  at output schema ng bawat tool.
- Mga pagsusuri sa Host header sa pamamagitan ng `DefaultServerTransportSecurityValidator`.
- Sa HTTP, walang session header. Hinahawakan nang magkakahiwalay ang bawat kahilingan, kaya maaaring ipadala ito ng
  gateway sa alinman sa dalawang replica.

May ilang bagay na idinaragdag mismo ng halimbawa, at may ilang bahaging hindi ipinatupad:

- **Pagpapatunay sa Origin.** Tumatanggap lamang ang aralin ng mga `http` Origin para sa
  `localhost` o `127.0.0.1`; tumatanggap ng 403 ang mga walang laman at hindi loopback na Origin.
- **Pagkakakilanlan ng tumatawag.** Sample code ang pagmamapa mula bearer token tungo sa tumatawag at
  tumatanggap lamang ito ng dalawang dokumentadong lokal na teaching token. Ibinibigay ng SDK ang
  `contextExtractor` hook na nagpapasa ng tumatawag sa mga tool. Sa STDIO ay
  walang mga header, kaya ang tumatawag ay `local-process`.
- **Probe para sa hindi sinusuportahang bersyon.** Palaging ipinapadala ng SDK client ang sarili nitong bersyong
  protocol. Binubuo ng client ang `1900-01-01` envelope ng kahilingan nang mano-mano at
  ipinapadala ito sa pamamagitan ng method ng transport ng SDK na `exchange` .
- **Mga replica at gateway.** Tumatakbo ang dalawang replica sa iisang JVM at pinagsasaluhan ang basket
  store at ang key na nagse-seal sa state ng kahilingan na may maraming round-trip. Mangangailangan ang isang fleet ng
  magkakahiwalay na proseso ng database at naka-configure na shared key. Sample code ang
  gateway, hindi ito bahagi ng SDK.
- **Hindi nasubukan.** Mga kahilingang may maraming round-trip (`input_required`),
  `subscriptions/listen`, at sinusuportahan ng SDK ang mga resource ngunit hindi ginagamit
  ang mga ito sa araling ito, kaya hindi sinusuri ng mga test ang mga ito.
- **Hindi sinusuportahan.** Hindi sinusuportahan ng Java SDK 2.2.0 ang Tasks extension
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Walang sinasabi ang halimbawang ito tungkol sa suporta sa extension.
- **Katatagan ng API.** Maaaring magbago ang modernong API sa mga minor release hanggang sa 3.0.
- **Mga pansamantalang direktoryo.** Gumagawa ang Tomcat ng mga walang lamang pansamantalang direktoryo sa ilalim ng
  `%TEMP%\mcp-for-beginners-17-java`. Maaari mong tanggalin ang mga ito pagkatapos tumakbo.

## Mga pagkakaiba sa migration

Ito ang mga pagbabago mula sa Java server na isinulat para sa revision na 2025-11-25.
Mga pinagmulan: ang
[mga tala sa release ng Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
at ang [changelog ng specification](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Para sa mga pagbabago sa API sa loob ng 2.x line, tingnan ang
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Pagpili ng API.** Gumagamit ang server mula sa panahong 2025-11-25 ng legacy na
  `io.modelcontextprotocol.server.McpServer`. Ginagamit ng server na ito ang
  `io.modelcontextprotocol.modern.server.McpServer`. Pinipili mo ang protocol sa pamamagitan ng
  pagpili ng package; walang awtomatikong nagpapalit.
- **Handshake.** Wala na ang `initialize` at `notifications/initialized` exchange. Inilalabas na ng modernong server ang
  kapag `initialize` may hindi sinusuportahang-bersyon na
  error. Tinatawag ng mga client ang `server/discover`, o direktang nagpapadala ng kahilingan.
- **Mga capability at bersyon.** Isang beses na pinag-uusapan ang mga ito sa bawat koneksiyon. Ngayon,
  dala ng bawat kahilingan ang mga ito sa `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, at
  `clientInfo`).
- **Mga session.** Wala nang `Mcp-Session-Id` header at wala ring state sa bawat session.
  Walang ipinapadalang session header ang server. Nasa mga handle na ibinibigay ng server at
  nakataling sa tumatawag ang state.
- **Mga HTTP header.** Ipinapadala ng mga client ang `Mcp-Method` at `Mcp-Name`, at sinusuri ng server ang mga ito
  ayon sa body.
- **Mga catalog.** Pinalitan ang mga specification na nakarehistro sa server ng
  mga repository na ipinapatupad mo, gaya ng `McpSyncToolRepository`, na may mga cache
  hint.
- **Mga kahilingan mula server papuntang client.** Pinalitan ang sampling, elicitation, roots, at ping ng
  mga `input_required` resulta. Hindi na ginagamit ang roots, sampling, at logging.
  Hindi na ginagamit ang roots, sampling, at logging.

Ang legacy na opsiyong walang state (`McpStatelessSyncServer` na may
`HttpServletStatelessServerTransport`) ay hindi ang protocol na 2026-07-28. Sinusuportahan pa rin nito ang
2025-11-25 at mga naunang revision. Sinasabi sa mga tala sa release ng 2.2.0 na umiiral ang modernong
package upang “maibukod ang 'moderno, walang-state' na protocol na ito mula sa
'legacy at walang-state' na implementasyon.” Kung gumagamit ka ng Spring AI 2.1.0, piliin ang
`MODERN` mode nang tahasan; hindi nangangahulugang sumusunod ang server sa
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->