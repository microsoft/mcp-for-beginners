# MCP सुरक्षा नियंत्रणे

हा धडा यांना लक्ष्य करतो [MCP Specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**स्तर:** प्रगत संदर्भ. **अंदाजे वेळ:** ४० मिनिटे, सेटअपचा वेळ वगळून.

**पूर्वतयारी:** आधी पूर्ण करा [सुरक्षा धडा](./README.md) आणि
[सुरक्षा सर्वोत्तम पद्धतींचा संदर्भ](./mcp-security-best-practices.md) प्रथम.
टोकनचा **प्रेक्षक** त्याची अपेक्षित सेवा ओळखतो; तर **स्कोप** यामध्ये
परवानगी असलेली क्रिया नमूद असते. खालील [प्रगत संज्ञा](./README.md#terms-for-the-advanced-references)
पुढे वापरलेल्या OAuth आणि विनंती-मॉडेलमधील संज्ञा स्पष्ट करतात. YAML ब्लॉक्स या
उदाहरणार्थ धोरणे आहेत; ती कार्यान्वित करता येणारी कॉन्फिगरेशन नाहीत.

## अभ्यासाची उद्दिष्टे

हा संदर्भ वाचल्यानंतर, तुम्ही पुढील गोष्टी करू शकाल:

- विनंती केलेल्या क्रियेचा संबंध प्राधिकरण, स्थिती आणि सामग्री हाताळणीच्या नियंत्रणांशी जोडणे.
- एखादे नियंत्रण काय करते आणि स्वतंत्रपणे काय पडताळणे आवश्यक आहे हे ओळखणे.

## नियंत्रणे वापरा

पहिल्या पुनरावलोकनासाठी, विभाग 1–4 वाचा: विनंती प्राधिकरण, टोकन, स्थिती,
आणि अविश्वसनीय सामग्री. एखादी प्रत्यक्ष क्रिया निवडा आणि कॉल करणारा,
संसाधन, आवश्यक परवानगी आणि पडताळणी अयशस्वी झाल्यास काय होते याची नोंद करा.
अधिक गुंतागुंतीच्या प्रणालींसाठी विभाग 5–9 मध्ये प्रॉक्सी, विलगीकरण, पुरवठा-साखळी आणि
ऑपरेशन्सविषयक अतिरिक्त नियंत्रणे समाविष्ट आहेत.

**तपासा:** कॉल करणाऱ्याकडे वैध टोकन आहे आणि दुसऱ्या वापरकर्त्याशी संबंधित हँडल आहे.
सर्व्हर त्या वापरकर्त्याचा डेटा परत देऊ शकतो का? नाही. प्रमाणीकृत
कॉल करणाऱ्याला ते हँडल वापरण्याची परवानगी आहे का हे त्याने तपासले पाहिजे; अंदाज न लावता येणारे हँडल म्हणजे
मालकीचा पुरावा नाही. उदाहरणार्थ YAML प्रत उत्पादन कॉन्फिगरेशनमध्ये कॉपी करू नका.

> **सध्याचे मानक:** हा दस्तऐवज यानुसार आहे
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> आणि अधिकृत
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

वापरा [सध्याच्या प्राधिकरण आवश्यकता](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
आणि या मॉड्यूलची [विनंती-मॉडेल आणि OAuth तपासणीसूची](./README.md#secure-the-current-request-model)
या नियंत्रणांसोबत. कार्यान्वित करता येणारा [प्राधिकरण नमुना](./samples/cimd-dcr-auth/README.md)
आधुनिक HTTP सर्व्हिंगसह SDK 2.4.0 वापरतो.

## विनंतीच्या सीमा

प्रत्येक POST विनंतीला स्वतंत्रपणे प्राधिकृत करा. राखीव प्रति-विनंती `_meta`
फील्ड आणि त्यांच्याशी जुळणारे `MCP-Protocol-Version`, `Mcp-Method`तसेच लागू असलेले
`Mcp-Name` हेडर आवश्यक ठेवा. पडताळा `Host` आणि उपस्थित `Origin`हे देखील, अगदी
प्रॉक्सीमागे असतानाही; फॉरवर्ड केलेल्या हेडरवर फक्त स्पष्टपणे विश्वासार्ह प्रॉक्सीकडून आल्यासच विश्वास ठेवा.
MCP मध्ये इनिशियलायझेशन हँडशेक, सेशन ID, GET इव्हेंट एंडपॉइंट किंवा
सेशनभर लागू असणारी परवानगी मंजुरी नसते `2026-07-28`.

वापरा `server/discover` क्षमतांसाठी. कॉल करणाऱ्यावर अवलंबून असलेले कॅश केलेले परिणाम
खाजगी ठेवा (`cacheScope: "private"`); `ttlMs` हा ताजेपणाचा संकेत आहे; परवानगी
बगल देण्यासाठी नाही. परिणामांमध्ये `resultType`वापरले जाते; MRTR पुनर्प्रयत्नांमध्ये
`inputResponses` आणि अपारदर्शक `requestState` असतात; मूळ कॉलप्रमाणेच त्यांनाही प्राधिकरणाच्या तपासण्या आवश्यक आहेत.
संवेदनशील स्थितीमध्ये फेरफार,
वेगवेगळ्या वापरकर्त्यांमध्ये पुनर्वापर, कालबाह्यता आणि रीप्ले यांपासून संरक्षण करा.

Model Context Protocol (MCP) यामध्ये लक्षणीय प्रगती झाली असून, पारंपरिक सॉफ्टवेअर सुरक्षा आणि AI-विशिष्ट धोके या दोन्हींना हाताळणारी वर्धित सुरक्षा नियंत्रणे समाविष्ट झाली आहेत. OWASP MCP Top 10 आराखड्याशी सुसंगत सुरक्षित MCP अंमलबजावणीसाठी हा दस्तऐवज सर्वसमावेशक सुरक्षा नियंत्रणे देतो.

## 🏔️ प्रत्यक्ष सुरक्षा प्रशिक्षण

सुरक्षा अंमलबजावणीचा व्यावहारिक अनुभव मिळवण्यासाठी, आम्ही शिफारस करतो **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - "असुरक्षित → शोषण → दुरुस्ती → पडताळणी" पद्धतीने Azure मधील MCP सर्व्हर सुरक्षित करण्याची सर्वसमावेशक मार्गदर्शित मोहीम.

या दस्तऐवजातील सर्व सुरक्षा नियंत्रणे यांच्याशी सुसंगत आहेत **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, यामध्ये OWASP MCP Top 10 धोक्यांसाठी संदर्भ आर्किटेक्चर आणि Azure-विशिष्ट अंमलबजावणी मार्गदर्शन दिले आहे.

## **अनिवार्य सुरक्षा आवश्यकता**

### **MCP Specification मधील गंभीर प्रतिबंध:**

> **निषिद्ध**: MCP सर्व्हरनी **अजिबात** MCP सर्व्हरसाठी स्पष्टपणे जारी न केलेले कोणतेही टोकन स्वीकारू नयेत
>
> **प्रतिबंधित**: MCP सर्व्हरनी **अजिबात** स्थिती हँडलचा ताबा असणे म्हणजे प्रमाणीकरण असे मानू नये
>
> **आवश्यक**: प्राधिकरणाची अंमलबजावणी करणाऱ्या MCP सर्व्हरनी **अवश्य** येणाऱ्या सर्व विनंत्यांची पडताळणी केली पाहिजे
>
> **अनिवार्य**: स्थिर तृतीय-पक्ष क्लायंट ID वापरणाऱ्या MCP प्रॉक्सी सर्व्हरनी
> **अवश्य** प्राधिकरण पुढे पाठवण्यापूर्वी प्रत्येक MCP क्लायंटची संमती घ्यावी

---

## 1. **प्रमाणीकरण आणि प्राधिकरण नियंत्रणे**

### **बाह्य ओळख-प्रदाता एकत्रीकरण**

**MCP Specification `2026-07-28`** MCP सर्व्हरना पुढील गोष्टी सोपवण्याची परवानगी देते
बाह्य ओळख-प्रदात्यांकडे प्रमाणीकरण. HTTP
ट्रान्सपोर्टसाठी प्राधिकरणाचे मूल्यमापन प्रत्येक विनंतीनुसार केले जाते; स्थानिक stdio सर्व्हर क्रेडेन्शियल्स
त्यांच्या वातावरणातून मिळवतात.

**हाताळला जाणारा OWASP MCP धोका**: [MCP07 - अपुरे प्रमाणीकरण आणि प्राधिकरण](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**सुरक्षा फायदे:**
1. **सानुकूल प्रमाणीकरणाचे धोके कमी होतात**: स्वतः ओळख-प्रदाता अंमलात आणण्याची गरज टळते; तरीही सर्व्हरने टोकनची पडताळणी आणि परवानग्यांची अंमलबजावणी केली पाहिजे
2. **एंटरप्राइझ-स्तरीय सुरक्षा**: प्रगत सुरक्षा वैशिष्ट्यांसह Microsoft Entra ID सारख्या प्रस्थापित ओळख-प्रदात्यांचा लाभ घेते
3. **केंद्रीकृत ओळख व्यवस्थापन**: वापरकर्ता जीवनचक्र व्यवस्थापन, प्रवेश नियंत्रण आणि अनुपालन लेखापरीक्षण सुलभ करते
4. **बहु-घटक प्रमाणीकरण**: एंटरप्राइझ ओळख-प्रदात्यांच्या MFA क्षमतांचा लाभ मिळतो
5. **सशर्त प्रवेश धोरणे**: जोखमीवर आधारित प्रवेश नियंत्रण आणि अनुकूल प्रमाणीकरणाचा लाभ मिळतो

**अंमलबजावणी आवश्यकता:**
- **क्लायंट नोंदणी**: Client ID Metadata Documents किंवा
  पूर्वनोंदणीला प्राधान्य द्या; मागास सुसंगततेसाठीच नापसंत केलेली Dynamic Client Registration वापरा
  सुसंगतता
- **टोकन प्रेक्षक पडताळणी**: सर्व टोकन MCP सर्व्हरसाठी स्पष्टपणे जारी केले आहेत याची पडताळणी करा
- **जारीकर्ता पडताळणी**: टोकनचा जारीकर्ता अपेक्षित ओळख-प्रदात्याशी जुळतो याची पडताळणी करा
- **स्वाक्षरी पडताळणी**: टोकनची अखंडता क्रिप्टोग्राफिक पद्धतीने पडताळा
- **कालबाह्यता अंमलबजावणी**: टोकनच्या वैधता-मर्यादांची कठोर अंमलबजावणी
- **स्कोप पडताळणी**: विनंती केलेल्या क्रियांसाठी टोकनमध्ये योग्य परवानग्या आहेत याची खात्री करा
- **शोध**: RFC 9728 Protected Resource Metadata प्रकाशित करा आणि त्याची
  URL येथे जाहीर करा `WWW-Authenticate`; अधिकृतता सर्व्हरचा मेटाडेटा
  अप्रमाणित टोकनवरून नव्हे, तर संसाधनावरून शोधा
- **प्राधिकरण कोड प्रवाह**: PKCE आवश्यक करा **S256**, अचूक redirect URI आणि
  RFC 8707 `resource` प्राधिकरण तसेच टोकन विनंत्यांमध्ये
- **प्रतिसाद जारीकर्ता**: उपस्थित RFC 9207 ची तुलना `iss` जारीकर्त्याशी तंतोतंत करा
  रीडायरेक्ट करण्यापूर्वी नोंदवलेल्या जारीकर्त्याशी; जाहीर केले नसले तरीही. जारीकर्त्याने समर्थन जाहीर केले असल्यास, त्याची अनुपस्थिती नाकारा
  कोडची देवाणघेवाण करण्यापूर्वी
- **क्रेडेन्शियल बाइंडिंग**: जारीकर्त्यानुसार नोंदणी आणि टोकन साठवा;
  प्राधिकरण सर्व्हर बदलताना नवीन नोंदणी मिळवा
- **मेटाडेटा फेच**: CIMD लागू करा/OAuth आउटबाउंड कनेक्शनसाठी अनुमत-सूची, निराकरण केलेल्या पत्त्यांची
  पडताळणी, रीडायरेक्टची पुनर्पडताळणी आणि आकार/आणि वेळेच्या मर्यादा लागू करून SSRF टाळा

### **प्राधिकरण तर्कशास्त्राची सुरक्षा**

**महत्त्वाची नियंत्रणे:**
- **सर्वसमावेशक प्राधिकरण लेखापरीक्षणे**: प्राधिकरण निर्णयाच्या सर्व ठिकाणांचे नियमित सुरक्षा पुनरावलोकन
- **सुरक्षित अपयशासाठीची डीफॉल्ट मूल्ये**: प्राधिकरण तर्कशास्त्र निश्चित निर्णय देऊ शकत नसल्यास प्रवेश नाकारा
- **परवानगीच्या सीमा**: वेगवेगळे विशेषाधिकार स्तर आणि संसाधन प्रवेश यांच्यात स्पष्ट विभागणी
- **लेखापरीक्षण नोंदी**: सुरक्षा निरीक्षणासाठी सर्व प्राधिकरण निर्णयांची संपूर्ण नोंद
- **प्रवेशाचे नियमित पुनरावलोकन**: वापरकर्ता परवानग्या आणि विशेषाधिकार नेमणुकांची नियतकालिक पडताळणी

## 2. **टोकन सुरक्षा आणि पास-थ्रू प्रतिबंध**

**हाताळला जाणारा OWASP MCP धोका**: [MCP01 - टोकनचे गैरव्यवस्थापन आणि गुपितांचा उघड होणे](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **टोकन पास-थ्रू प्रतिबंध**

**टोकन पास-थ्रूवर स्पष्टपणे बंदी आहे** गंभीर सुरक्षा धोक्यांमुळे MCP Authorization Specification मध्ये:

**हाताळले जाणारे सुरक्षा धोके:**
- **नियंत्रणे चुकवणे**: दर-मर्यादा, विनंती पडताळणी आणि वाहतूक निरीक्षण यांसारखी आवश्यक सुरक्षा नियंत्रणे चुकवते
- **जबाबदेहीचा धोका**: कोणत्या क्लायंटने आणि मध्यस्थाने कृती केली हे अस्पष्ट होऊ शकते, ज्यामुळे लेखापरीक्षण आणि घटना तपासणी अधिक कठीण होते
- **प्रॉक्सी-आधारित माहितीची चोरी**: दुर्भावनायुक्त घटकांना अनधिकृत डेटा प्रवेशासाठी सर्व्हरचा प्रॉक्सी म्हणून वापर करता येतो
- **विश्वास-सीमा उल्लंघन**: टोकनच्या उगमाबाबत डाउनस्ट्रीम सेवांच्या विश्वासविषयक गृहितकांचा भंग होतो
- **आडवी हालचाल**: अनेक सेवांमधील तडजोड झालेल्या टोकनमुळे व्यापक हल्ले शक्य होतात

**अंमलबजावणी नियंत्रणे:**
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

### **सुरक्षित टोकन व्यवस्थापन पद्धती**

**सर्वोत्तम पद्धती:**
- **अल्प-मुदतीची टोकन**: वारंवार टोकन फिरवून उघडे पडण्याचा कालावधी कमी करा
- **गरजेनुसार जारी करणे**: विशिष्ट क्रियांसाठी आवश्यक असेल तेव्हाच टोकन जारी करा
- **सुरक्षित साठवण**: हार्डवेअर सुरक्षा मॉड्यूल्स (HSMs) किंवा सुरक्षित की व्हॉल्ट वापरा
- **टोकन बाइंडिंग**: अपेक्षित MCP साठी टोकनचा प्रेक्षक आणि जारीकर्ता पडताळा
  संसाधन, क्लायंट आणि क्रिया
- **निरीक्षण आणि सूचना**: टोकनचा गैरवापर किंवा अनधिकृत प्रवेशाचे नमुने प्रत्यक्ष वेळेत शोधा

## 3. **ॲप्लिकेशन स्थिती सुरक्षा नियंत्रणे**

### **स्थिती हँडलचे अपहरण रोखणे**

**हाताळले जाणारे हल्ल्याचे मार्ग:**
- **हँडलचा अंदाज लावणे**: अंदाज करता येणारे ओळखचिन्ह दुसऱ्या कॉल करणाऱ्याची स्थिती उघड करू शकतात
- **वेगवेगळ्या वापरकर्त्यांमध्ये पुनर्वापर**: चोरलेले हँडल वेगळी ओळख वापरून वापरले जाते
- **अंतर्निहित प्राधिकरण**: हँडलचा ताबा चुकीने
  प्रवेशाचा पुरावा मानला जातो

**स्थिती हँडल नियंत्रणे:**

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

**ट्रान्सपोर्ट सुरक्षा:**
- **HTTPS ची सक्ती**: दूरस्थ HTTP ट्रान्सपोर्टसाठी HTTPS आवश्यक करा
- **क्रेडेन्शियल हाताळणी**: प्रत्येक HTTP विनंतीसोबत प्राधिकरण पाठवा आणि त्याची पडताळणी करा
- **stdio विलगीकरण**: प्रक्रिया-विलगीकरण आणि
  वातावरणातील क्रेडेन्शियल नियंत्रणांद्वारे स्थानिक stdio सर्व्हरचे संरक्षण करा

### **स्थितियुक्त विरुद्ध स्थितिरहित विचार**

MCP `2026-07-28` प्रोटोकॉल स्तरावर स्थितिरहित आहे. तरीही ॲप्लिकेशन्स
एका टूल कॉलमधून स्पष्ट हँडल परत देऊन आणि नंतरच्या कॉलमध्ये
ते सामान्य आर्ग्युमेंट म्हणून स्वीकारून स्थिती राखू शकतात.

- स्थिती कोणत्याही एका ट्रान्सपोर्ट कनेक्शनपासून स्वतंत्रपणे साठवा.
- स्थिती हँडल सर्व्हरच्या बाजूने प्रमाणीकृत प्रिन्सिपलशी बांधा.
- हँडलला नाव समजा, वाहक क्रेडेन्शियल नव्हे.
- कालबाह्य हँडलसाठी कालमर्यादा आणि पुनर्प्राप्तीची वर्तणूक ठरवा.

## 4. **AI-विशिष्ट सुरक्षा नियंत्रणे**

**हाताळले जाणारे OWASP MCP धोके**:
- [MCP06 - हेतू प्रवाहाचे विचलन](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - टूल विषबाधा](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - कमांड इंजेक्शन आणि अंमलबजावणी](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **प्रॉम्प्ट इंजेक्शनपासून संरक्षण**

**Microsoft Prompt Shields एकत्रीकरण:**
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

**अंमलबजावणी नियंत्रणे:**

- **इनपुट पडताळणी**: आर्ग्युमेंटवर स्कीमा आणि व्यावसायिक मर्यादा लागू करा;
  टूल आउटपुट, मिळवलेली सामग्री आणि मेटाडेटा यांना अविश्वसनीय डेटा समजा; त्यांना कधीही
  सूचना किंवा अधिकार समजू नका
- **सामग्रीच्या सीमा निश्चित करणे**: सिस्टम सूचनांपासून वापरकर्ता सामग्रीची स्पष्ट विभागणी
- **सूचनांचा श्रेणीक्रम**: परस्परविरोधी सूचनांसाठी योग्य प्राधान्य नियम
- **आउटपुट निरीक्षण**: संभाव्यतः हानिकारक किंवा फेरफार केलेले आउटपुट शोधणे

### **टूल विषबाधा प्रतिबंध**

**टूल सुरक्षा आराखडा:**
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

**डायनॅमिक टूल व्यवस्थापन:**
- **मंजुरी कार्यप्रवाह**: टूलमधील बदलांसाठी वापरकर्त्याची स्पष्ट संमती
- **मागील स्थितीत परतण्याची क्षमता**: टूलच्या मागील आवृत्त्यांकडे परतण्याची क्षमता
- **बदलांचे लेखापरीक्षण**: टूल व्याख्यांमधील बदलांचा संपूर्ण इतिहास
- **जोखीम मूल्यांकन**: टूलच्या सुरक्षा स्थितीचे स्वयंचलित मूल्यमापन

## 5. **गोंधळलेल्या प्रतिनिधीचा हल्ला रोखणे**

### **OAuth प्रॉक्सी सुरक्षा**

**हल्ला प्रतिबंधक नियंत्रणे:**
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

**अंमलबजावणी आवश्यकता:**
- **क्लायंट नोंदणी**: पूर्वनोंदणी किंवा Client ID Metadata
  Documents यांना प्राधान्य द्या; Dynamic Client Registration ला सुसंगततेसाठी पर्यायी उपाय म्हणूनच वापरा
- **वापरकर्ता संमती पडताळणी**: स्थिर तृतीय-पक्ष क्लायंट वापरणाऱ्या MCP प्रॉक्सीनी
  प्राधिकरण पुढे पाठवण्यापूर्वी प्रत्येक क्लायंटची संमती घ्यावी
- **रीडायरेक्ट URI पडताळणी**: रीडायरेक्ट गंतव्यस्थानांची कठोर अनुमत-सूची-आधारित पडताळणी
- **प्राधिकरण कोड संरक्षण**: एकदाच वापरण्याची अंमलबजावणी असलेले अल्प-मुदतीचे कोड
- **क्लायंट ओळख पडताळणी**: क्लायंट क्रेडेन्शियल्स आणि मेटाडेटाची मजबूत पडताळणी

## 6. **टूल अंमलबजावणी सुरक्षा**

### **सँडबॉक्सिंग आणि विलगीकरण**

**कंटेनर-आधारित विलगीकरण:**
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

**प्रक्रिया विलगीकरण:**
- **स्वतंत्र प्रक्रिया संदर्भ**: प्रत्येक टूलची अंमलबजावणी विलग प्रक्रिया क्षेत्रात करा
- **आंतर-प्रक्रिया संवाद**: पडताळणीसह सुरक्षित IPC यंत्रणा
- **प्रक्रिया निरीक्षण**: रनटाइम वर्तनाचे विश्लेषण आणि विसंगती शोध
- **संसाधन मर्यादा लागू करणे**: CPU, मेमरी आणि I/O क्रियांवर कठोर मर्यादा

### **किमान विशेषाधिकाराची अंमलबजावणी**

**परवानगी व्यवस्थापन:**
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

## 7. **पुरवठा-साखळी सुरक्षा नियंत्रणे**

**हाताळला जाणारा OWASP MCP धोका**: [MCP04 - सॉफ्टवेअर पुरवठा-साखळी हल्ले आणि अवलंबित्वांमध्ये फेरफार](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **अवलंबित्व पडताळणी**

**सर्वसमावेशक घटक सुरक्षा:**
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

### **सतत निरीक्षण**

**पुरवठा-साखळी धोक्यांचा शोध:**
- **अवलंबित्वांच्या आरोग्याचे निरीक्षण**: सर्व अवलंबित्वांमधील सुरक्षा समस्यांचे सतत मूल्यमापन
- **धोका माहितीचे एकत्रीकरण**: उदयोन्मुख पुरवठा-साखळी धोक्यांबाबत प्रत्यक्ष वेळेतील अद्यतने
- **वर्तन विश्लेषण**: बाह्य घटकांमधील असामान्य वर्तन शोधणे
- **स्वयंचलित प्रतिसाद**: तडजोड झालेल्या घटकांना तात्काळ विलग करणे

## 8. **निरीक्षण आणि शोध नियंत्रणे**

**हाताळला जाणारा OWASP MCP धोका**: [MCP08 - लेखापरीक्षण आणि टेलिमेट्रीचा अभाव](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **सुरक्षा माहिती आणि घटना व्यवस्थापन (SIEM)**

**सर्वसमावेशक लॉगिंग धोरण:**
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

### **रिअल-टाइम धोका शोध**

**वर्तनात्मक विश्लेषण:**
- **वापरकर्ता वर्तन विश्लेषण (UBA)**: वापरकर्त्याच्या असामान्य प्रवेश पद्धती शोधणे
- **एंटिटी वर्तन विश्लेषण (EBA)**: MCP सर्व्हर आणि टूल्सच्या वर्तनावर देखरेख
- **मशीन लर्निंगद्वारे विसंगती शोध**: AI-सक्षम सुरक्षा धोक्यांची ओळख
- **धोका बुद्धिमत्ता सहसंबंध**: निरीक्षण केलेल्या गतिविधींची ज्ञात आक्रमण पद्धतींशी तुलना

## 9. **घटना प्रतिसाद आणि पुनर्प्राप्ती**

### **स्वयंचलित प्रतिसाद क्षमता**

**तात्काळ प्रतिसाद कृती:**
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

### **फॉरेन्सिक क्षमता**

**तपासाला सहाय्य:**
- **ऑडिट ट्रेल जतन**: क्रिप्टोग्राफिक अखंडतेसह अपरिवर्तनीय लॉगिंग
- **पुरावे गोळा करणे**: संबंधित सुरक्षा आर्टिफॅक्ट्सचे स्वयंचलित संकलन
- **कालरेषेची पुनर्रचना**: सुरक्षा घटनांपर्यंत नेणाऱ्या घटनांचा तपशीलवार क्रम
- **परिणामाचे मूल्यांकन**: तडजोडीची व्याप्ती आणि डेटा उघड होण्याचे मूल्यांकन

## **सुरक्षा आर्किटेक्चरची प्रमुख तत्त्वे**

### **बहुस्तरीय संरक्षण**
- **सुरक्षेचे अनेक स्तर**: सुरक्षा आर्किटेक्चरमध्ये अपयशाचा एकही एकमेव बिंदू नाही
- **अनावश्यक नियंत्रण व्यवस्था**: महत्त्वाच्या कार्यांसाठी एकमेकांना पूरक सुरक्षा उपाय
- **अपयश-सुरक्षित यंत्रणा**: सिस्टममध्ये त्रुटी किंवा आक्रमणे आल्यास सुरक्षित डीफॉल्ट

### **झिरो ट्रस्टची अंमलबजावणी**
- **कधीही विश्वास ठेवू नका, नेहमी पडताळणी करा**: सर्व एंटिटीज आणि विनंत्यांची सतत पडताळणी
- **किमान विशेषाधिकाराचे तत्त्व**: सर्व घटकांसाठी किमान प्रवेश अधिकार
- **मायक्रो-सेगमेंटेशन**: सूक्ष्म नेटवर्क आणि प्रवेश नियंत्रणे

### **सतत सुरक्षा उत्क्रांती**
- **धोक्यांच्या बदलत्या परिस्थितीशी जुळवून घेणे**: उदयोन्मुख धोक्यांना तोंड देण्यासाठी नियमित अद्यतने
- **सुरक्षा नियंत्रणांची परिणामकारकता**: नियंत्रणांचे सातत्याने मूल्यांकन आणि सुधारणा
- **विशिष्टतेचे अनुपालन**: विकसित होत असलेल्या MCP सुरक्षा मानकांशी सुसंगतता

---

## **अंमलबजावणीसाठीची संसाधने**

### **अधिकृत MCP दस्तऐवजीकरण**
- [MCP विशिष्टता (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP सुरक्षा सर्वोत्तम पद्धती](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP प्राधिकरण विशिष्टता](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP सुरक्षा संसाधने**
- [OWASP MCP Azure सुरक्षा मार्गदर्शक](https://microsoft.github.io/mcp-azure-security-guide/) - Azure अंमलबजावणीसह सर्वसमावेशक OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - अधिकृत OWASP MCP सुरक्षा जोखीम
- [MCP सुरक्षा शिखर परिषद कार्यशाळा (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure वरील MCP साठी प्रत्यक्ष सुरक्षा प्रशिक्षण

### **Microsoft सुरक्षा उपाय**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **सुरक्षा मानके**
- [OAuth 2.0 सुरक्षा सर्वोत्तम पद्धती (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [मोठ्या भाषा मॉडेल्ससाठी OWASP Top 10](https://genai.owasp.org/)
- [NIST सायबरसुरक्षा आराखडा](https://www.nist.gov/cyberframework)

---

> **महत्त्वाचे:** ही सुरक्षा नियंत्रणे MCP Specification वर आधारित आहेत
> `2026-07-28`. नेहमी याची खात्री करा की
> [सध्याच्या अधिकृत दस्तऐवजीकरणाशी](https://modelcontextprotocol.io/specification/2026-07-28/)
> कारण मानके सतत विकसित होत आहेत.

## मुख्य मुद्दा

प्रत्येक विश्वास सीमेसाठी नियंत्रणे निवडा आणि त्यानंतर अंमलबजावणीची पडताळणी करा;
उदाहरणार्थ दिलेल्या धोरणांच्या याद्या प्रत्यक्ष अंमलबजावणीचा पर्याय नाहीत.

## पुढे काय

- मागील: [MCP सुरक्षा सर्वोत्तम पद्धती](./mcp-security-best-practices.md)
- परत जा: [सुरक्षा धडा](./README.md)
- मुख्य प्रवास पुढे सुरू ठेवा: [साधे प्रमाणीकरण](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->