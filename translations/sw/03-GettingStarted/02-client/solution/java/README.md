# Mteja wa kikokotoo cha Java wa MCP

Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Linatumia SDK rasmi ya MCP ya Java 2.2.0, inayosimamiwa kupitia Spring AI 2.1.0,
kwenye Spring Boot 4.1.2.

## Utajifunza nini

- Kutambua seva na kuorodhesha zana zake.
- Kuita kila zana ya kikokotoo kwa kutumia wajenzi wa maombi wa SDK wenye aina mahususi.
- Kutuma maombi huru ya HTTP bila kipindi au mawasiliano ya kuanzisha muunganisho.

## Mahitaji ya awali

- Java 25 LTS, kama vile Temurin 25.0.5.1+2.
- Maven 3.9.16, au kifungashio cha Maven kilichojumuishwa.
- Seva ya kikokotoo ya [sura ya 1](../../../01-first-server/solution/java/README.md)
  inayoendeshwa kwenye `http://127.0.0.1:8080/mcp` pamoja na `spring.ai.mcp.server.protocol=MODERN`.
- Pitia [somo la kwanza la mteja](../../README.md).

## Jenga na ujaribu

Kutoka kwenye saraka hii:

```powershell
.\mvnw.cmd clean verify
```

Kwenye macOS au Linux, tumia `./mvnw clean verify`.

## Endesha

Acha seva ya kikokotoo ikiendelea kufanya kazi kwenye dirisha jingine la terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Mteja huchapisha ugunduzi, orodha ya zana, na matokeo ya kujumlisha,
kutoa, kuzidisha, kugawanya, kupandisha daraja, kupata mzizi wa mraba, kupata baki,
thamani kamili na usaidizi. Kwa mfano, kujumlisha hurudisha `5.00 + 3.00 = 8.00`.
Kitenganishi cha desimali hufuata mipangilio ya lugha na eneo lako.

## Jinsi maombi yanavyofanya kazi

`SDKClient.java` hutumia vifurushi vya kisasa vya SDK rasmi:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Unda mteja wa ulandanishi na ugundue seva:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Ita zana:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK hutoa metadata ya toleo na uwezo kwa kila ombi, pamoja na
`MCP-Protocol-Version`, `Mcp-Method` na `Mcp-Name` vichwa vya HTTP.
Seva hurudisha matokeo pamoja na `resultType: "complete"` na metadata ya akiba
kwa ajili ya ugunduzi na orodha.

## Utatuzi wa matatizo

Ikiwa muunganisho umekataliwa, anzisha seva ya sura ya 1 kwanza. Ikiwa ugunduzi
utashindwa, hakikisha inatumia Spring AI 2.1.0 na `MODERN`, si usafirishaji wa zamani unaotegemea kipindi cha
. Mteja huyu haanzishi seva iliyopachikwa.

## Kagua uelewa wako

Kwa nini uanzishe seva ya kikokotoo kando? Mteja huyu huunganisha kwenye
mwisho wake wa Streamable HTTP badala ya kuzindua mchakato wa seva.

## Muhtasari

Mteja hugundua seva ya HTTP inayoendesha na kuita zana zake za kikokotoo.

## Hatua inayofuata

Endelea na [somo la mteja wa LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->