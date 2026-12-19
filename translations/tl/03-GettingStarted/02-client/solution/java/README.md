# MCP Java calculator client

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumagamit ito ng opisyal na MCP Java SDK 2.2.0, na pinamamahalaan sa pamamagitan ng Spring AI 2.1.0,
sa Spring Boot 4.1.2.

## Mga matututuhan mo

- Tumuklas ng server at ilista ang mga tool nito.
- Tawagin ang bawat calculator tool gamit ang mga naka-type na SDK request builder.
- Magpadala ng mga independiyenteng HTTP request nang walang session o handshake sa pagsisimula.

## Mga kailangan

- Java 25 LTS, gaya ng Temurin 25.0.5.1+2.
- Maven 3.9.16, o ang kasamang Maven wrapper.
- Ang [calculator server ng kabanata 1](../../../01-first-server/solution/java/README.md)
  na tumatakbo sa `http://127.0.0.1:8080/mcp` gamit ang `spring.ai.mcp.server.protocol=MODERN`.
- Balikan ang [unang aralin tungkol sa client](../../README.md).

## Buuin at subukan

Mula sa direktoryong ito:

```powershell
.\mvnw.cmd clean verify
```

Sa macOS o Linux, gamitin ang `./mvnw clean verify`.

## Patakbuhin ang

Panatilihing tumatakbo ang calculator server sa ibang terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Ipinapakita ng client ang discovery, ang listahan ng mga tool, at ang mga resulta ng pagdaragdag,
pagbabawas, pagpaparami, paghahati, pagtaas sa kapangyarihan, square root, modulus,
absolute value at tulong. Halimbawa, ibinabalik ng pagdaragdag ang `5.00 + 3.00 = 8.00`.
Nakasalalay sa iyong locale ang separator ng desimal.

## Paano gumagana ang mga request

`SDKClient.java` ay gumagamit ng mga makabagong package ng opisyal na SDK:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Gumawa ng synchronous client at tuklasin ang server:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Tumawag ng tool:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

Nagbibigay ang SDK ng metadata ng bersyon at kakayahan sa bawat request, pati na rin ng mga
`MCP-Protocol-Version`, `Mcp-Method` at `Mcp-Name` HTTP header.
Ibinabalik ng server ang mga resulta kasama ang `resultType: "complete"` at metadata ng cache
para sa discovery at mga listahan.

## Pag-troubleshoot

Kung tinanggihan ang koneksyon, simulan muna ang server ng kabanata 1. Kung pumalya ang discovery,
tiyaking gumagamit ito ng Spring AI 2.1.0 at `MODERN`, hindi ng legacy na transport na nakabatay sa session
Hindi nagsisimula ng naka-embed na server ang client na ito.

## Subukan ang iyong kaalaman

Bakit kailangang hiwalay na simulan ang calculator server? Kumokonekta ang client na ito sa
Streamable HTTP endpoint nito sa halip na maglunsad ng proseso ng server.

## Buod

Tinutuklas ng client ang isang tumatakbong HTTP server at tinatawag ang mga calculator tool nito.

## Ano ang susunod

Magpatuloy sa [aralin tungkol sa LLM client](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->