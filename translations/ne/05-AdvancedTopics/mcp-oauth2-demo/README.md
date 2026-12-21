# OAuth-सुरक्षित MCP अभिवादन

यो पाठ लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS प्रयोग गर्नुहोस् (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
र MCP Java SDK 2.2.0। Spring Boot को संस्करण यहाँ फेला पार्नुहोस् [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**चरण ३ · मध्यवर्ती · अनुमानित ६०–१२० मिनेट**, सेटअपबाहेक,
डाउनलोड र क्लाउड प्रावधानमा लाग्ने समय। पहिले पूरा गर्नुहोस् [Module 02 security](../../02-Security/README.md)
र [सरल प्रमाणीकरण](../../03-GettingStarted/11-simple-auth/README.md).

OAuth ले ग्राहकलाई सुरक्षित स्रोतका लागि पहुँच टोकन प्राप्त गर्न दिन्छ। यहाँ
स्रोत MCP endpoint हो, र टोकनको audience ले त्यो endpoint
पहिचान गर्छ। यो उदाहरणले आफ्नै तर्फबाट काम गर्ने प्रोग्रामका लागि client-credentials grant प्रयोग गर्छ; यसले
प्रयोगकर्ताले साइन इन गरेको देखाउँदैन।
पहुँच टोकन JSON Web Token (JWT)हो: हस्ताक्षर गरिएका दाबीहरूको एउटा समूह, जसमा
यसको जारीकर्ता, लक्षित audience र अनुमतिहरू समावेश हुन्छन्। Scope ले ग्राहकले अनुरोध गरेको अनुमति
जनाउँछ।

यो **जारीकर्ता** टोकन जारी गर्ने authorization server हो।
**वाहक टोकन** ग्राहकले लक्षित स्रोतमा पहुँच गर्न प्रस्तुत गर्ने टोकन हो,
त्यसैले यसलाई गोप्य राख्नुहोस्। सुरक्षित-स्रोतको metadata ले ग्राहकलाई कुन
स्रोत सुरक्षित छ र यसको authorization server कहाँ फेला पार्ने भन्ने बताउँछ।

> [!WARNING]
> यो स्थानीय मेसिन-देखि-मेसिन सिकाइ नमुना हो, उत्पादनका लागि पहिचान प्रदायक होइन।
> ग्राहक र टोकनहरू मेमोरीमा भण्डारण हुन्छन्, र हस्ताक्षर गर्ने कुञ्जीहरू
> सुरु हुँदा बदलिन्छन्। साझा वा स्रोत-नियन्त्रणमा रहेको client secret कहिल्यै deploy नगर्नुहोस्।

## तपाईंले के सिक्नुहुनेछ

- OAuth client credentials grant प्रयोग गरेर पहुँच टोकन जारी गर्नुहोस्।
- RFC 9728 प्रयोग गरेर सुरक्षित-स्रोतको metadata पत्ता लगाउनुहोस्।
- RFC 8707 को प्रयोग गरी MCP स्रोतका लागि टोकन अनुरोध गर्नुहोस् `resource` प्यारामिटर।
- MCP अनुरोधहरूमा JWT को issuer, audience र `mcp.access` scope प्रमाणित गर्नुहोस्।
- आधिकारिक SDK र bearer प्रमाणीकरण प्रयोग गरेर वास्तविक MCP उपकरण चलाउनुहोस्।

यो `hello` MCP उपकरण यहाँ उपलब्ध छ `/mcp`। कुनै session वा startup
handshake हुँदैन। SDK ले प्रत्येक अनुरोधका लागि metadata र HTTP headers उपलब्ध गराउँछ।

## सेटअप

PowerShell खोल्नुहोस् `05-AdvancedTopics\mcp-oauth2-demo`मा।
`OAUTH_CLIENT_SECRET` यसलाई अद्वितीय स्थानीय मानमा सेट गर्नुहोस्, र स्रोत
फाइल तथा shell इतिहासमा नराख्नुहोस्। prompt मा मान प्रविष्ट गर्नुहोस्:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` ले सेटिङहरू सूचीबद्ध गर्छ;
Spring Boot ले स्वतः लोड गर्दैन `.env` फाइलहरू।

```powershell
mvn clean verify
```

परीक्षणहरूले अस्थायी स्थानीय गोप्य मान दिन्छन्, अनियमित स्थानीय port सुरु गर्छन्, टोकन प्राप्त गर्छन्
र अभिवादन उपकरण पत्ता लगाउन र चलाउन आधिकारिक SDK प्रयोग गर्छन्।
Azure प्रमाणपत्र वा बाह्य authorization provider प्रयोग गरिँदैन।
बिल्डको अन्त्यमा `BUILD SUCCESS`देखिनुपर्छ। Maven वा Java फेला परेन भने,
माथि सूचीबद्ध संस्करणहरू स्थापना गरेर टर्मिनल फेरि खोल्नुहोस्; बिल्ड असफल भएमा,
सर्भर कमान्ड चलाउनुअघि पहिलो Maven त्रुटि पढ्नुहोस्।

## स्थानीय रूपमा चलाउनुहोस्

यो डाइरेक्टरीबाट, `OAUTH_CLIENT_SECRET` सेट भएको अवस्थामा:

```powershell
mvn spring-boot:run
```

सेवा यहाँ bind हुन्छ `127.0.0.1:8081`। MCP transport ले loopback
Host र Origin headers मात्र अनुमति दिन्छ। bearer token नभएमा 401 फर्कन्छ र त्यसमा
`WWW-Authenticate` सुरक्षित-स्रोतको metadata तर्फ सङ्केत गर्ने challenge हुन्छ:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

अर्को PowerShell टर्मिनलमा उही स्थानीय `OAUTH_CLIENT_SECRET`,
मान सेट गर्नुहोस्, त्यसपछि टोकनलाई फाइलमा नलेखी अनुरोध गर्नुहोस्:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Authorization server ले हराइरहेका वा फरक resource indicators अस्वीकार गर्छ।
Resource server ले यस demo को कुञ्जीले हस्ताक्षर गरिएका JWT मात्र स्वीकार गर्छ, जसमा
कन्फिगर गरिएको issuer, MCP स्रोतलाई audience का रूपमा र आवश्यक scope हुनुपर्छ।

`OAuthMcpProtocolTest.java` ले आधिकारिक SDK का प्रत्येक
अनुरोधमा टोकन कसरी जोड्ने भन्ने देखाउँछ:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

चलाउनुहोस् `client.discover()`, `client.tools().list()`, त्यसपछि
`client.tool("hello").arguments(Map.of()).call()`। अभिवादन
`Hello from MCP OAuth2 Demo!`हो; उपकरणको नतिजामा `resultType: "complete"`.
स्रोत र prompts खाली हुन्छन्।

उही मेमोरीभित्रको `$token`प्रयोग गरेर, Inspector मार्फत अभिवादन जाँच गर्नुहोस्:
यो वैकल्पिक चरणका लागि Node.js **26.14.0** र निर्दिष्ट Inspector प्याकेज प्राप्त गर्न
नेटवर्क पहुँच चाहिन्छ।

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

प्रोटोकलको युग स्पष्ट रूपमा दिनुहोस् र टोकनलाई फाइल तथा स्रोत
नियन्त्रणबाट टाढा राख्नुहोस्। `--stored-auth-only` ले अनपेक्षित अन्तरक्रियात्मक साइन-इन रोक्छ; यो
कमान्डले browser OAuth प्रयोग नगरी bearer token सीधै उपलब्ध गराउँछ।
अपेक्षा गर्नुहोस् `Hello from MCP OAuth2 Demo!` पूरा भएको उपकरण नतिजामा। यदि तपाईंले
401 पाउनुभयो भने, सर्भर चलिरहेको छ कि छैन, दुवै टर्मिनलमा उही गोप्य मान छ कि छैन,
र टोकन अनुरोध गर्दा `http://127.0.0.1:8081/mcp`प्रयोग गरिएको थियो कि थिएन जाँच गर्नुहोस्। काम सकिएपछि Ctrl+C
थिचेर सर्भर रोक्नुहोस्।

## आफ्नो बुझाइ जाँच्नुहोस्

यहाँ फरक API का लागि पहुँच टोकन किन पर्याप्त हुँदैन? सर्भरले टोकनको audience लाई आफ्नै
MCP स्रोतसँग तुलना गरेर जाँच गर्छ। स्थानीय नमुनाले त्यो सीमा
प्रमाणित गर्छ; यसले उत्पादनस्तरको पहिचान सेवा स्थापना गर्दैन।

## कन्टेनर

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

कन्टेनरले Java 25 प्रयोग गर्छ। प्रकाशित host port loopback-मात्र सीमित रहन्छ।
कन्टेनर चलाउनु Maven परीक्षणभन्दा अलग छ। यसलाई त्यही टर्मिनलमा चलाउनुहोस्
जहाँ `OAUTH_CLIENT_SECRET` अझै सेट छ, र Ctrl+C थिचेर रोक्नुहोस्।

स्थानीय वा वैकल्पिक कन्टेनर अभ्यासपछि, प्रत्येक PowerShell टर्मिनलमा
चलहरू र environment setting मेटाउनुहोस्:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## उत्पादन र अन्तरक्रियात्मक साइन-इन

अन्तरक्रियात्मक ग्राहकहरूका लागि बाह्य OAuth 2.1 authorization server प्रयोग गर्नुहोस्, जसमा
PKCE सहित authorization code, issuer जाँच, स्थायी कुञ्जीहरू, छोटो समयावधिका
स्रोत-बद्ध टोकन र व्यवस्थापन गरिएका प्रमाणपत्रहरू हुन्छन्। यो नमुनाको client
credentials grant ले browser साइन-इन, PKCE, CIMD वा DCR कार्यान्वयन गर्दैन।
गतिशील ग्राहक दर्ता (DCR) ले authorization server मा ग्राहक दर्ता गर्छ।
यो demo ले model-provider का टोकनहरू MCP server मा पठाउँदैन।
PKCE ले authorization code लाई यसको अनुरोध गर्ने ग्राहकसँग बाँध्छ; यसको S256
विधिले SHA-256 hash function प्रयोग गरेर challenge निकाल्छ। CIMD
(ग्राहक ID मेटाडेटा कागजातहरू) प्रकाशित metadata मार्फत ग्राहकको वर्णन गर्छन्।
यो [Entra पाठ](../mcp-security-entra/README.md) ले अन्तरक्रियात्मक
प्रवाहलाई थप विस्तारमा व्याख्या गर्छ।

स्थानीय ठेगाना परिवर्तन गरेमा, कन्फिगर गर्नुहोस् `DEMO_OAUTH_ISSUER` र
`DEMO_OAUTH_RESOURCE` टोकन अनुरोध तथा metadata सँग मिल्ने गरी सेट गर्नुहोस्, र
HTTP allowlists जाँच्नुहोस्। यो प्रक्रियाभित्रको authorization server लाई उत्पादन सेवाका रूपमा
बाहिर नदेखाउनुहोस्। Live Entra ID, बाह्य प्रदायक, Azure deployment
र कन्टेनर प्रवाहहरूका लागि प्रमाणपत्रमा निर्भर छुट्टै प्रमाणीकरण आवश्यक छ।

हेर्नुहोस् [हालका authorization आवश्यकताहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## अब के गर्ने

**अघिल्लो:** [सरल प्रमाणीकरण](../../03-GettingStarted/11-simple-auth/README.md) ·
**अर्को:** [Microsoft Entra ID र MCP authorization](../mcp-security-entra/README.md).
यो [Azure deployment डिजाइन](./apimoauth.md) वैकल्पिक उन्नत पुनरावलोकन हो।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->