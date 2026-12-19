# MCP सुरक्षा नियंत्रण

यह पाठ लक्षित करता है [MCP Specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**स्तर:** उन्नत संदर्भ। **अनुमानित समय:** सेटअप को छोड़कर 40 मिनट।

**पूर्वापेक्षाएँ:** पहले पूरा करें [सुरक्षा पाठ](./README.md) और
[सुरक्षा सर्वोत्तम प्रथाओं का संदर्भ](./mcp-security-best-practices.md) ।
टोकन का **ऑडियंस** उसकी अभिप्रेत सेवा की पहचान करता है; **स्कोप** किसी
अनुमत कार्रवाई का नाम बताता है। नीचे प्रयुक्त OAuth और अनुरोध-मॉडल की शर्तें [उन्नत शब्दावली](./README.md#terms-for-the-advanced-references)
परिभाषित करती हैं। YAML ब्लॉक
उदाहरणार्थ नीतियाँ हैं, निष्पादन योग्य कॉन्फ़िगरेशन नहीं।

## सीखने के उद्देश्य

इस संदर्भ को पढ़ने के बाद, आप यह कर सकेंगे:

- अनुरोधित कार्रवाई को प्राधिकरण, स्थिति और सामग्री-प्रबंधन नियंत्रणों से जोड़ना।
- पहचानना कि कोई नियंत्रण क्या करता है और किस चीज़ के स्वतंत्र सत्यापन की अभी भी आवश्यकता है।

## नियंत्रणों का उपयोग

पहली समीक्षा के लिए, अनुभाग 1–4 पढ़ें: अनुरोध प्राधिकरण, टोकन, स्थिति,
और अविश्वसनीय सामग्री। कोई वास्तविक कार्रवाई चुनें और कॉलर,
संसाधन, आवश्यक अनुमति तथा सत्यापन विफल होने पर होने वाली कार्रवाई दर्ज करें।
अनुभाग 5–9 में अधिक जटिल प्रणालियों के लिए अतिरिक्त प्रॉक्सी, पृथक्करण, आपूर्ति-श्रृंखला और संचालन
नियंत्रण शामिल हैं।

**जाँच:** कॉलर के पास एक वैध टोकन और किसी अन्य उपयोगकर्ता का हैंडल है।
क्या सर्वर उस उपयोगकर्ता का डेटा लौटा सकता है? नहीं। उसे यह जाँचना होगा कि प्रमाणित
कॉलर को उस हैंडल का उपयोग करने की अनुमति है; हैंडल का अनुमान लगाना कठिन होना
स्वामित्व का प्रमाण नहीं है। उदाहरणार्थ YAML को उत्पादन कॉन्फ़िगरेशन में कॉपी न करें।

> **वर्तमान मानक:** यह दस्तावेज़ इसके अनुरूप है
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> और आधिकारिक
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

इन नियंत्रणों के साथ [वर्तमान प्राधिकरण आवश्यकताओं](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
और मॉड्यूल की [अनुरोध-मॉडल और OAuth चेकलिस्ट](./README.md#secure-the-current-request-model)
का उपयोग करें। निष्पादन योग्य [प्राधिकरण नमूना](./samples/cimd-dcr-auth/README.md)
आधुनिक-केवल HTTP सर्विंग के साथ SDK 2.4.0 का उपयोग करता है।

## अनुरोध सीमाएँ

प्रत्येक POST को स्वतंत्र रूप से अधिकृत करें। प्रति-अनुरोध आरक्षित `_meta`
फ़ील्ड और उनसे मेल खाते `MCP-Protocol-Version`, `Mcp-Method`अनिवार्य करें, साथ ही लागू
`Mcp-Name` हेडर। मान्य करें `Host` और मौजूद `Origin`को भी, जिसमें
प्रॉक्सी के पीछे भी शामिल है; फ़ॉरवर्ड किए गए हेडर पर भरोसा केवल स्पष्ट रूप से विश्वसनीय प्रॉक्सी से करें।
इसमें कोई इनिशियलाइज़ेशन हैंडशेक, सेशन ID, GET इवेंट एंडपॉइंट या
MCP में सेशन-व्यापी अनुमति अनुदान नहीं है `2026-07-28`.

उपयोग करें `server/discover` क्षमताओं के लिए। कॉलर-निर्भर कैश किए गए परिणामों को
निजी रखें (`cacheScope: "private"`); `ttlMs` ताज़गी का संकेत है, अनुमति
को दरकिनार करने का तरीका नहीं। परिणामों में `resultType`का उपयोग होता है; MRTR रीट्राई में
`inputResponses` और अपारदर्शी `requestState` शामिल होते हैं, और उन्हें मूल कॉल जैसी ही प्राधिकरण
जाँचों से गुज़रना चाहिए। संवेदनशील स्थिति को छेड़छाड़,
अलग-अलग उपयोगकर्ताओं के बीच पुनः उपयोग, समाप्ति और रीप्ले से सुरक्षित रखें।

Model Context Protocol (MCP) उन्नत सुरक्षा नियंत्रणों के साथ काफ़ी परिपक्व हुआ है, जो पारंपरिक सॉफ़्टवेयर सुरक्षा और AI-विशिष्ट खतरों—दोनों को संबोधित करते हैं। यह दस्तावेज़ OWASP MCP Top 10 ढाँचे के अनुरूप सुरक्षित MCP कार्यान्वयन के लिए व्यापक सुरक्षा नियंत्रण प्रदान करता है।

## 🏔️ व्यावहारिक सुरक्षा प्रशिक्षण

व्यावहारिक सुरक्षा कार्यान्वयन का अनुभव पाने के लिए, हम अनुशंसा करते हैं **[MCP Security Summit Workshop (शेरपा)](https://azure-samples.github.io/sherpa/)** — Azure में MCP सर्वरों को सुरक्षित करने के लिए एक व्यापक, मार्गदर्शित अभियान, जिसमें "कमज़ोर → शोषण → सुधार → सत्यापन" पद्धति अपनाई जाती है।

इस दस्तावेज़ के सभी सुरक्षा नियंत्रण इनके अनुरूप हैं **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, जो OWASP MCP Top 10 जोखिमों के लिए संदर्भ आर्किटेक्चर और Azure-विशिष्ट कार्यान्वयन मार्गदर्शन प्रदान करता है।

## **अनिवार्य सुरक्षा आवश्यकताएँ**

### **MCP Specification के महत्वपूर्ण निषेध:**

> **निषिद्ध**: MCP सर्वरों को **कदापि नहीं** ऐसे टोकन स्वीकार करने चाहिए जो स्पष्ट रूप से MCP सर्वर के लिए जारी नहीं किए गए हों
>
> **प्रतिबंधित**: MCP सर्वरों को **कदापि नहीं** स्टेट हैंडल के स्वामित्व को प्रमाणीकरण मानना चाहिए
>
> **आवश्यक**: प्राधिकरण लागू करने वाले MCP सर्वरों को **अवश्य** सभी आने वाले अनुरोधों का सत्यापन करना चाहिए
>
> **अनिवार्य**: स्थिर तृतीय-पक्ष क्लाइंट ID का उपयोग करने वाले MCP प्रॉक्सी सर्वरों को
> **अवश्य** प्राधिकरण अग्रेषित करने से पहले प्रत्येक MCP क्लाइंट की सहमति लेनी चाहिए

---

## 1. **प्रमाणीकरण और प्राधिकरण नियंत्रण**

### **बाहरी पहचान प्रदाता एकीकरण**

**MCP Specification `2026-07-28`** MCP सर्वरों को बाहरी पहचान प्रदाताओं को
प्रमाणीकरण सौंपने की अनुमति देता है। HTTP
ट्रांसपोर्ट के लिए प्राधिकरण का मूल्यांकन प्रत्येक अनुरोध पर किया जाता है; स्थानीय stdio सर्वर क्रेडेंशियल
अपने परिवेश से प्राप्त करते हैं।

**संबोधित OWASP MCP जोखिम**: [MCP07 - अपर्याप्त प्रमाणीकरण और प्राधिकरण](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**सुरक्षा लाभ:**
1. **कस्टम प्रमाणीकरण जोखिम कम करता है**: स्वयं पहचान प्रदाता लागू करने से बचाता है; फिर भी आपके सर्वर को टोकन मान्य करने और अनुमतियाँ लागू करने की आवश्यकता है
2. **एंटरप्राइज़-स्तरीय सुरक्षा**: उन्नत सुरक्षा सुविधाओं वाले Microsoft Entra ID जैसे स्थापित पहचान प्रदाताओं का लाभ उठाता है
3. **केंद्रीकृत पहचान प्रबंधन**: उपयोगकर्ता जीवनचक्र प्रबंधन, अभिगम नियंत्रण और अनुपालन ऑडिटिंग को सरल बनाता है
4. **बहु-कारक प्रमाणीकरण**: एंटरप्राइज़ पहचान प्रदाताओं की MFA क्षमताएँ विरासत में मिलती हैं
5. **सशर्त अभिगम नीतियाँ**: जोखिम-आधारित अभिगम नियंत्रणों और अनुकूलनीय प्रमाणीकरण का लाभ मिलता है

**कार्यान्वयन आवश्यकताएँ:**
- **क्लाइंट पंजीकरण**: Client ID Metadata Documents या
  पूर्व-पंजीकरण को प्राथमिकता दें; अप्रचलित Dynamic Client Registration का उपयोग केवल
  संगतता के लिए करें
- **टोकन ऑडियंस सत्यापन**: सत्यापित करें कि सभी टोकन स्पष्ट रूप से MCP सर्वर के लिए जारी किए गए हैं
- **जारीकर्ता सत्यापन**: मान्य करें कि टोकन जारीकर्ता अपेक्षित पहचान प्रदाता से मेल खाता है
- **हस्ताक्षर सत्यापन**: टोकन की अखंडता का क्रिप्टोग्राफ़िक सत्यापन
- **समाप्ति लागू करना**: टोकन की वैधता-अवधि सीमाओं को सख्ती से लागू करना
- **स्कोप सत्यापन**: सुनिश्चित करें कि टोकन में अनुरोधित कार्रवाइयों के लिए उपयुक्त अनुमतियाँ हों
- **डिस्कवरी**: RFC 9728 Protected Resource Metadata प्रकाशित करें और उसका
  URL `WWW-Authenticate`में घोषित करें; प्राधिकरण सर्वर मेटाडेटा खोजें
  संसाधन से, न कि किसी अविश्वसनीय टोकन से
- **प्राधिकरण कोड प्रवाह**: PKCE अनिवार्य करें **S256**, सटीक रीडायरेक्ट URI, और
  RFC 8707 `resource` को प्राधिकरण और टोकन—दोनों अनुरोधों में
- **प्रतिक्रिया जारीकर्ता**: मौजूद RFC 9207 की तुलना `iss` जारीकर्ता से सटीक रूप से करें
  रीडायरेक्ट से पहले दर्ज किए गए जारीकर्ता से; विज्ञापन न होने पर भी ऐसा करें।
  समर्थन का विज्ञापन करने पर, कोड एक्सचेंज करने से पहले इसकी अनुपस्थिति को अस्वीकार करें
- **क्रेडेंशियल बाइंडिंग**: जारीकर्ता के आधार पर पंजीकरण और टोकन संग्रहित करें;
  प्राधिकरण सर्वर बदलने पर नया पंजीकरण प्राप्त करें
- **मेटाडेटा फ़ेच**: CIMD लागू करें/OAuth ईग्रेस एलाउलिस्ट, हल किए गए पते का
  सत्यापन, रीडायरेक्ट का पुनः सत्यापन और आकार/सीमाएँ, ताकि SSRF रोका जा सके

### **प्राधिकरण लॉजिक सुरक्षा**

**महत्वपूर्ण नियंत्रण:**
- **व्यापक प्राधिकरण ऑडिट**: सभी प्राधिकरण निर्णय बिंदुओं की नियमित सुरक्षा समीक्षाएँ
- **सुरक्षित विफलता के डिफ़ॉल्ट**: जब प्राधिकरण लॉजिक निश्चित निर्णय न ले सके, तो अभिगम अस्वीकार करें
- **अनुमति सीमाएँ**: विशेषाधिकार के विभिन्न स्तरों और संसाधन अभिगम के बीच स्पष्ट पृथक्करण
- **ऑडिट लॉगिंग**: सुरक्षा निगरानी के लिए सभी प्राधिकरण निर्णयों की पूरी लॉगिंग
- **नियमित अभिगम समीक्षाएँ**: उपयोगकर्ता अनुमतियों और विशेषाधिकार असाइनमेंट का आवधिक सत्यापन

## 2. **टोकन सुरक्षा और पासथ्रू-रोधी नियंत्रण**

**संबोधित OWASP MCP जोखिम**: [MCP01 - टोकन का कुप्रबंधन और गोपनीय जानकारी का उजागर होना](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **टोकन पासथ्रू की रोकथाम**

**टोकन पासथ्रू स्पष्ट रूप से निषिद्ध है** MCP Authorization Specification में महत्वपूर्ण सुरक्षा जोखिमों के कारण:

**संबोधित सुरक्षा जोखिम:**
- **नियंत्रणों को दरकिनार करना**: दर-सीमा, अनुरोध सत्यापन और ट्रैफ़िक निगरानी जैसे आवश्यक सुरक्षा नियंत्रणों को दरकिनार करता है
- **जवाबदेही जोखिम**: यह अस्पष्ट कर सकता है कि कोई कार्रवाई किस क्लाइंट और मध्यस्थ ने की, जिससे ऑडिट और घटना-जाँच कठिन होती है
- **प्रॉक्सी-आधारित डेटा निष्कासन**: दुर्भावनापूर्ण पक्षों को अनधिकृत डेटा अभिगम के लिए सर्वरों को प्रॉक्सी के रूप में उपयोग करने देता है
- **विश्वास सीमा उल्लंघन**: टोकन के स्रोत के बारे में डाउनस्ट्रीम सेवा की विश्वास-धारणाओं को तोड़ता है
- **पार्श्व गति**: कई सेवाओं में समझौता किए गए टोकन हमले के विस्तार को बढ़ाते हैं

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

### **सुरक्षित टोकन प्रबंधन पद्धतियाँ**

**सर्वोत्तम प्रथाएँ:**
- **अल्पकालिक टोकन**: टोकन को बार-बार बदलकर जोखिम-अवधि घटाएँ
- **ज़रूरत के समय जारी करना**: टोकन केवल विशिष्ट कार्रवाइयों के लिए आवश्यक होने पर जारी करें
- **सुरक्षित संग्रहण**: हार्डवेयर सुरक्षा मॉड्यूल (HSM) या सुरक्षित कुंजी वॉल्ट का उपयोग करें
- **टोकन बाइंडिंग**: अभिप्रेत MCP के लिए टोकन ऑडियंस और जारीकर्ता मान्य करें
  संसाधन, क्लाइंट और कार्रवाई
- **निगरानी और अलर्टिंग**: टोकन के दुरुपयोग या अनधिकृत अभिगम के पैटर्न की वास्तविक-समय पहचान

## 3. **एप्लिकेशन स्थिति सुरक्षा नियंत्रण**

### **स्टेट हैंडल अपहरण की रोकथाम**

**संबोधित हमले के तरीके:**
- **हैंडल का अनुमान लगाना**: अनुमानित पहचानकर्ता किसी अन्य कॉलर की स्थिति उजागर करते हैं
- **अलग-अलग उपयोगकर्ताओं के बीच पुनः उपयोग**: चुराए गए हैंडल का उपयोग किसी दूसरी पहचान के साथ किया जाता है
- **अंतर्निहित प्राधिकरण**: हैंडल के स्वामित्व को गलत तरीके से
  अभिगम का प्रमाण माना जाता है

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
- **HTTPS अनिवार्य करना**: दूरस्थ HTTP ट्रांसपोर्ट के लिए HTTPS अनिवार्य करें
- **क्रेडेंशियल प्रबंधन**: प्रत्येक HTTP अनुरोध पर प्राधिकरण भेजें और मान्य करें
- **stdio पृथक्करण**: स्थानीय stdio सर्वरों को प्रक्रिया पृथक्करण और
  परिवेश क्रेडेंशियल नियंत्रणों के माध्यम से सुरक्षित रखें

### **स्टेटफुल बनाम स्टेटलेस संबंधी विचार**

MCP `2026-07-28` प्रोटोकॉल स्तर पर स्टेटलेस है। फिर भी एप्लिकेशन
एक टूल कॉल से स्पष्ट हैंडल लौटाकर और बाद की कॉलों में
सामान्य तर्क के रूप में उसे स्वीकार करके स्थिति बनाए रख सकते हैं।

- स्थिति को किसी एक ट्रांसपोर्ट कनेक्शन से स्वतंत्र रूप से संग्रहित करें।
- सर्वर-साइड पर स्टेट हैंडल को प्रमाणित प्रधान से बाँधें।
- हैंडल को नाम मानें, बियरर क्रेडेंशियल नहीं।
- पुराने हैंडल के लिए समाप्ति और पुनर्प्राप्ति व्यवहार तय करें।

## 4. **AI-विशिष्ट सुरक्षा नियंत्रण**

**संबोधित OWASP MCP जोखिम**:
- [MCP06 - इंटेंट फ़्लो में हेरफेर](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - टूल पॉइज़निंग](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - कमांड इंजेक्शन और निष्पादन](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **प्रॉम्प्ट इंजेक्शन से बचाव**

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

- **इनपुट सत्यापन**: तर्कों पर स्कीमा और व्यावसायिक बाध्यताएँ लागू करें;
  टूल आउटपुट, प्राप्त सामग्री और मेटाडेटा को अविश्वसनीय डेटा मानें—कभी भी
  निर्देश या अधिकार नहीं
- **सामग्री सीमा की परिभाषा**: सिस्टम निर्देशों और उपयोगकर्ता सामग्री के बीच स्पष्ट पृथक्करण
- **निर्देश पदानुक्रम**: परस्पर विरोधी निर्देशों के लिए उचित प्राथमिकता नियम
- **आउटपुट निगरानी**: संभावित रूप से हानिकारक या परिवर्तित आउटपुट की पहचान

### **टूल पॉइज़निंग की रोकथाम**

**टूल सुरक्षा ढाँचा:**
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
- **रोलबैक क्षमताएँ**: टूल के पिछले संस्करणों पर लौटने की क्षमता
- **बदलाव ऑडिटिंग**: टूल परिभाषा में बदलावों का संपूर्ण इतिहास
- **जोखिम आकलन**: टूल सुरक्षा स्थिति का स्वचालित मूल्यांकन

## 5. **कन्फ्यूज़्ड डेप्युटी हमले की रोकथाम**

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
- **उपयोगकर्ता सहमति सत्यापन**: स्थिर तृतीय-पक्ष क्लाइंट का उपयोग करने वाली MCP प्रॉक्सी
  ID को प्राधिकरण अग्रेषित करने से पहले प्रत्येक क्लाइंट की सहमति लेनी होगी
- **रीडायरेक्ट URI सत्यापन**: रीडायरेक्ट गंतव्यों का सख्त, श्वेतसूची-आधारित सत्यापन
- **प्राधिकरण कोड सुरक्षा**: एक बार उपयोग की बाध्यता वाले अल्पकालिक कोड
- **क्लाइंट पहचान सत्यापन**: क्लाइंट क्रेडेंशियल और मेटाडेटा का मज़बूत सत्यापन

## 6. **टूल निष्पादन सुरक्षा**

### **सैंडबॉक्सिंग और पृथक्करण**

**कंटेनर-आधारित पृथक्करण:**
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

**प्रक्रिया पृथक्करण:**
- **अलग-अलग प्रक्रिया संदर्भ**: प्रत्येक टूल निष्पादन पृथक प्रक्रिया स्थान में
- **अंतर-प्रक्रिया संचार**: सत्यापन सहित सुरक्षित IPC तंत्र
- **प्रक्रिया निगरानी**: रनटाइम व्यवहार विश्लेषण और विसंगति पहचान
- **संसाधन प्रवर्तन**: CPU, मेमोरी और I/O संचालन पर कठोर सीमाएँ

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

**आपूर्ति-श्रृंखला खतरे की पहचान:**
- **निर्भरता स्वास्थ्य निगरानी**: सभी निर्भरताओं का सुरक्षा समस्याओं के लिए निरंतर आकलन
- **खतरा खुफ़िया एकीकरण**: उभरते आपूर्ति-श्रृंखला खतरों पर वास्तविक-समय अपडेट
- **व्यवहार विश्लेषण**: बाहरी घटकों के असामान्य व्यवहार की पहचान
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

### **रीयल-टाइम खतरे का पता लगाना**

**व्यवहार विश्लेषण:**
- **उपयोगकर्ता व्यवहार विश्लेषण (UBA)**: उपयोगकर्ता की असामान्य पहुँच संबंधी गतिविधियों का पता लगाना
- **इकाई व्यवहार विश्लेषण (EBA)**: MCP सर्वर और टूल के व्यवहार की निगरानी
- **मशीन लर्निंग द्वारा विसंगति का पता लगाना**: AI-संचालित सुरक्षा खतरों की पहचान
- **खतरा खुफिया जानकारी का सहसंबंध**: देखी गई गतिविधियों का ज्ञात हमले के तरीकों से मिलान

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

### **फॉरेंसिक क्षमताएँ**

**जाँच सहायता:**
- **ऑडिट ट्रेल का संरक्षण**: क्रिप्टोग्राफ़िक अखंडता के साथ अपरिवर्तनीय लॉगिंग
- **साक्ष्य संग्रह**: प्रासंगिक सुरक्षा आर्टिफ़ैक्ट का स्वचालित संग्रह
- **समयरेखा का पुनर्निर्माण**: सुरक्षा घटनाओं तक पहुँचने वाली घटनाओं का विस्तृत क्रम
- **प्रभाव का आकलन**: समझौते के दायरे और डेटा के उजागर होने का मूल्यांकन

## **सुरक्षा वास्तुकला के प्रमुख सिद्धांत**

### **बहुस्तरीय सुरक्षा**
- **सुरक्षा की कई परतें**: सुरक्षा वास्तुकला में विफलता का कोई एकल बिंदु नहीं
- **अनावश्यक नियंत्रण**: महत्वपूर्ण कार्यों के लिए एक-दूसरे पर आच्छादित सुरक्षा उपाय
- **विफलता-सुरक्षित तंत्र**: सिस्टम में त्रुटि या हमले की स्थिति में सुरक्षित डिफ़ॉल्ट

### **ज़ीरो ट्रस्ट कार्यान्वयन**
- **कभी भरोसा न करें, हमेशा सत्यापित करें**: सभी इकाइयों और अनुरोधों का निरंतर सत्यापन
- **न्यूनतम विशेषाधिकार का सिद्धांत**: सभी घटकों के लिए न्यूनतम पहुँच अधिकार
- **माइक्रो-सेगमेंटेशन**: सूक्ष्म नेटवर्क और पहुँच नियंत्रण

### **निरंतर सुरक्षा विकास**
- **खतरों के बदलते परिदृश्य के अनुरूप ढलना**: उभरते खतरों से निपटने के लिए नियमित अपडेट
- **सुरक्षा नियंत्रणों की प्रभावशीलता**: नियंत्रणों का निरंतर मूल्यांकन और सुधार
- **विशिष्टताओं का अनुपालन**: बदलते MCP सुरक्षा मानकों के अनुरूपता

---

## **कार्यान्वयन संसाधन**

### **आधिकारिक MCP दस्तावेज़ीकरण**
- [MCP विशिष्टता (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP सुरक्षा के सर्वोत्तम तरीके](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP प्राधिकरण विशिष्टता](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP सुरक्षा संसाधन**
- [OWASP MCP Azure सुरक्षा गाइड](https://microsoft.github.io/mcp-azure-security-guide/) - Azure कार्यान्वयन के साथ व्यापक OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP के आधिकारिक MCP सुरक्षा जोखिम
- [MCP सुरक्षा शिखर सम्मेलन कार्यशाला (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure पर MCP के लिए व्यावहारिक सुरक्षा प्रशिक्षण

### **Microsoft सुरक्षा समाधान**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **सुरक्षा मानक**
- [OAuth 2.0 सुरक्षा के सर्वोत्तम तरीके (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [बड़े भाषा मॉडल के लिए OWASP Top 10](https://genai.owasp.org/)
- [NIST साइबर सुरक्षा ढाँचा](https://www.nist.gov/cyberframework)

---

> **महत्वपूर्ण:** ये सुरक्षा नियंत्रण MCP Specification को दर्शाते हैं
> `2026-07-28`. मानकों में बदलाव जारी रहने के कारण, हमेशा इसकी जाँच करें
> [वर्तमान आधिकारिक दस्तावेज़ीकरण](https://modelcontextprotocol.io/specification/2026-07-28/)
> के अनुसार।

## मुख्य बात

हर विश्वास सीमा के लिए नियंत्रण चुनें, फिर कार्यान्वयन की पुष्टि करें;
उदाहरण नीति सूचियाँ प्रवर्तन का विकल्प नहीं हैं।

## आगे क्या है

- पिछला: [MCP सुरक्षा के सर्वोत्तम तरीके](./mcp-security-best-practices.md)
- वापस जाएँ: [सुरक्षा पाठ](./README.md)
- मुख्य यात्रा जारी रखें: [सरल प्रमाणीकरण](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->