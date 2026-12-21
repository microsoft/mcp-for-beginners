# OAuth-संरक्षित MCP अभिवादन

या धड्यात लक्ष्य आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS वापरा (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
आणि MCP Java SDK 2.2.0. Spring Boot ची आवृत्ती येथे शोधा [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**टप्पा 3 · मध्यम · अंदाजे 60–120 मिनिटे**, सेटअपचा वेळ वगळून,
डाउनलोड आणि क्लाउड तरतुदीकरण. प्रथम पूर्ण करा [मॉड्यूल 02 सुरक्षा](../../02-Security/README.md)
आणि [सोपे प्रमाणीकरण](../../03-GettingStarted/11-simple-auth/README.md).

OAuth मुळे क्लायंटला संरक्षित संसाधनासाठी अॅक्सेस टोकन मिळवता येतो. येथे
संसाधन MCP एंडपॉइंट आहे आणि टोकनचा audience त्या
एंडपॉइंटची ओळख पटवतो. या उदाहरणात स्वतःच्या वतीने कार्य करणाऱ्या प्रोग्रामसाठी
client-credentials grant वापरले आहे; यात वापरकर्त्याने साइन इन करणे दाखवलेले नाही.
अॅक्सेस टोकन म्हणजे JSON Web Token (JWT): दाव्यांचा स्वाक्षरी केलेला संच, ज्यामध्ये
त्याचा issuer, अपेक्षित audience आणि परवानग्या असतात. scope म्हणजे क्लायंटने
मागितलेली परवानगी.

हा **issuer** टोकन जारी करणारा authorization server असतो. एक
**bearer token** क्लायंटकडून अपेक्षित संसाधनात प्रवेश करण्यासाठी सादर केला जातो,
म्हणून तो गुप्त ठेवा. संरक्षित-संसाधन मेटाडेटा क्लायंटला कोणते
संसाधन संरक्षित आहे आणि त्याचा authorization server कुठे शोधायचा हे सांगते.

> [!WARNING]
> हा स्थानिक मशीन-टू-मशीन शिकण्याचा नमुना आहे; उत्पादनासाठीचा identity
> provider नाही. क्लायंट आणि टोकन मेमरीमध्ये साठवले जातात आणि स्वाक्षरीच्या कळा
> स्टार्टअपवेळी बदलतात. सामायिक किंवा सोर्स-नियंत्रित क्लायंट सिक्रेट कधीही तैनात करू नका.

## तुम्ही काय शिकाल

- OAuth client credentials grant वापरून अॅक्सेस टोकन जारी करा.
- RFC 9728 वापरून संरक्षित-संसाधन मेटाडेटा शोधा.
- RFC 8707 चा वापर करून MCP संसाधनासाठी टोकन मागवा; त्यासाठी `resource` पॅरामीटर वापरा.
- MCP विनंत्यांवरील JWT issuer, audience आणि `mcp.access` scope पडताळा.
- अधिकृत SDK आणि bearer प्रमाणीकरण वापरून प्रत्यक्ष MCP टूल कॉल करा.

हे `hello` MCP टूल येथे उपलब्ध आहे `/mcp`. कोणतेही सत्र किंवा स्टार्टअप
हँडशेक नाही. SDK प्रत्येक विनंतीसाठी मेटाडेटा आणि HTTP headers पुरवतो.

## सेटअप

PowerShell उघडा `05-AdvancedTopics\mcp-oauth2-demo`मध्ये. सेट करा
`OAUTH_CLIENT_SECRET` एका विशिष्ट स्थानिक मूल्यावर; ते सोर्स
फाइल्स आणि शेल इतिहासात येणार नाही याची काळजी घ्या. प्रॉम्प्टवर मूल्य प्रविष्ट करा:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` सेटिंग्ज दाखवते;
Spring Boot आपोआप लोड करत नाही `.env` फाइल्स.

```powershell
mvn clean verify
```

चाचण्यांमध्ये तात्पुरते स्थानिक सिक्रेट दिले जाते, यादृच्छिक स्थानिक पोर्ट सुरू केला जातो, टोकन मिळवले जाते
आणि अभिवादन टूल शोधून कॉल करण्यासाठी अधिकृत SDK वापरले जाते.
Azure क्रेडेन्शियल्स किंवा बाह्य authorization provider वापरले जात नाहीत.
बिल्डचा शेवट `BUILD SUCCESS`ने झाला पाहिजे. Maven किंवा Java सापडत नसल्यास,
वरील आवृत्त्या स्थापित करा आणि टर्मिनल पुन्हा उघडा; बिल्ड अयशस्वी झाल्यास,
सर्व्हर कमांडकडे जाण्याऐवजी Maven मधील पहिली त्रुटी वाचा.

## स्थानिक पातळीवर चालवा

या डिरेक्टरीमधून, `OAUTH_CLIENT_SECRET` सेट केलेले असताना:

```powershell
mvn spring-boot:run
```

सेवा येथे bind होते `127.0.0.1:8081`. MCP transport फक्त loopback
Host आणि Origin headers स्वीकारतो. bearer token नसल्यास, संरक्षित-संसाधन मेटाडेटाकडे निर्देश करणारे
`WWW-Authenticate` challenge देऊन 401 प्रतिसाद मिळतो:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

दुसऱ्या PowerShell टर्मिनलमध्ये तेच स्थानिक `OAUTH_CLIENT_SECRET`,
सेट करा, मग टोकन फाइलमध्ये न लिहिता त्याची विनंती करा:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Authorization server गहाळ किंवा वेगळे resource indicators नाकारतो.
Resource server फक्त या डेमोच्या कळीने स्वाक्षरी केलेले JWTs स्वीकारतो, ज्यात
कॉन्फिगर केलेला issuer, audience म्हणून MCP संसाधन आणि आवश्यक scope असतो.

`OAuthMcpProtocolTest.java` प्रत्येक अधिकृत
SDK विनंतीसोबत टोकन जोडून दाखवते:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

कॉल करा `client.discover()`, `client.tools().list()`, मग
`client.tool("hello").arguments(Map.of()).call()`. अभिवादन आहे
`Hello from MCP OAuth2 Demo!`; टूलच्या निकालात आहे `resultType: "complete"`.
संसाधने आणि प्रॉम्प्ट रिकामे आहेत.

त्याच मेमरीतील `$token`वापरून Inspector मधून अभिवादन तपासा:
या ऐच्छिक टप्प्यासाठी Node.js **26.14.0** आणि नमूद केलेले Inspector पॅकेज मिळवण्यासाठी नेटवर्क प्रवेश आवश्यक आहे.
नमूद केलेले Inspector पॅकेज.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

प्रोटोकॉलचा कालखंड स्पष्टपणे द्या आणि टोकन फाइल्स व सोर्स
कंट्रोलपासून दूर ठेवा. `--stored-auth-only` अनपेक्षित परस्परसंवादी साइन-इन टाळते; ही
कमांड ब्राउझर OAuth वापरण्याऐवजी bearer token थेट पुरवते.
अपेक्षा करा `Hello from MCP OAuth2 Demo!` पूर्ण झालेल्या टूल निकालात. जर
401 मिळाला, तर सर्व्हर चालू आहे का, दोन्ही टर्मिनलमध्ये तेच सिक्रेट आहे का,
आणि टोकनची विनंती `http://127.0.0.1:8081/mcp`साठी केली होती का ते तपासा. काम झाल्यावर सर्व्हर
Ctrl+C वापरून थांबवा.

## तुमचे आकलन तपासा

येथे वेगळ्या API साठीचे अॅक्सेस टोकन पुरेसे का नाही? सर्व्हर टोकनचा audience
स्वतःच्या MCP संसाधनाशी पडताळतो. हा स्थानिक नमुना ती सीमा
पडताळतो; तो उत्पादनासाठीची identity सेवा स्थापन करत नाही.

## कंटेनर

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

कंटेनर Java 25 वापरतो. प्रकाशित host port फक्त loopback साठीच उपलब्ध राहतो.
कंटेनरमधील अंमलबजावणी Maven चाचण्यांपासून वेगळी आहे. ज्या टर्मिनलमध्ये
अजूनही `OAUTH_CLIENT_SECRET` सेट आहे तिथे चालवा आणि Ctrl+C वापरून थांबवा.

स्थानिक किंवा ऐच्छिक कंटेनर सरावानंतर, प्रत्येक PowerShell टर्मिनलमधील व्हेरिएबल्स आणि
environment सेटिंग काढून टाका:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## उत्पादन आणि परस्परसंवादी साइन-इन

परस्परसंवादी क्लायंटसाठी बाह्य OAuth 2.1 authorization server वापरा; त्यात
authorization code आणि PKCE, issuer तपासणी, कायमस्वरूपी कळा, अल्पकालीन
संसाधन-बद्ध टोकन्स आणि व्यवस्थापित क्रेडेन्शियल्स वापरा. या नमुन्यातील client
credentials grant ब्राउझर साइन-इन, PKCE, CIMD किंवा DCR लागू करत नाही.
डायनॅमिक क्लायंट नोंदणी (DCR) authorization server कडे क्लायंटची नोंदणी करते. हा डेमो model-provider टोकन्स MCP सर्व्हरकडे पुढे पाठवत नाही.
हा डेमो model-provider टोकन्स MCP सर्व्हरकडे पुढे पाठवत नाही.
PKCE authorization code त्याची विनंती करणाऱ्या क्लायंटशी बांधते; त्याची S256
पद्धत SHA-256 हॅश फंक्शन वापरून challenge तयार करते. CIMD म्हणजे
(क्लायंट आयडी मेटाडेटा दस्तऐवज) प्रकाशित मेटाडेटाद्वारे क्लायंटचे वर्णन करतात.
हे [Entra धडा](../mcp-security-entra/README.md) परस्परसंवादी
प्रवाह अधिक तपशीलाने स्पष्ट करतो.

स्थानिक पत्ता बदलत असल्यास, कॉन्फिगर करा `DEMO_OAUTH_ISSUER` आणि
`DEMO_OAUTH_RESOURCE` टोकन विनंती व मेटाडेटाशी सुसंगतपणे; तसेच
HTTP allowlists तपासा. या इन-प्रोसेस authorization server ला उत्पादन सेवा म्हणून उघडे करू नका.
प्रत्यक्ष Entra ID, बाह्य-provider, Azure तैनाती
आणि कंटेनर प्रवाहांसाठी स्वतंत्रपणे क्रेडेन्शियल्सवर अवलंबून पडताळणी आवश्यक आहे.

पहा [सध्याच्या authorization आवश्यकता](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## पुढे काय

**मागील:** [सोपे प्रमाणीकरण](../../03-GettingStarted/11-simple-auth/README.md) ·
**पुढील:** [Microsoft Entra ID आणि MCP authorization](../mcp-security-entra/README.md).
हे [Azure तैनातीचे डिझाइन](./apimoauth.md) ऐच्छिक प्रगत पुनरावलोकन आहे.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->