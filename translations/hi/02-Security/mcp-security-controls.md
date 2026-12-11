# MCP सुरक्षा नियंत्रण

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**स्तर:** उन्नत संदर्भ। **अनुमानित समय:** सेटअप को छोड़कर 40 मिनट।

**पूर्वापेक्षाएँ:** पहले [सुरक्षा पाठ](./README.md) और
[सुरक्षा संबंधी सर्वोत्तम अभ्यास संदर्भ](./mcp-security-best-practices.md) पूरा करें।
टोकन का **ऑडियंस** उस इच्छित सेवा की पहचान करता है जिसके लिए वह जारी किया गया है; **स्कोप** किसी
अनुमत कार्रवाई का नाम बताता है। नीचे दिए गए [उन्नत शब्द](./README.md#terms-for-the-advanced-references)
यहाँ उपयोग किए गए OAuth और अनुरोध-मॉडल के शब्दों को परिभाषित करते हैं। YAML ब्लॉक
केवल उदाहरणात्मक नीतियाँ हैं, निष्पादन योग्य कॉन्फ़िगरेशन नहीं।

## सीखने के उद्देश्य

इस संदर्भ को पढ़ने के बाद, आप यह कर सकेंगे:

- अनुरोधित कार्रवाई को प्राधिकरण, स्थिति और सामग्री-प्रबंधन नियंत्रणों से जोड़ना।
- पहचानना कि कोई नियंत्रण क्या करता है और किन बातों का स्वतंत्र सत्यापन अभी भी आवश्यक है।

## नियंत्रणों का उपयोग करें

पहली समीक्षा के लिए, अनुभाग 1–4 पढ़ें: अनुरोध प्राधिकरण, टोकन, स्थिति,
और अविश्वसनीय सामग्री। कोई वास्तविक कार्रवाई चुनें और दर्ज करें कि कॉलर कौन है,
संसाधन क्या है, आवश्यक अनुमति क्या है, और सत्यापन विफल होने पर क्या होता है।
अनुभाग 5–9 में अधिक जटिल प्रणालियों के लिए अतिरिक्त प्रॉक्सी, आइसोलेशन, आपूर्ति-श्रृंखला और संचालन
नियंत्रण शामिल हैं।

**जाँचें:** कॉलर के पास एक मान्य टोकन है और किसी अन्य उपयोगकर्ता का हैंडल है।
क्या सर्वर उस उपयोगकर्ता का डेटा लौटा सकता है? नहीं। उसे यह जाँचना होगा कि प्रमाणित
कॉलर को उस हैंडल का उपयोग करने की अनुमति है; ऐसा हैंडल जिसका अनुमान लगाना कठिन हो, वह
स्वामित्व का प्रमाण नहीं है। उदाहरणात्मक YAML को उत्पादन कॉन्फ़िगरेशन में कॉपी न करें।

> **वर्तमान मानक:** यह दस्तावेज़ निम्नलिखित को दर्शाता है
> [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> और आधिकारिक
> [MCP सुरक्षा संबंधी सर्वोत्तम अभ्यास](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

इन नियंत्रणों के साथ [वर्तमान प्राधिकरण आवश्यकताओं](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
और मॉड्यूल की [अनुरोध-मॉडल और OAuth चेकलिस्ट](./README.md#secure-the-current-request-model)
का उपयोग करें। निष्पादन योग्य [प्राधिकरण नमूना](./samples/cimd-dcr-auth/README.md)
आधुनिक-केवल HTTP सेवा के साथ SDK 2.4.0 का उपयोग करता है।

## अनुरोध सीमाएँ

प्रत्येक POST को अलग से अधिकृत करें। प्रति-अनुरोध आरक्षित `_meta`
फ़ील्ड और उनसे मेल खाने वाले `MCP-Protocol-Version`, `Mcp-Method`तथा लागू
`Mcp-Name` हेडर आवश्यक करें। सत्यापित करें `Host` और मौजूद `Origin`भी, जिसमें प्रॉक्सी के पीछे का मामला शामिल है;
फ़ॉरवर्ड किए गए हेडर पर केवल स्पष्ट रूप से विश्वसनीय प्रॉक्सी से आने पर भरोसा करें।
MCP में इनिशियलाइज़ेशन हैंडशेक, सत्र ID, GET इवेंट एंडपॉइंट या
सत्र-व्यापी अनुमति प्रदान करने की सुविधा नहीं है `2026-07-28`.

क्षमताओं के लिए `server/discover` का उपयोग करें। कॉलर पर निर्भर कैश किए गए परिणामों को
निजी रखें (`cacheScope: "private"`); `ttlMs` यह ताज़गी का संकेत है, अनुमति
को दरकिनार करने का आधार नहीं। परिणामों में `resultType`का उपयोग होता है; MRTR रीट्राई में
`inputResponses` और अपारदर्शी `requestState` शामिल होते हैं और मूल कॉल की तरह ही प्राधिकरण
जाँच की आवश्यकता होती है। संवेदनशील स्थिति को छेड़छाड़,
अलग-अलग उपयोगकर्ताओं के बीच दोबारा उपयोग, समाप्ति और रीप्ले से सुरक्षित रखें।

मॉडल कॉन्टेक्स्ट प्रोटोकॉल (MCP) पारंपरिक सॉफ़्टवेयर सुरक्षा और AI-विशिष्ट खतरों, दोनों को संबोधित करने वाले बेहतर सुरक्षा नियंत्रणों के साथ काफ़ी विकसित हुआ है। यह दस्तावेज़ OWASP MCP Top 10 फ़्रेमवर्क के अनुरूप सुरक्षित MCP कार्यान्वयनों के लिए व्यापक सुरक्षा नियंत्रण प्रदान करता है।

## 🏔️ व्यावहारिक सुरक्षा प्रशिक्षण

सुरक्षा कार्यान्वयन का व्यावहारिक अनुभव प्राप्त करने के लिए, हम इसकी अनुशंसा करते हैं **[MCP सुरक्षा समिट कार्यशाला (शेरपा)](https://azure-samples.github.io/sherpa/)** - Azure में MCP सर्वरों को सुरक्षित करने के लिए एक व्यापक, मार्गदर्शित अभियान, जिसमें "कमज़ोर → शोषण → सुधार → सत्यापन" पद्धति अपनाई जाती है।

इस दस्तावेज़ के सभी सुरक्षा नियंत्रण इसके अनुरूप हैं **[OWASP MCP Azure सुरक्षा मार्गदर्शिका](https://microsoft.github.io/mcp-azure-security-guide/)**, जो OWASP MCP Top 10 जोखिमों के लिए संदर्भ आर्किटेक्चर और Azure-विशिष्ट कार्यान्वयन मार्गदर्शन प्रदान करती है।

## **अनिवार्य सुरक्षा आवश्यकताएँ**

### **MCP विनिर्देश के महत्वपूर्ण निषेध:**

> **निषिद्ध**: MCP सर्वर **को ऐसा कोई भी टोकन** स्वीकार नहीं करना चाहिए जो स्पष्ट रूप से MCP सर्वर के लिए जारी न किया गया हो
>
> **निषेध**: MCP सर्वर **को** स्टेट हैंडल का होना प्रमाणीकरण नहीं मानना चाहिए
>
> **आवश्यक**: प्राधिकरण लागू करने वाले MCP सर्वर **को** आने वाले सभी अनुरोधों का सत्यापन करना चाहिए
>
> **अनिवार्य**: स्थिर तृतीय-पक्ष क्लाइंट ID का उपयोग करने वाले MCP प्रॉक्सी सर्वर
> **को** प्राधिकरण अग्रेषित करने से पहले प्रत्येक MCP क्लाइंट की सहमति प्राप्त करनी चाहिए

---

## 1. **प्रमाणीकरण और प्राधिकरण नियंत्रण**

### **बाहरी पहचान प्रदाता एकीकरण**

**MCP विनिर्देश `2026-07-28`** MCP सर्वरों को प्रमाणीकरण
बाहरी पहचान प्रदाताओं को सौंपने की अनुमति देता है। HTTP
ट्रांसपोर्ट के लिए प्राधिकरण का मूल्यांकन हर अनुरोध पर किया जाता है; स्थानीय stdio सर्वर क्रेडेंशियल
अपने परिवेश से प्राप्त करते हैं।

**संबोधित OWASP MCP जोखिम**: [MCP07 - अपर्याप्त प्रमाणीकरण और प्राधिकरण](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**सुरक्षा लाभ:**
1. **कस्टम प्रमाणीकरण के जोखिम घटाता है**: स्वयं पहचान प्रदाता लागू करने की आवश्यकता नहीं रहती; फिर भी आपके सर्वर को टोकन सत्यापित करने और अनुमतियाँ लागू करने की ज़रूरत है
2. **एंटरप्राइज़-स्तरीय सुरक्षा**: उन्नत सुरक्षा सुविधाओं वाले Microsoft Entra ID जैसे स्थापित पहचान प्रदाताओं का लाभ उठाता है
3. **केंद्रीकृत पहचान प्रबंधन**: उपयोगकर्ता जीवनचक्र प्रबंधन, अभिगम नियंत्रण और अनुपालन ऑडिटिंग को सरल बनाता है
4. **बहु-कारक प्रमाणीकरण**: एंटरप्राइज़ पहचान प्रदाताओं की MFA क्षमताएँ प्राप्त करता है
5. **सशर्त अभिगम नीतियाँ**: जोखिम-आधारित अभिगम नियंत्रण और अनुकूली प्रमाणीकरण का लाभ मिलता है

**कार्यान्वयन आवश्यकताएँ:**
- **क्लाइंट पंजीकरण**: Client ID Metadata Documents या
  पूर्व-पंजीकरण को प्राथमिकता दें; हटाए जा चुके Dynamic Client Registration का उपयोग केवल
  संगतता के लिए करें
- **टोकन ऑडियंस सत्यापन**: सत्यापित करें कि सभी टोकन स्पष्ट रूप से MCP सर्वर के लिए जारी किए गए हैं
- **जारीकर्ता सत्यापन**: मान्य करें कि टोकन जारीकर्ता अपेक्षित पहचान प्रदाता से मेल खाता है
- **हस्ताक्षर सत्यापन**: टोकन की अखंडता का क्रिप्टोग्राफ़िक सत्यापन
- **समाप्ति लागू करना**: टोकन की अवधि सीमाओं को सख़्ती से लागू करना
- **स्कोप सत्यापन**: सुनिश्चित करें कि टोकन में अनुरोधित कार्रवाइयों के लिए उपयुक्त अनुमतियाँ हैं
- **डिस्कवरी**: RFC 9728 Protected Resource Metadata प्रकाशित करें और उसका
  URL `WWW-Authenticate`में घोषित करें; प्राधिकरण सर्वर का मेटाडेटा
  किसी अप्रमाणित टोकन से नहीं, बल्कि संसाधन से खोजें
- **प्राधिकरण कोड फ़्लो**: PKCE आवश्यक करें **S256**, सटीक रीडायरेक्ट URI, और
  RFC 8707 `resource` को प्राधिकरण और टोकन, दोनों अनुरोधों में शामिल करें
- **प्रतिक्रिया जारीकर्ता**: यदि RFC 9207 मौजूद हो, तो उसकी तुलना `iss` जारीकर्ता से हूबहू करें
  जिसे रीडायरेक्ट करने से पहले दर्ज किया गया था, भले ही इसका विज्ञापन न किया गया हो; इसकी अनुपस्थिति अस्वीकार करें
  यदि सर्वर ने समर्थन का विज्ञापन किया था, तो कोड का आदान-प्रदान करने से पहले
- **क्रेडेंशियल बाइंडिंग**: पंजीकरण और टोकन जारीकर्ता के आधार पर संग्रहीत करें;
  प्राधिकरण सर्वर बदलने पर नया पंजीकरण प्राप्त करें
- **मेटाडेटा फ़ेच**: CIMD लागू करें/OAuth की आउटबाउंड ट्रैफ़िक अनुमति-सूचियाँ, समाधान किए गए पतों का
  सत्यापन, रीडायरेक्ट का दोबारा सत्यापन और आकार व/समय सीमाएँ लागू करें, ताकि SSRF रोका जा सके

### **प्राधिकरण लॉजिक सुरक्षा**

**महत्वपूर्ण नियंत्रण:**
- **व्यापक प्राधिकरण ऑडिट**: प्राधिकरण निर्णय के सभी बिंदुओं की नियमित सुरक्षा समीक्षाएँ
- **सुरक्षित विफलता के डिफ़ॉल्ट**: जब प्राधिकरण लॉजिक निश्चित निर्णय न ले सके, तो अभिगम अस्वीकार करें
- **अनुमति सीमाएँ**: अलग-अलग विशेषाधिकार स्तरों और संसाधन अभिगम के बीच स्पष्ट पृथक्करण
- **ऑडिट लॉगिंग**: सुरक्षा निगरानी के लिए सभी प्राधिकरण निर्णयों की पूरी लॉगिंग
- **नियमित अभिगम समीक्षाएँ**: उपयोगकर्ता अनुमतियों और विशेषाधिकार आवंटनों का समय-समय पर सत्यापन

## 2. **टोकन सुरक्षा और पासथ्रू-रोधी नियंत्रण**

**संबोधित OWASP MCP जोखिम**: [MCP01 - टोकन का कुप्रबंधन और सीक्रेट का खुलासा](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **टोकन पासथ्रू की रोकथाम**

**टोकन पासथ्रू पर स्पष्ट रूप से प्रतिबंध है** गंभीर सुरक्षा जोखिमों के कारण MCP प्राधिकरण विनिर्देश में:

**संबोधित सुरक्षा जोखिम:**
- **नियंत्रणों को दरकिनार करना**: दर-सीमा, अनुरोध सत्यापन और ट्रैफ़िक निगरानी जैसे आवश्यक सुरक्षा नियंत्रणों को दरकिनार करता है
- **जवाबदेही का जोखिम**: यह छिपा सकता है कि कार्रवाई किस क्लाइंट और मध्यस्थ ने की, जिससे ऑडिट और घटना की जाँच कठिन हो जाती है
- **प्रॉक्सी-आधारित डेटा निष्कासन**: दुर्भावनापूर्ण पक्षों को अनधिकृत डेटा अभिगम के लिए सर्वरों को प्रॉक्सी के रूप में उपयोग करने देता है
- **विश्वास सीमा का उल्लंघन**: टोकन के स्रोत के बारे में डाउनस्ट्रीम सेवा की विश्वास संबंधी धारणाओं को तोड़ता है
- **पार्श्व गति**: कई सेवाओं में समझौता किए गए टोकन हमले को और व्यापक बना सकते हैं

**कार्यान्वयन नियंत्रण:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **सुरक्षित टोकन प्रबंधन के तरीके**

**सर्वोत्तम अभ्यास:**
- **अल्पकालिक टोकन**: टोकन को बार-बार बदलकर जोखिम की अवधि घटाएँ
- **आवश्यकता के समय जारी करना**: टोकन केवल विशिष्ट कार्रवाइयों के लिए आवश्यक होने पर जारी करें
- **सुरक्षित संग्रहण**: हार्डवेयर सुरक्षा मॉड्यूल (HSM) या सुरक्षित कुंजी वॉल्ट का उपयोग करें
- **टोकन बाइंडिंग**: इच्छित MCP के लिए टोकन ऑडियंस और जारीकर्ता सत्यापित करें
  संसाधन, क्लाइंट और कार्रवाई
- **निगरानी और अलर्टिंग**: टोकन के दुरुपयोग या अनधिकृत अभिगम के पैटर्न का रीयल-टाइम पता लगाना

## 3. **एप्लिकेशन स्थिति सुरक्षा नियंत्रण**

### **स्टेट हैंडल हाइजैकिंग की रोकथाम**

**संबोधित हमले के तरीके:**
- **हैंडल का अनुमान लगाना**: अनुमान लगाने योग्य पहचानकर्ता किसी अन्य कॉलर की स्थिति उजागर करते हैं
- **अलग-अलग उपयोगकर्ताओं के बीच दोबारा उपयोग**: चुराए गए हैंडल का उपयोग किसी दूसरी पहचान के साथ किया जाता है
- **अंतर्निहित प्राधिकरण**: हैंडल का होना ग़लती से
  अभिगम के प्रमाण के रूप में माना जाता है

**स्टेट हैंडल नियंत्रण:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**ट्रांसपोर्ट सुरक्षा:**
- **HTTPS लागू करना**: दूरस्थ HTTP ट्रांसपोर्ट के लिए HTTPS आवश्यक करें
- **क्रेडेंशियल प्रबंधन**: हर HTTP अनुरोध पर प्राधिकरण भेजें और सत्यापित करें
- **stdio आइसोलेशन**: प्रक्रिया आइसोलेशन और
  परिवेश-आधारित क्रेडेंशियल नियंत्रणों के ज़रिए स्थानीय stdio सर्वरों को सुरक्षित रखें

### **स्टेटफुल बनाम स्टेटलेस संबंधी विचार**

MCP `2026-07-28` प्रोटोकॉल स्तर पर स्टेटलेस है। एप्लिकेशन फिर भी
एक टूल कॉल से स्पष्ट हैंडल लौटाकर और बाद की कॉलों में उसे
सामान्य आर्ग्युमेंट के रूप में स्वीकार करके स्थिति बनाए रख सकते हैं।

- किसी एक ट्रांसपोर्ट कनेक्शन से स्वतंत्र रूप से स्थिति संग्रहीत करें।
- सर्वर-साइड पर स्टेट हैंडल को प्रमाणित प्रिंसिपल से बाँधें।
- हैंडल को नाम मानें, बियरर क्रेडेंशियल नहीं।
- पुराने हैंडल के लिए समाप्ति और पुनर्प्राप्ति का व्यवहार तय करें।

## 4. **AI-विशिष्ट सुरक्षा नियंत्रण**

**संबोधित OWASP MCP जोखिम**:
- [MCP06 - इंटेंट फ़्लो में हेरफेर](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - टूल पॉइज़निंग](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - कमांड इंजेक्शन और निष्पादन](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **प्रॉम्प्ट इंजेक्शन से सुरक्षा**

**Microsoft Prompt Shields एकीकरण:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**कार्यान्वयन नियंत्रण:**

- **इनपुट सत्यापन**: आर्ग्युमेंट पर स्कीमा और व्यावसायिक सीमाएँ लागू करें;
  टूल आउटपुट, प्राप्त सामग्री और मेटाडेटा को अविश्वसनीय डेटा मानें—कभी भी
  निर्देश या प्राधिकार नहीं
- **सामग्री सीमाओं की परिभाषा**: सिस्टम निर्देशों और उपयोगकर्ता सामग्री के बीच स्पष्ट पृथक्करण
- **निर्देश पदानुक्रम**: परस्पर-विरोधी निर्देशों के लिए उचित प्राथमिकता नियम
- **आउटपुट निगरानी**: संभावित रूप से हानिकारक या छेड़छाड़ किए गए आउटपुट का पता लगाना

### **टूल पॉइज़निंग की रोकथाम**

**टूल सुरक्षा फ़्रेमवर्क:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**गतिशील टूल प्रबंधन:**
- **अनुमोदन वर्कफ़्लो**: टूल में बदलाव के लिए उपयोगकर्ता की स्पष्ट सहमति
- **रोलबैक क्षमता**: टूल के पिछले संस्करणों पर वापस जाने की क्षमता
- **बदलाव ऑडिटिंग**: टूल परिभाषा में बदलावों का पूरा इतिहास
- **जोखिम आकलन**: टूल की सुरक्षा स्थिति का स्वचालित मूल्यांकन

## 5. **कन्फ़्यूज़्ड डिप्टी हमले की रोकथाम**

### **OAuth प्रॉक्सी सुरक्षा**

**हमला-रोकथाम नियंत्रण:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**कार्यान्वयन आवश्यकताएँ:**
- **क्लाइंट पंजीकरण**: पूर्व-पंजीकरण या Client ID Metadata
  Documents को प्राथमिकता दें; Dynamic Client Registration को संगतता के लिए वैकल्पिक उपाय मानें
- **उपयोगकर्ता की सहमति का सत्यापन**: स्थिर तृतीय-पक्ष क्लाइंट का उपयोग करने वाली MCP प्रॉक्सी
  को प्राधिकरण अग्रेषित करने से पहले प्रत्येक क्लाइंट की सहमति प्राप्त करनी होगी
- **रीडायरेक्ट URI सत्यापन**: रीडायरेक्ट गंतव्यों का सख़्त, अनुमति-सूची-आधारित सत्यापन
- **प्राधिकरण कोड की सुरक्षा**: एक बार उपयोग सुनिश्चित करने वाले अल्पकालिक कोड
- **क्लाइंट पहचान सत्यापन**: क्लाइंट क्रेडेंशियल और मेटाडेटा का मज़बूत सत्यापन

## 6. **टूल निष्पादन सुरक्षा**

### **सैंडबॉक्सिंग और आइसोलेशन**

**कंटेनर-आधारित आइसोलेशन:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**प्रक्रिया आइसोलेशन:**
- **अलग-अलग प्रक्रिया संदर्भ**: हर टूल निष्पादन के लिए पृथक प्रक्रिया स्थान
- **अंतर-प्रक्रिया संचार**: सत्यापन सहित सुरक्षित IPC तंत्र
- **प्रक्रिया निगरानी**: रनटाइम व्यवहार का विश्लेषण और असामान्यता का पता लगाना
- **संसाधन प्रवर्तन**: CPU, मेमोरी और I/O ऑपरेशनों पर कठोर सीमाएँ

### **न्यूनतम विशेषाधिकार का कार्यान्वयन**

**अनुमति प्रबंधन:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **आपूर्ति-श्रृंखला सुरक्षा नियंत्रण**

**संबोधित OWASP MCP जोखिम**: [MCP04 - सॉफ़्टवेयर आपूर्ति-श्रृंखला हमले और निर्भरता से छेड़छाड़](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **निर्भरता सत्यापन**

**व्यापक घटक सुरक्षा:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **निरंतर निगरानी**

**आपूर्ति-श्रृंखला खतरों का पता लगाना:**
- **निर्भरता की स्थिति की निगरानी**: सभी निर्भरताओं में सुरक्षा समस्याओं के लिए निरंतर आकलन
- **खतरा जानकारी एकीकरण**: उभरते आपूर्ति-श्रृंखला खतरों पर रीयल-टाइम अपडेट
- **व्यवहार विश्लेषण**: बाहरी घटकों में असामान्य व्यवहार का पता लगाना
- **स्वचालित प्रतिक्रिया**: समझौता किए गए घटकों को तुरंत अलग करना

## 8. **निगरानी और पहचान नियंत्रण**

**संबोधित OWASP MCP जोखिम**: [MCP08 - ऑडिट और टेलीमेट्री का अभाव](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **सुरक्षा सूचना और घटना प्रबंधन (SIEM)**

**व्यापक लॉगिंग रणनीति:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **वास्तविक समय में खतरे का पता लगाना**

**व्यवहार विश्लेषिकी:**
- **उपयोगकर्ता व्यवहार विश्लेषिकी (UBA)**: उपयोगकर्ता की असामान्य पहुँच के तरीकों का पता लगाना
- **इकाई व्यवहार विश्लेषिकी (EBA)**: MCP सर्वर और टूल के व्यवहार की निगरानी
- **मशीन लर्निंग द्वारा विसंगति का पता लगाना**: AI-संचालित सुरक्षा खतरों की पहचान
- **खतरे की जानकारी का सहसंबंध**: देखी गई गतिविधियों का ज्ञात हमले के तरीकों से मिलान

## 9. **घटना प्रतिक्रिया और पुनर्प्राप्ति**

### **स्वचालित प्रतिक्रिया क्षमताएँ**

**तत्काल प्रतिक्रिया कार्रवाइयाँ:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **फोरेंसिक क्षमताएँ**

**जाँच में सहायता:**
- **ऑडिट ट्रेल का संरक्षण**: क्रिप्टोग्राफ़िक अखंडता के साथ अपरिवर्तनीय लॉगिंग
- **साक्ष्य संग्रह**: प्रासंगिक सुरक्षा आर्टिफ़ैक्ट का स्वचालित संग्रह
- **समयरेखा का पुनर्निर्माण**: सुरक्षा घटनाओं तक पहुँचाने वाली घटनाओं का विस्तृत क्रम
- **प्रभाव का आकलन**: समझौते के दायरे और डेटा के उजागर होने का मूल्यांकन

## **सुरक्षा आर्किटेक्चर के प्रमुख सिद्धांत**

### **गहन सुरक्षा**
- **सुरक्षा की कई परतें**: सुरक्षा आर्किटेक्चर में विफलता का कोई एकल बिंदु नहीं
- **अतिरेक नियंत्रण**: महत्वपूर्ण कार्यों के लिए एक-दूसरे पर परतदार सुरक्षा उपाय
- **विफलता-सुरक्षित तंत्र**: सिस्टम में त्रुटि या हमले की स्थिति में सुरक्षित डिफ़ॉल्ट

### **ज़ीरो ट्रस्ट कार्यान्वयन**
- **कभी भरोसा न करें, हमेशा सत्यापित करें**: सभी इकाइयों और अनुरोधों का निरंतर सत्यापन
- **न्यूनतम विशेषाधिकार का सिद्धांत**: सभी घटकों के लिए न्यूनतम पहुँच अधिकार
- **माइक्रो-सेगमेंटेशन**: सूक्ष्म नेटवर्क और पहुँच नियंत्रण

### **निरंतर सुरक्षा विकास**
- **खतरे के परिदृश्य के अनुसार अनुकूलन**: उभरते खतरों से निपटने के लिए नियमित अपडेट
- **सुरक्षा नियंत्रणों की प्रभावशीलता**: नियंत्रणों का निरंतर मूल्यांकन और सुधार
- **विशिष्टताओं का अनुपालन**: विकसित होते MCP सुरक्षा मानकों के अनुरूपता

---

## **कार्यान्वयन संसाधन**

### **आधिकारिक MCP दस्तावेज़ीकरण**
- [MCP विशिष्टता (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP सुरक्षा की सर्वोत्तम प्रथाएँ](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP प्राधिकरण विशिष्टता](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP सुरक्षा संसाधन**
- [OWASP MCP Azure सुरक्षा मार्गदर्शिका](https://microsoft.github.io/mcp-azure-security-guide/) - Azure कार्यान्वयन सहित व्यापक OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - आधिकारिक OWASP MCP सुरक्षा जोखिम
- [MCP सुरक्षा शिखर सम्मेलन कार्यशाला (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure पर MCP के लिए व्यावहारिक सुरक्षा प्रशिक्षण

### **Microsoft सुरक्षा समाधान**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **सुरक्षा मानक**
- [OAuth 2.0 सुरक्षा की सर्वोत्तम प्रथाएँ (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [बड़े भाषा मॉडल के लिए OWASP Top 10](https://genai.owasp.org/)
- [NIST साइबर सुरक्षा रूपरेखा](https://www.nist.gov/cyberframework)

---

> **महत्वपूर्ण:** ये सुरक्षा नियंत्रण MCP विशिष्टता को प्रतिबिंबित करते हैं
> `2026-07-28`. हमेशा इसके विरुद्ध सत्यापन करें
> [वर्तमान आधिकारिक दस्तावेज़ीकरण](https://modelcontextprotocol.io/specification/2026-07-28/)
> क्योंकि मानक लगातार विकसित होते रहते हैं।

## मुख्य निष्कर्ष

हर विश्वास सीमा के लिए नियंत्रण चुनें, फिर कार्यान्वयन को सत्यापित करें;
उदाहरण नीति सूचियाँ प्रवर्तन का विकल्प नहीं हैं।

## आगे क्या

- पिछला: [MCP सुरक्षा की सर्वोत्तम प्रथाएँ](./mcp-security-best-practices.md)
- वापस जाएँ: [सुरक्षा पाठ](./README.md)
- मुख्य यात्रा जारी रखें: [सरल प्रमाणीकरण](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->