# Pangunahing serbisyo ng MCP para sa calculator

> [!NOTE]
> ay nakaayon sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Ginagamit nito ang Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 at Java 25 LTS.
> Ang `MODERN` ay nagbibigay-serbisyo sa magkakahiwalay na POST request sa `/mcp`.

Nagbibigay ang serbisyong ito ng mga pangunahing operasyon ng calculator sa pamamagitan ng Model Context Protocol (MCP) gamit ang Spring Boot at ang WebFlux Streamable HTTP transport. Dinisenyo ito bilang isang simpleng halimbawa para sa mga baguhan na nag-aaral tungkol sa mga implementasyon ng MCP.

## Ang matututuhan mo

Bumuo ng lokal na HTTP server at tuklasin o tawagin ang mga tool nito para sa calculator.

Para sa karagdagang impormasyon, tingnan ang [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) na dokumentasyon ng sanggunian.


## Gamitin ang serbisyo

Iniaalok ng serbisyo ang mga sumusunod na tool sa pamamagitan ng MCP protocol:

- `add(a, b)`: Idagdag ang dalawang numero
- `subtract(a, b)`: Ibawas ang pangalawang numero sa una
- `multiply(a, b)`: I-multiply ang dalawang numero
- `divide(a, b)`: Hatiin ang unang numero sa pangalawa (na may pagsusuri kung zero)
- `power(base, exponent)`: Kalkulahin ang power ng isang numero
- `squareRoot(number)`: Kalkulahin ang square root (na may pagsusuri kung negatibo ang numero)
- `modulus(a, b)`: Kalkulahin ang natitira sa paghahati
- `absolute(number)`: Kalkulahin ang absolute value
- `help()`: Ilista ang mga available na operasyon ng calculator

## Mga Kinakailangan

- Java 25 LTS (JDK), halimbawa [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Kasamang Maven wrapper ang nagda-download ng Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) para `npx`, upang subukan ang server
  gamit ang MCP Inspector.

Patakbuhin ang mga command sa ibaba mula sa direktoryong ito.

## Mga Dependencies

Kinakailangan ng proyekto ang mga sumusunod na pangunahing dependencies:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

Pinipili ang transportasyon sa `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Nagbi-bind ang server sa `127.0.0.1`. Pinapayagan lamang ng validator ng SDK header nito ang mga value ng loopback
na Host at Origin. Hindi ito nangangailangan ng session o initialization
handshake: dala ng bawat request ang bersyon at mga capability nito.
Hindi bineberipika ng halimbawang ito para sa lokal na paggamit ang pagkakakilanlan ng mga caller; huwag itong ilantad sa publiko.

## Buuin ang proyekto

Buuin ang proyekto gamit ang Maven wrapper:

```bash
./mvnw clean verify
```

Sa Windows, gamitin ang `.\mvnw.cmd clean verify`. Nagsisimula ang mga pagsubok sa isang random na lokal na port,
gamitin ang opisyal na SDK client upang matuklasan at tawagin ang lahat ng siyam na tool, at tingnan ang
mga uri ng resulta sa antas ng wire, patakaran sa cache, hindi pagtutugma ng bersyon, at pagtanggi sa Origin.

## Patakbuhin ang server

### Gamitin ang Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Nakikinig ang server sa `127.0.0.1:8080`. Panatilihin itong tumatakbo habang sinusubukan mo ito,
dahil kumokonekta rito ang Inspector sa pamamagitan ng HTTP. Suriin ito gamit ang
`curl http://127.0.0.1:8080/health`; kasama sa tugon ang `"status":"UP"`.

### Gamitin ang MCP Inspector

Ang MCP Inspector ay isang kapaki-pakinabang na tool para sa pakikipag-ugnayan sa mga serbisyo ng MCP. Para gamitin ito sa serbisyong calculator na ito:

1. **I-install at patakbuhin ang MCP Inspector** sa isang bagong terminal window:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Buksan ang web UI** sa pamamagitan ng pag-click sa URL na ipinapakita ng app (karaniwan http://localhost:6274)

3. **I-configure ang koneksyon**:
   - Itakda ang uri ng transport sa "Streamable HTTP"
   - Itakda ang URL sa MCP endpoint ng iyong tumatakbong server:
     `http://127.0.0.1:8080/mcp`
   - I-click ang "Connect"

4. **Gamitin ang mga tool**:
   - I-click ang "List Tools" para makita ang mga available na operasyon ng calculator
   - Pumili ng tool at i-click ang "Run Tool" para magsagawa ng operasyon

Ipinapakita ng makasaysayang larawang ito ng Inspector 0.10.2 ang isang tawag sa tool. Ipinapakita nito ang
hindi na ginagamit na transport na HTTP+SSE, hindi ang kasalukuyang mga setting ng koneksyon sa itaas.

![Naunang Inspector na nagpapakita ng mga input para sa paghahati at matagumpay na resultang 0.50.](../../../../../../translated_images/tl/tool.40e180a7b0d0fe20.webp)

### Gamitin ang MCP Inspector sa CLI mode

Habang tumatakbo ang server, maaari mo rin itong subukan mula sa command line:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Ang `add` na teksto ng resulta ay `5.00 + 3.00 = 8.00`. Maaaring mag-iba ang iba pang field sa
output ng Inspector.

Ipasa `--protocol-era modern` nang tahasan: kung hindi, ang mga ad-hoc na target ng Inspector
ay nagde-default sa mas lumang panahon ng protocol. Inaayos ng Inspector ang output ng CLI nito; ang
dala rin ng raw na tugon ng server ang `resultType: "complete"`, na saklaw ng
mga awtomatikong wire test.

## Paglutas ng mga Problema

Kung hindi makakonekta ang client, tiyaking tumatakbo ang server sa port 8080.
Kung wala sa iyong npm registry ang naka-pin na Inspector package, gamitin ang
[mga tagubilin sa pagbuo mula sa source](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
para sa alternatibong CLI lamang.

## Subukin ang iyong pagkaunawa

Bakit panatilihing tumatakbo ang Java server kapag gumagamit ng Inspector? Kumokonekta ang Inspector sa
umiiral nang HTTP endpoint ng server sa halip na simulan ang server.

## Buod

Nagbibigay ang lokal na server ng access sa mga tool ng calculator sa pamamagitan ng Streamable HTTP.

## Ano ang susunod

Magpatuloy sa [iyong unang kliyente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->