# Huduma ya msingi ya kikokotoo cha MCP

> [!NOTE]
> Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Inatumia Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 na Java 25 LTS.
> Usafirishaji wa `MODERN` hushughulikia maombi huru ya POST kwenye `/mcp`.

Huduma hii hutoa shughuli za msingi za kikokotoo kupitia Itifaki ya Muktadha wa Modeli (MCP) kwa kutumia Spring Boot pamoja na usafirishaji wa HTTP unaoweza kutiririshwa wa WebFlux. Imeundwa kama mfano rahisi kwa wanaoanza kujifunza kuhusu utekelezaji wa MCP.

## Utakachojifunza

Unda seva ya HTTP ya ndani na ugundue au utumie zana zake za kikokotoo.

Kwa maelezo zaidi, angalia nyaraka za rejeleo za [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).


## Tumia huduma

Huduma hii hutoa zana zifuatazo kupitia itifaki ya MCP:

- `add(a, b)`: Jumlisha nambari mbili
- `subtract(a, b)`: Toa nambari ya pili kutoka kwa ya kwanza
- `multiply(a, b)`: Zidisha nambari mbili
- `divide(a, b)`: Gawanya nambari ya kwanza kwa ya pili (pamoja na ukaguzi wa sifuri)
- `power(base, exponent)`: Kokotoa kipeo cha nambari
- `squareRoot(number)`: Kokotoa mzizi wa mraba (pamoja na ukaguzi wa nambari hasi)
- `modulus(a, b)`: Kokotoa salio wakati wa kugawanya
- `absolute(number)`: Kokotoa thamani kamili
- `help()`: Orodhesha shughuli za kikokotoo zinazopatikana

## Mahitaji ya Awali

- Java 25 LTS (JDK), kwa mfano [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Kifungashio cha Maven kilichojumuishwa hupakua Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) kwa `npx`, ili kujaribu seva
  kwa kutumia MCP Inspector.

Tekeleza amri zilizo hapa chini ukiwa kwenye saraka hii.

## Vitegemezi

Mradi unahitaji vitegemezi kuu vifuatavyo:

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

Usafirishaji huchaguliwa katika `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Seva husikiliza kwenye `127.0.0.1`. Kithibitishaji chake cha vichwa vya SDK huruhusu tu
thamani za Host na Origin. Hakihitaji kipindi cha matumizi au
salamu ya uanzishaji: kila ombi hubeba toleo lake na uwezo wake.
Mfano huu wa ndani hauwathibitishi watumiaji; usiuweke wazi kwa umma.

## Jenga mradi

Jenga mradi kwa kutumia Maven wrapper:

```bash
./mvnw clean verify
```

Kwenye Windows tumia `.\mvnw.cmd clean verify`. Majaribio huanzisha bandari ya ndani ya nasibu,
tumia mteja rasmi wa SDK kugundua na kuita zana zote tisa, na uhakikishe
aina za matokeo katika kiwango cha waya, sera ya akiba, kutolingana kwa toleo na kukataliwa kwa Origin.

## Endesha seva

### Tumia Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Seva inasikiliza kwenye `127.0.0.1:8080`. Iache ikiendelea kufanya kazi unapoiijaribu,
kwa sababu Inspector huunganishwa nayo kupitia HTTP. Iangalie kwa kutumia
`curl http://127.0.0.1:8080/health`; jibu linajumuisha `"status":"UP"`.

### Tumia Kikagua MCP

MCP Inspector ni chombo kinachosaidia kuingiliana na huduma za MCP. Ili kuitumia na huduma hii ya kalkuleta:

1. **Sakinisha na uendeshe MCP Inspector** kwenye dirisha jipya la terminali:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Fikia kiolesura cha wavuti** kwa kubofya URL inayoonyeshwa na programu (kwa kawaida http://localhost:6274)

3. **Sanidi muunganisho**:
   - Weka aina ya usafirishaji kuwa "Streamable HTTP"
   - Weka URL iwe endpoint ya MCP ya seva yako inayoendesha:
     `http://127.0.0.1:8080/mcp`
   - Bofya "Unganisha"

4. **Tumia zana**:
   - Bofya "Orodhesha zana" ili kuona shughuli za kikokotoo zinazopatikana
   - Chagua zana kisha ubofye "Endesha zana" ili kutekeleza shughuli

Picha hii ya kihistoria ya Inspector 0.10.2 inaonyesha mwito wa zana. Inaonyesha
usafiri wa HTTP+SSE uliopitwa na wakati, si mipangilio ya sasa ya muunganisho iliyo hapo juu.

![Toleo la awali la Inspector likionyesha thamani za ingizo za mgawanyo na matokeo sahihi ya 0.50.](../../../../../../translated_images/sw/tool.40e180a7b0d0fe20.webp)

### Tumia MCP Inspector katika hali ya CLI

Seva inapofanya kazi, unaweza pia kuijaribu kupitia mstari wa amri:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Matokeo ya `add` ni `5.00 + 3.00 = 8.00`. Sehemu nyingine katika
matokeo ya Inspector zinaweza kutofautiana.

Pitisha `--protocol-era modern` waziwazi: malengo ya Inspector ya dharura vinginevyo
huchagua enzi ya zamani ya itifaki kama chaguo-msingi. Inspector husawazisha matokeo yake ya CLI;
jibu ghafi la seva pia lina `resultType: "complete"`, jambo linaloshughulikiwa na
majaribio ya kiotomatiki ya kiwango cha waya.

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuunganisha, hakikisha seva inaendeshwa kwenye mlango wa 8080.
Ikiwa kifurushi cha Inspector kilichowekwa kwenye toleo maalum hakipo kwenye sajili yako ya npm, tumia
[maagizo ya kujenga kutoka kwenye msimbo wa chanzo](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kama mbadala unaotumia CLI pekee.

## Angalia uelewa wako

Kwa nini uendelee kuiendesha seva ya Java unapotumia Inspector? Inspector huunganishwa na
endpoint ya HTTP iliyopo ya seva badala ya kuanzisha seva.

## Muhtasari

Seva ya ndani hutoa zana za kikokotoo kupitia Streamable HTTP.

## Nini kinafuata?

Endelea na [mteja wako wa kwanza](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->