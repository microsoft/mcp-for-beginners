# OAuth-सुरक्षित MCP अभिवादन

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS का उपयोग करें (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
और MCP Java SDK 2.2.0। Spring Boot का संस्करण यहाँ देखें [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**चरण 3 · मध्यवर्ती · अनुमानित 60–120 मिनट**, सेटअप को छोड़कर,
डाउनलोड और क्लाउड प्रावधान। पहले पूरा करें [मॉड्यूल 02 सुरक्षा](../../02-Security/README.md)
और [सरल प्रमाणीकरण](../../03-GettingStarted/11-simple-auth/README.md).

OAuth क्लाइंट को संरक्षित संसाधन के लिए एक्सेस टोकन प्राप्त करने देता है। यहाँ
संसाधन MCP endpoint है, और टोकन का audience उस
endpoint की पहचान करता है। यह उदाहरण अपने behalf पर काम करने वाले प्रोग्राम के लिए
client-credentials grant का उपयोग करता है; यह उपयोगकर्ता के साइन इन करने का प्रदर्शन नहीं करता।
एक्सेस टोकन एक JSON Web Token (JWT)है: claims का हस्ताक्षरित समूह, जिसमें शामिल हैं
इसका issuer, intended audience और अनुमतियाँ। Scope उस अनुमति का नाम बताता है
जिसका अनुरोध क्लाइंट करता है।

यह **issuer** authorization server है जो टोकन जारी करता है। एक
**bearer token** क्लाइंट द्वारा अपने इच्छित resource तक पहुँचने के लिए प्रस्तुत किया जाता है,
इसलिए इसे गुप्त रखें। संरक्षित-संसाधन metadata क्लाइंट को बताता है कि कौन-सा
resource सुरक्षित है और उसका authorization server कहाँ मिलेगा।

> [!WARNING]
> यह मशीन-से-मशीन संचार सीखने का स्थानीय नमूना है, production identity
> provider नहीं। क्लाइंट और टोकन मेमोरी में संग्रहीत होते हैं, और signing keys स्टार्टअप पर
> बदल जाती हैं। साझा या source-controlled client secret को कभी deploy न करें।

## आप क्या सीखेंगे

- OAuth client credentials grant से access token जारी करें।
- RFC 9728 का उपयोग करके संरक्षित-संसाधन metadata खोजें।
- RFC 8707 के `resource` parameter का उपयोग करके MCP resource के लिए token का अनुरोध करें।
- MCP अनुरोधों पर JWT issuer, audience और `mcp.access` scope का सत्यापन करें।
- आधिकारिक SDK और bearer प्रमाणीकरण का उपयोग करके वास्तविक MCP टूल कॉल करें।

यह `hello` MCP टूल यहाँ उपलब्ध है `/mcp`। कोई सत्र या स्टार्टअप
हैंडशेक नहीं है। SDK हर अनुरोध के लिए metadata और HTTP headers प्रदान करता है।

## सेटअप

PowerShell खोलें `05-AdvancedTopics\mcp-oauth2-demo`में।
`OAUTH_CLIENT_SECRET` को एक अद्वितीय स्थानीय मान पर सेट करें, इसे source
फ़ाइलों और shell history से बाहर रखें। prompt पर मान दर्ज करें:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` सेटिंग्स सूचीबद्ध करता है;
Spring Boot स्वचालित रूप से लोड नहीं करता `.env` फ़ाइलों को।

```powershell
mvn clean verify
```

टेस्ट एक अस्थायी स्थानीय secret देते हैं, एक यादृच्छिक स्थानीय port शुरू करते हैं, token प्राप्त करते हैं,
और अभिवादन टूल खोजने तथा उसे कॉल करने के लिए आधिकारिक SDK का उपयोग करते हैं।
Azure credentials या बाहरी authorization provider का उपयोग नहीं किया जाता।
बिल्ड का अंत `BUILD SUCCESS`से होना चाहिए। यदि Maven या Java नहीं मिलता,
तो ऊपर सूचीबद्ध संस्करण इंस्टॉल करें और terminal फिर खोलें; यदि बिल्ड विफल हो,
तो server command पर आगे बढ़ने के बजाय Maven की पहली त्रुटि पढ़ें।

## स्थानीय रूप से चलाएँ

इस डायरेक्टरी से, जहाँ `OAUTH_CLIENT_SECRET` सेट है:

```powershell
mvn spring-boot:run
```

सेवा bind होती है `127.0.0.1:8081`पर। MCP transport केवल loopback
Host और Origin headers की अनुमति देता है। bearer token न होने पर 401 के साथ एक
`WWW-Authenticate` challenge मिलता है, जो संरक्षित-संसाधन metadata से लिंक करता है:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

दूसरे PowerShell terminal में वही स्थानीय `OAUTH_CLIENT_SECRET`,
सेट करें, फिर token को फ़ाइल में लिखे बिना उसका अनुरोध करें:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

authorization server अनुपस्थित या अलग resource indicators को अस्वीकार करता है।
resource server केवल इस demo की key से हस्ताक्षरित JWT स्वीकार करता है, जिसमें
कॉन्फ़िगर किया गया issuer, audience के रूप में MCP resource और आवश्यक scope हो।

`OAuthMcpProtocolTest.java` हर आधिकारिक SDK
अनुरोध में token जोड़ने का तरीका दिखाता है:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

कॉल करें `client.discover()`, `client.tools().list()`, फिर
`client.tool("hello").arguments(Map.of()).call()`है; अभिवादन टूल के परिणाम में
`Hello from MCP OAuth2 Demo!`है। `resultType: "complete"`.
संसाधन और prompts खाली हैं।

उसी मेमोरी में संग्रहीत `$token`के साथ, Inspector के माध्यम से अभिवादन जाँचें:
इस वैकल्पिक चरण के लिए Node.js **26.14.0** और निर्दिष्ट Inspector package प्राप्त करने हेतु network access आवश्यक है।
प्रोटोकॉल का era स्पष्ट रूप से पास करें और token को फ़ाइलों तथा source

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

control से बाहर रखें।
अनपेक्षित इंटरैक्टिव साइन-इन को रोकता है; यह `--stored-auth-only` कमांड browser OAuth का उपयोग करने के बजाय सीधे bearer token देती है।
उम्मीद करें
कि पूरे हुए tool result में `Hello from MCP OAuth2 Demo!` दिखे। यदि आपको
401 मिलता है, तो जाँचें कि server चल रहा है, दोनों terminals में वही secret है,
और token का अनुरोध `http://127.0.0.1:8081/mcp`के लिए किया गया था। काम पूरा होने पर server रोकें
Ctrl+C से।

## अपनी समझ जाँचें

यहाँ किसी दूसरी API का access token पर्याप्त क्यों नहीं है? Server
token audience की तुलना अपने MCP resource से करता है। स्थानीय नमूना
उस सीमा का सत्यापन करता है; यह production identity service स्थापित नहीं करता।

## कंटेनर

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

कंटेनर Java 25 का उपयोग करता है। प्रकाशित host port loopback-only रहता है।
कंटेनर निष्पादन Maven टेस्ट से अलग है। इसे उस terminal में चलाएँ
जहाँ `OAUTH_CLIENT_SECRET` अभी भी सेट है, और Ctrl+C से रोकें।

स्थानीय या वैकल्पिक container अभ्यास के बाद, variables और
हर PowerShell terminal में environment setting साफ़ करें:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## उत्पादन और इंटरैक्टिव साइन-इन

इंटरैक्टिव क्लाइंट के लिए बाहरी OAuth 2.1 authorization server का उपयोग करें, जिसमें
authorization code plus PKCE, issuer checks, persistent keys, अल्पकालिक
resource-bound tokens और managed credentials हों। इस नमूने का client
credentials grant browser sign-in, PKCE, CIMD या DCR लागू नहीं करता।
Dynamic Client Registration (DCR) authorization server के साथ client को
पंजीकृत करता है। यह demo model-provider tokens को MCP server तक आगे नहीं भेजता।
PKCE authorization code को उस client से बाँधता है जिसने उसका अनुरोध किया था; इसका S256
method SHA-256 hash function का उपयोग करके challenge निकालता है। CIMD
(Client ID Metadata Documents) प्रकाशित metadata के माध्यम से client का वर्णन करता है।
यह [Entra पाठ](../mcp-security-entra/README.md) इंटरैक्टिव
flow को और विस्तार से समझाता है।

स्थानीय address बदलने पर, कॉन्फ़िगर करें `DEMO_OAUTH_ISSUER` और
`DEMO_OAUTH_RESOURCE` को token request तथा metadata के अनुरूप रखें, और
HTTP allowlists की समीक्षा करें। इस in-process authorization server को production सेवा
के रूप में expose न करें। Live Entra ID, external-provider, Azure deployment
और container flows के लिए अलग, credentials-dependent validation आवश्यक है।

देखें [मौजूदा authorization आवश्यकताएँ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## आगे क्या

**पिछला:** [सरल प्रमाणीकरण](../../03-GettingStarted/11-simple-auth/README.md) ·
**अगला:** [Microsoft Entra ID और MCP authorization](../mcp-security-entra/README.md).
यह [Azure deployment design](./apimoauth.md) एक वैकल्पिक उन्नत पुनरावलोकन है।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->