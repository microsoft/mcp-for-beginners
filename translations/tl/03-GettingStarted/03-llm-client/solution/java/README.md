# Calculator LLM client

> [!NOTE]
> Nilalayon ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Gumagamit ito ng LangChain4j 1.24.1 at Spring Boot 4.1.2. Tahasang pinipili ng kliyente ang
> `2026-07-28`, kaya hindi ito kailanman tahimik na bumabalik sa lumang handshake.
> Simulan ang server ng kabanata 1 gamit ang `MODERN` transportasyon.

Isang Java application na nagpapakita kung paano gamitin ang LangChain4j upang kumonekta sa isang MCP (Model Context Protocol) serbisyo ng calculator sa pamamagitan ng API ng MiniMax na katugma sa OpenAI.
Ang LLM ay isang malaking modelo ng wika. Sinasabi ng depinisyon ng tool sa modelo kung aling
mga operasyon ang magagamit at kung anong mga argumento ang tinatanggap ng mga ito.

## Ang matututuhan mo

Ikonekta ang isang modelo sa server ng calculator at suriin ang mga tugon nito.

## Mga Kinakailangan

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (o gamitin ang kasamang Maven wrapper)
- Isang API key ng MiniMax
- Ang [server ng calculator](../../../01-first-server/solution/java/README.md)
  na tumatakbo sa `http://127.0.0.1:8080/mcp`

Magpatakbo ng mga command mula sa direktoryong ito. Maaaring may singil ang mga request sa provider.
Ipinapadala sa MiniMax ang mga halimbawang prompt at depinisyon ng tool; gumamit ng
mga halimbawang walang sensitibong impormasyon kung babaguhin mo ang mga ito.

Para sa bawat tawag sa tool na iminungkahi ng modelo, suriin ang ipinapakitang pangalan at mga argumento.
I-type `y` upang aprubahan ito; anumang ibang sagot, o pagpapatakbo nang walang interaktibong
console, ay tatanggihan ang tawag. Hindi pinatutunayan ng pag-apruba na ligtas ang isang tool.

## Kumuha ng API key

Ginagamit ng application na ito ang MiniMax OpenAI-compatible API. Sundin ang mga hakbang na ito para makuha ang iyong key at endpoint:

### 1. Pumili ng endpoint
1. Gamitin ang `https://api.minimax.io/v1` para sa global endpoint
2. Gamitin ang `https://api.minimaxi.com/v1` para sa China endpoint

### 2. Gumawa ng API key
1. Gumawa ng MiniMax API key mula sa iyong MiniMax account
2. Itago ang key sa isang ligtas na lugar

### 3. Itakda ang mga variable ng kapaligiran

#### Sa Windows (Command Prompt):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Sa Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### Sa macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Pag-setup at pag-install

1. **I-clone o pumunta sa direktoryo ng proyekto**

2. **I-install ang mga dependency**:
   ```cmd
   mvnw clean install
   ```
   Sa macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   O kung naka-install sa buong system ang Maven:
   ```cmd
   mvn clean install
   ```

3. **I-set up ang mga variable ng environment** (tingnan ang seksyong “Pagkuha ng API Key” sa itaas)

4. **Simulan ang Serbisyo ng MCP Calculator**:
   Simulan ang naka-link na calculator server bago ang client nito. Ang Streamable HTTP
   endpoint ay `http://127.0.0.1:8080/mcp`.

## Patakbuhin ang application

Sa Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Sa macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Ano ang ginagawa ng application

Ipinapakita ng application ang tatlong pangunahing interaksyon sa calculator service:

1. **Pagdaragdag**: Kinakalkula ang suma ng 24.5 at 17.3
2. **Square Root**: Kinakalkula ang square root ng 144
3. **Tulong**: Ipinapakita ang mga magagamit na function ng calculator

## Inaasahang output

Kapag matagumpay itong tumatakbo, dapat kang makakita ng output na katulad ng:
Maaaring mag-iba ang pananalita ng modelo at ang mga pinipili nitong tool.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Pag-troubleshoot

### Mga Karaniwang Isyu

1. **"OPENAI_API_KEY hindi nakatakda ang environment variable"**
   - Itakda `OPENAI_API_KEY` sa parehong terminal kung saan mo pinapatakbo ang application.
   - Kung magbubukas ka ng bagong terminal, itakda itong muli bago patakbuhin ang application.

2. **Tinanggihan ang koneksyon sa `127.0.0.1:8080`**
   - Tiyaking tumatakbo ang serbisyo ng MCP calculator sa port 8080
   - Tingnan kung may ibang serbisyong gumagamit sa port 8080

3. **"Nabigo ang pagpapatotoo"**
   - Tiyaking valid ang iyong API key
   - Tingnan kung `OPENAI_BASE_URL` tumutugma sa endpoint na nilayon mong gamitin

4. **Mga error sa Maven build**
   - Tiyaking Java 25 LTS ang ginagamit mo: `java -version`
   - Subukang linisin ang build: `mvnw clean`

### Pag-debug

Para i-enable ang debug logging, idagdag ang sumusunod na JVM argument pag nagpapatakbo:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Maaaring maglaman ng datos ng kahilingan ang mga log; gumamit ng mga halimbawang walang sensitibong impormasyon at suriin ang mga ito
bago ibahagi.

## Konfigurasyon

Nakakonpigurang ang application upang:

- Gamitin `MiniMax-M3.1-Flash` bilang default; itakda ang `MINIMAX_MODEL_ID=MiniMax-M3` para sa
  iba pang kasalukuyang modelo
- Panatilihin ang mga tahasang na-configure na legacy o custom `MINIMAX_MODEL_ID` na value;
  nakadepende ang availability sa iyong endpoint
- Kumonekta sa `OPENAI_BASE_URL` kapag nakatakda ito; kung hindi, gamitin ang `https://api.minimaxi.com/v1` kapag `MINIMAX_REGION=cn_zh`, o `https://api.minimax.io/v1` bilang default
- Kumonekta sa serbisyo ng MCP sa `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Gumamit ng 60 segundong timeout para sa mga request

## Mga Dependencies

Pangunahing mga dependencies na ginamit sa proyektong ito:
- **LangChain4j**: Para sa AI integration at pamamahala ng tool
- **LangChain4j MCP**: Para sa suporta sa Model Context Protocol
- **LangChain4j OpenAI official**: Para sa integration ng MiniMax OpenAI-compatible API
- **Spring Boot**: Para sa application framework at dependency injection

## Pagsubok nang walang mga kredensyal sa cloud

Patakbuhin `mvn clean verify` upang isagawa ang mga pagsubok sa kahilingan ng modelo gamit ang mga lokal na mock,
kasama ang isang pagsubok sa fixture ng kasalukuyang protocol ng MCP na sumusubok sa production client
factory. Walang ipinapadalang kahilingan sa MiniMax o Azure. Nangangailangan ng sarili mong
mga kredensyal ang mga live na tawag sa modelo, at hindi pinatutunayan ng offline na suite ang mga ito.

## Lisensya

Tingnan ang repositoryo [lisensya](../../../../../../LICENSE) para sa mga detalye.

## Tingnan kung naunawaan mo

Pinatutunayan ba ng offline test na gumagana ang mga kredensyal ng provider mo? Hindi. Nangangailangan ang mga live na tawag
ng sarili mong mga kredensyal at ng isang available na deployment.

## Buod

Ikinokonekta ng kliyente ang isang modelo sa mga tool para sa kalkulasyon na inilalantad ng MCP server.

## Ano ang susunod

Magpatuloy sa [paggamit ng server sa VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->