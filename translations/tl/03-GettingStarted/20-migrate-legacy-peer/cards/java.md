# Gabay sa migration ng Java

> Para sa araling ito, [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang gabay na ito para ilipat ang isang Java MCP peer mula sa rebisyong 2025-11-25 patungo sa
2026-07-28. Sumasaklaw lamang ito sa pagkakapantay-pantay ng mga pangunahing feature at walang mga pagsasanay tungkol sa extension.

## Piliin ang library

- **Opisyal na SDK.** Gamitin ang MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  Ang API para sa 2026-07-28 ay nasa `io.modelcontextprotocol.modern.server` (entry
  point `McpServer`) at `io.modelcontextprotocol.modern.client` (entry point
  `McpClient`). Ang legacy na `io.modelcontextprotocol.server` at
  `io.modelcontextprotocol.client` mga package ay hindi nagbago at sinusuportahan pa rin ang
  mga mas lumang rebisyon. Pinipili mo ang protocol sa pamamagitan ng pagpili sa package. Tingnan ang
  [mga tala sa release ng 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  at ang
  [gabay para sa modernong server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Tahasan na piliin ang modernong protocol. Kung wala ang
  setting, mananatili sa legacy na protocol ang server o koneksyon:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Tingnan ang
    [MCP 2026-07-28 ("Modern") Mga Server](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client: itakda ang `protocol: MODERN` sa bawat
    `spring.ai.mcp.client.streamable-http.connections.<name>` entry. Tingnan ang
    [MCP 2026-07-28 ("Modern") Mga Koneksyon](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** ay hindi ang opisyal na MCP SDK. Inililista ng
  [listahan ng SDK](https://modelcontextprotocol.io/docs/sdk) ang
  `modelcontextprotocol/java-sdk` para sa Java. Hindi ipinapakita ng sample ng LangChain4j ang pagsunod sa
  2026-07-28.

## Hindi katumbas ng stateless ng Hulyo ang legacy na stateless

Ang legacy na stateless server ng SDK (`McpStatelessSyncServer` na may
`HttpServletStatelessServerTransport`) ay sumusuporta sa 2025-11-25 at mga mas naunang
rebisyon. Kapag pinatakbo ito nang walang mga session, hindi ito nagiging server para sa 2026-07-28.
Ayon sa mga tala sa release ng 2.2.0, inilagay ang bagong protocol sa sarili nitong package "upang
maipagkaiba ang protocol na 'modern, stateless' na ito sa implementasyong 'legacy, stateless'".
".

## Ano ang nagbago

- Walang `initialize` handshake. Tinatanggihan ng modernong server ang `initialize`
  gamit ang error na unsupported-version. Tumatawag ang mga client sa `server/discover`, o direktang nagpapadala ng
  request.
- Dala ng bawat request ang bersyon ng protocol, mga kakayahan ng client, at impormasyon ng
  client sa `_meta`. Kung nawawala ang envelope, ibinabalik ang Invalid Params (`-32602`), at kapag
  hindi suportado ang bersyon, ibinabalik ang `-32022`.
- Walang `Mcp-Session-Id` header. Nasa mga handle na inisyu ng server ang estado
  at nakatali ang mga ito sa tumatawag.
- Ipinapadala ng mga HTTP client ang `Mcp-Method` at `Mcp-Name`, at sinusuri ng server ang mga ito
  batay sa body (`-32020` kapag hindi nagtutugma ang mga ito).
- Pinalitan ang mga request na sinisimulan ng server ng mga request na nangangailangan ng maraming round-trip: nagbabalik ang
  server ng resulta kasama ang `resultType: "input_required"`. Ang Roots,
  sampling, at logging ay
  [hindi na ginagamit](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Tingnan ang
  [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Tier at mga extension

Nasa Tier 2 ang Java sa [listahan ng SDK](https://modelcontextprotocol.io/docs/sdk).
Sinasabi sa [pahina ng mga tier ng SDK](https://modelcontextprotocol.io/community/sdk-tiers) na
ang mga Tier 2 SDK ay "aktibong pinananatili at nagsisikap na lubusang masuportahan ang specification". Hindi kailanman ginagarantiyahan ng isang tier ang suporta sa mga extension: sinasabi rin sa parehong pahina na "hindi kinakailangan para sa anumang tier" ang mga extension ng protocol gaya ng Tasks. Inililista ng Java SDK
2.2.0 ang Tasks sa ilalim ng "Hindi Pa Suportado" para sa
server
at inililista ang "Mga Extension, kabilang ang Tasks" para sa
[client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
Huwag magpahayag na may suporta sa Java para sa mga extension batay sa gabay na ito.
[Patakbuhin ang pagsusuri ng pagkakapantay-pantay](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Ang Java port ng

## aralin tungkol sa stateless core

ay nagpapatakbo ng
[parehong mga test na hindi nakatali sa wika gaya ng mga para sa Python, TypeScript, at C](../../17-stateless-core/solution/java/README.md) mga solusyon.
Gumamit ng Temurin JDK 25.0.5.1+2, Maven 3.9.x, at Python 3.13.17. Mula sa# Inaasahan:
Maven
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Test ng protocol

- **at:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Test ng transcript:** `Ran 5 tests` at `OK`.
- **. Muling isinasagawa ng test ang lahat ng siyam na hakbang:** `Ran 1 test` ng pinagsasaluhang wire transcript. `OK`Saklaw ng mga pagsusuring ito ang discovery, ang envelope para sa bawat request at mga error sa bersyon,
  mga cache hint na may nakapirming pagkakasunod-sunod ng tool, at isang handle na nakatali sa tumatawag sa kabuuan ng

dalawang replica. Hindi saklaw ng mga ito ang mga request na nangangailangan ng maraming round-trip,
, mga resource, o anumang extension.
Patakbuhin ang pagsasanay para sa lumang peer
`subscriptions/listen`Ang

## pagsasanay ng Java para sa lumang peer

ay ikinokonekta ang mga modern at legacy client ng SDK 2.2.0 sa parehong mga naka-freeze na Python peer gaya ng solusyon sa Python at sinusuri ang wire. Gamitin ang parehong JDK at Maven, at Python 3.10 o mas [bago bilang](../solution/java/README.md) . Mula sa
Inaasahan
. Napagmasdan ng mga test ang sumusunod tungkol sa SDK 2.2.0:
Walang awtomatikong fallback `python`Hindi kailanman nagpapadala ng
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

ang modernong client, at palaging nagpapadala nito ang legacy na client. Ang pagpili sa package ay `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`pagpili sa panahon, kaya nagfa-fallback lamang ang solusyon kapag pinili mo ito.
Hindi awtomatikong nagsusuri ang modernong client

- **Tumawag muna sa.** . Kung wala ito,
  `initialize`sa isang peer na 2025-11-25 ay magtatagumpay nang walang error,
  dahil itinuturing ng client na kumpleto na ang kawalan ng
- **. Trace guard lang ang nakakahuli rito..** Hindi bine-verify ng modernong client ang `discover()` laban sa
  . Gumagamit ang solusyon ng validation ng SDK na `tools/call` . Nagva-validate lamang ang legacy na client kapag tinawag mo ang
  Ang HTTP 401 at 403 ay dumarating bilang `resultType` kasama ang status,
  mga header, at body, kaya nananatili ang
- **challenge. Hindi kailanman nagpapadala ang `structuredContent`** solusyon ng
  `outputSchema`pagkatapos ng mga iyon.
  `JsonSchemaValidator`Ang modernong client ay hindi nagva-validate
  `enableCallToolSchemaCaching(true)`.
- **laban sa `McpHttpStatusException`** . Nagva-validate ang solusyon gamit ang SDK na
  . Nagva-validate lamang ang legacy na client kapag tinawag mo ang `WWW-Authenticate` Dumarating ang HTTP 401 at 403 bilang
  na may status, mga header, at body, kaya nananatili ang challenge. Hindi kailanman nagpapadala ang `initialize` solusyon ng

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->