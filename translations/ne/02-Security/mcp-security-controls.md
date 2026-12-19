# MCP सुरक्षा नियन्त्रणहरू

यो पाठ्यसामग्री निम्नलाई लक्षित गर्छ [MCP Specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**स्तर:** उन्नत सन्दर्भ। **अनुमानित समय:** सेटअपबाहेक ४० मिनेट।

**पूर्वआवश्यकताहरू:** पहिले [सुरक्षा पाठ](./README.md) र
[सुरक्षा उत्कृष्ट अभ्यास सन्दर्भ](./mcp-security-best-practices.md) पूरा गर्नुहोस्।
टोकनको **लक्षित सेवा** यसले लक्षित गरेको सेवा पहिचान गर्छ; **स्कोप** यसले
अनुमत कार्यको नाम दिन्छ। [उन्नत शब्दावली](./README.md#terms-for-the-advanced-references)
ले तल प्रयोग गरिएका OAuth र अनुरोध-मोडेलका शब्दहरू परिभाषित गर्छ। YAML खण्डहरू
उदाहरणका नीतिहरू हुन्, कार्यान्वयनयोग्य कन्फिगरेसन होइनन्।

## सिकाइका उद्देश्यहरू

यो सन्दर्भ पढेपछि, तपाईंले निम्न गर्न सक्नुहुनेछ:

- अनुरोध गरिएको कार्यलाई प्राधिकरण, अवस्था, र सामग्री-ह्यान्डलिङ नियन्त्रणहरूसँग मिलाउनुहोस्।
- कुन नियन्त्रणले के गर्छ र के कुराको अझै स्वतन्त्र रूपमा प्रमाणीकरण गर्नुपर्छ भन्ने पहिचान गर्नुहोस्।

## नियन्त्रणहरू प्रयोग गर्नुहोस्

पहिलो समीक्षाका लागि खण्ड 1–4 पढ्नुहोस्: अनुरोध प्राधिकरण, टोकन, अवस्था,
र अविश्वसनीय सामग्री। वास्तविक कार्य छान्नुहोस् र कलकर्ता, स्रोत,
आवश्यक अनुमति, र प्रमाणीकरण असफल हुँदा के हुन्छ भन्ने अभिलेख गर्नुहोस्।
खण्ड 5–9 मा थप जटिल प्रणालीका लागि थप प्रोक्सी, पृथकीकरण, आपूर्ति-शृङ्खला, र सञ्चालन
नियन्त्रणहरू समेटिएका छन्।

**जाँच:** कलकर्तासँग वैध टोकन छ र अर्को प्रयोगकर्तासँग सम्बन्धित ह्यान्डल छ।
के सर्भरले त्यस प्रयोगकर्ताको डेटा फर्काउन सक्छ? सक्दैन। यसले प्रमाणीकृत
कलकर्ता त्यो ह्यान्डल प्रयोग गर्न अधिकृत छ कि छैन जाँच्नुपर्छ; अनुमान गर्न नसकिने ह्यान्डल हुनु
स्वामित्वको प्रमाण होइन। उदाहरणका YAML लाई उत्पादन कन्फिगरेसनमा प्रतिलिपि नगर्नुहोस्।

> **हालको मानक:** यो दस्तावेजमा
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> र आधिकारिक
> [MCP सुरक्षा उत्कृष्ट अभ्यासहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

यी नियन्त्रणहरूसँगै [हालका प्राधिकरण आवश्यकताहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
र मोड्युलको [अनुरोध-मोडेल तथा OAuth जाँचसूची](./README.md#secure-the-current-request-model)
प्रयोग गर्नुहोस्। कार्यान्वयनयोग्य [प्राधिकरण नमुना](./samples/cimd-dcr-auth/README.md)
ले आधुनिक-मात्र HTTP सेवा प्रदान गर्न SDK 2.4.0 प्रयोग गर्छ।

## अनुरोधका सीमाहरू

प्रत्येक POST लाई छुट्टाछुट्टै अधिकृत गर्नुहोस्। आरक्षित प्रति-अनुरोध `_meta`
फिल्डहरू र मिल्दो `MCP-Protocol-Version`, `Mcp-Method`अनिवार्य गर्नुहोस्, साथै लागू हुने
`Mcp-Name` हेडरहरू। प्रमाणित गर्नुहोस् `Host` र उपस्थित `Origin`पछाडि पनि,
प्रोक्सी; अग्रेषित हेडरहरूलाई स्पष्ट रूपमा विश्वास गरिएको प्रोक्सीबाट आएको अवस्थामा मात्र विश्वास गर्नुहोस्।
MCP मा प्रारम्भिक ह्यान्डशेक, सत्र ID, GET इभेन्ट एन्डपोइन्ट, वा
सत्रभर लागू हुने अनुमति प्रदान गर्ने व्यवस्था छैन `2026-07-28`.

क्षमताहरूका लागि `server/discover` प्रयोग गर्नुहोस्। कलकर्तामा निर्भर क्यास गरिएका नतिजाहरूलाई
निजी राख्नुहोस् (`cacheScope: "private"`); `ttlMs` यो ताजापनको सङ्केत हो, अनुमति
बाइपास गर्ने अनुमति होइन। नतिजाहरूले `resultType`प्रयोग गर्छन्; MRTR पुनःप्रयासहरूले
`inputResponses` र अपारदर्शी `requestState` बोक्छन् र मूल कलसरह नै प्राधिकरण
जाँच आवश्यक हुन्छ। संवेदनशील अवस्थालाई छेडछाड,
प्रयोगकर्ताबीच पुनःप्रयोग, म्याद सकिने, र पुनःप्रयोग आक्रमणबाट सुरक्षित राख्नुहोस्।

मोडेल कन्टेक्स्ट प्रोटोकल (MCP) परम्परागत सफ्टवेयर सुरक्षा र AI-विशिष्ट खतराहरू दुवैलाई सम्बोधन गर्ने उन्नत सुरक्षा नियन्त्रणहरूसहित निकै परिपक्व भएको छ। यो दस्तावेजले OWASP MCP Top 10 ढाँचासँग मेल खाने, सुरक्षित MCP कार्यान्वयनका लागि व्यापक सुरक्षा नियन्त्रणहरू प्रदान गर्छ।

## 🏔️ प्रत्यक्ष सुरक्षा प्रशिक्षण

व्यावहारिक रूपमा सुरक्षा कार्यान्वयन गर्ने अनुभवका लागि हामी **[MCP सुरक्षा शिखर सम्मेलन कार्यशाला (शेर्पा)](https://azure-samples.github.io/sherpa/)** सिफारिस गर्छौँ—Azure मा MCP सर्भरहरू सुरक्षित गर्ने व्यापक निर्देशित यात्रा, जसले "कमजोर → आक्रमण → समाधान → प्रमाणीकरण" विधि अपनाउँछ।

यस दस्तावेजका सबै सुरक्षा नियन्त्रणहरू **[OWASP MCP Azure सुरक्षा मार्गदर्शिका](https://microsoft.github.io/mcp-azure-security-guide/)**, सँग मेल खान्छन्। यसले OWASP MCP Top 10 जोखिमहरूका लागि सन्दर्भ संरचना र Azure-विशिष्ट कार्यान्वयन मार्गदर्शन प्रदान गर्छ।

## **अनिवार्य सुरक्षा आवश्यकताहरू**

### **MCP विनिर्देशका महत्त्वपूर्ण निषेधहरू:**

> **निषेधित**: MCP सर्भरहरूले **कदापि गर्नु हुँदैन** MCP सर्भरका लागि स्पष्ट रूपमा जारी नगरिएका कुनै पनि टोकन स्वीकार गर्नु
>
> **निषेधित**: MCP सर्भरहरूले **कदापि गर्नु हुँदैन** अवस्था ह्यान्डलको स्वामित्वलाई प्रमाणीकरणका रूपमा लिनु
>
> **आवश्यक**: प्राधिकरण कार्यान्वयन गर्ने MCP सर्भरहरूले **अनिवार्य रूपमा** आउने सबै अनुरोधहरू प्रमाणीकरण गर्नुपर्छ
>
> **अनिवार्य**: स्थिर तेस्रो-पक्ष क्लाइन्ट ID प्रयोग गर्ने MCP प्रोक्सी सर्भरहरूले
> **अनिवार्य रूपमा** प्राधिकरण अग्रेषित गर्नुअघि प्रत्येक MCP क्लाइन्टको सहमति लिनुपर्छ

---

## 1. **प्रमाणीकरण तथा प्राधिकरण नियन्त्रणहरू**

### **बाह्य पहिचान प्रदायक एकीकरण**

**MCP विनिर्देशले `2026-07-28`** MCP सर्भरहरूलाई प्रमाणीकरण
बाह्य पहिचान प्रदायकहरूलाई सुम्पन अनुमति दिन्छ। HTTP
ट्रान्सपोर्टका लागि प्राधिकरण प्रत्येक अनुरोधमा मूल्याङ्कन गरिन्छ; स्थानीय stdio सर्भरहरूले प्रमाण-पत्रहरू
आफ्नो वातावरणबाट प्राप्त गर्छन्।

**सम्बोधन गरिएको OWASP MCP जोखिम**: [MCP07 - अपर्याप्त प्रमाणीकरण तथा प्राधिकरण](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**सुरक्षा लाभहरू:**
1. **कस्टम प्रमाणीकरणका जोखिम घटाउँछ**: आफैँले पहिचान प्रदायक कार्यान्वयन गर्नुपर्ने आवश्यकता हटाउँछ; तपाईंको सर्भरले अझै पनि टोकन प्रमाणीकरण र अनुमति लागू गर्नुपर्छ
2. **उद्यम-स्तरको सुरक्षा**: उन्नत सुरक्षा सुविधासहित Microsoft Entra ID जस्ता स्थापित पहिचान प्रदायकहरूको लाभ लिन्छ
3. **केन्द्रीकृत पहिचान व्यवस्थापन**: प्रयोगकर्ता जीवनचक्र व्यवस्थापन, पहुँच नियन्त्रण, र अनुपालन लेखापरीक्षण सरल बनाउँछ
4. **बहु-कारक प्रमाणीकरण**: उद्यमका पहिचान प्रदायकहरूबाट MFA क्षमता प्राप्त गर्छ
5. **ससर्त पहुँच नीतिहरू**: जोखिममा आधारित पहुँच नियन्त्रण र अनुकूलनीय प्रमाणीकरणको लाभ लिन्छ

**कार्यान्वयनका आवश्यकताहरू:**
- **क्लाइन्ट दर्ता**: Client ID Metadata Documents वा
  पूर्व-दर्तालाई प्राथमिकता दिनुहोस्; पदावनत Dynamic Client Registration लाई अनुकूलताका लागि मात्र
  प्रयोग गर्नुहोस्
- **टोकन लक्षित-समूह प्रमाणीकरण**: सबै टोकन MCP सर्भरका लागि स्पष्ट रूपमा जारी गरिएका हुन् भन्ने प्रमाणित गर्नुहोस्
- **जारीकर्ता प्रमाणीकरण**: टोकन जारीकर्ता अपेक्षित पहिचान प्रदायकसँग मेल खान्छ भनी प्रमाणित गर्नुहोस्
- **हस्ताक्षर प्रमाणीकरण**: टोकनको अखण्डताको क्रिप्टोग्राफिक प्रमाणीकरण
- **म्याद कार्यान्वयन**: टोकनको आयु सीमाहरू कडाइका साथ लागू गर्नुहोस्
- **स्कोप प्रमाणीकरण**: अनुरोध गरिएका कार्यहरूका लागि टोकनमा उपयुक्त अनुमतिहरू छन् भनी सुनिश्चित गर्नुहोस्
- **खोज**: RFC 9728 Protected Resource Metadata प्रकाशित गर्नुहोस् र यसको
  URL `WWW-Authenticate`विज्ञापन गर्नुहोस्; प्राधिकरण सर्भरको मेटाडेटा
  स्रोतबाट खोज्नुहोस्, अप्रमाणित टोकनबाट होइन
- **प्राधिकरण कोड प्रवाह**: PKCE अनिवार्य गर्नुहोस् **S256**, ठ्याक्कै मिल्ने redirect URI हरू, र
  RFC 8707 `resource` प्राधिकरण तथा टोकन अनुरोध दुवैमा
- **प्रतिक्रिया जारीकर्ता**: उपस्थित RFC 9207 लाई `iss` जारीकर्तासँग ठ्याक्कै तुलना गर्नुहोस्
  रिडाइरेक्ट गर्नुअघि अभिलेख गरिएको जारीकर्तासँग; समर्थन विज्ञापन नगरिएको भए पनि तुलना गर्नुहोस्; सर्भरले समर्थन विज्ञापन गरेको अवस्थामा कोड साट्नुअघि यसको अनुपस्थिति अस्वीकार गर्नुहोस्
  कोड साट्नुअघि
- **प्रमाण-पत्र आबद्धता**: दर्ता र टोकनहरू जारीकर्ताका आधारमा भण्डारण गर्नुहोस्;
  प्राधिकरण सर्भर परिवर्तन गर्दा नयाँ दर्ता प्राप्त गर्नुहोस्
- **मेटाडेटा ल्याउने प्रक्रिया**: CIMD लागू गर्नुहोस्/OAuth को बाह्य-प्रेषण अनुमति सूची, समाधान गरिएको ठेगानाको
  प्रमाणीकरण, रिडाइरेक्टको पुनःप्रमाणीकरण, र आकार/सीमाहरू लागू गरी SSRF रोक्नुहोस्

### **प्राधिकरण तर्कको सुरक्षा**

**महत्त्वपूर्ण नियन्त्रणहरू:**
- **व्यापक प्राधिकरण लेखापरीक्षण**: सबै प्राधिकरण निर्णय बिन्दुहरूको नियमित सुरक्षा समीक्षा
- **सुरक्षित असफलताको पूर्वनिर्धारित व्यवस्था**: प्राधिकरण तर्कले निश्चित निर्णय गर्न नसकेमा पहुँच अस्वीकार गर्नुहोस्
- **अनुमति सीमाहरू**: विभिन्न विशेषाधिकार स्तर र स्रोत पहुँचबीच स्पष्ट पृथकीकरण
- **लेखापरीक्षण लगिङ**: सुरक्षा निगरानीका लागि सबै प्राधिकरण निर्णयहरूको पूर्ण लगिङ
- **नियमित पहुँच समीक्षा**: प्रयोगकर्ता अनुमति र विशेषाधिकार तोकाइको आवधिक प्रमाणीकरण

## 2. **टोकन सुरक्षा तथा पासथ्रु-विरोधी नियन्त्रणहरू**

**सम्बोधन गरिएको OWASP MCP जोखिम**: [MCP01 - टोकनको अव्यवस्थित व्यवस्थापन तथा गोप्य जानकारी खुलासा](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **टोकन पासथ्रु रोकथाम**

**टोकन पासथ्रुमा स्पष्ट रूपमा प्रतिबन्ध लगाइएको छ** महत्त्वपूर्ण सुरक्षा जोखिमका कारण MCP Authorization Specification मा:

**सम्बोधन गरिएका सुरक्षा जोखिमहरू:**
- **नियन्त्रण छल्ने**: दर-सीमा, अनुरोध प्रमाणीकरण, र ट्राफिक निगरानीजस्ता आवश्यक सुरक्षा नियन्त्रणहरू छल्छ
- **जवाफदेहिताको जोखिम**: कुन क्लाइन्ट र मध्यस्थले कार्य गर्‍यो भन्ने कुरा अस्पष्ट पार्न सक्छ, जसले लेखापरीक्षण र घटना अनुसन्धानलाई कठिन बनाउँछ
- **प्रोक्सीमा आधारित डेटा बाहिर लैजाने कार्य**: दुर्भावनापूर्ण व्यक्तिहरूलाई अनधिकृत डेटा पहुँचका लागि सर्भरहरू प्रोक्सीका रूपमा प्रयोग गर्न सक्षम बनाउँछ
- **विश्वास सीमाको उल्लङ्घन**: टोकनको स्रोतबारे डाउनस्ट्रिम सेवाका विश्वाससम्बन्धी मान्यताहरू भङ्ग गर्छ
- **पार्श्वगत आवागमन**: धेरै सेवामा फैलिएका सम्झौता भएका टोकनले आक्रमणलाई अझ व्यापक बनाउन सक्छन्

**कार्यान्वयन नियन्त्रणहरू:**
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

### **सुरक्षित टोकन व्यवस्थापनका ढाँचाहरू**

**उत्कृष्ट अभ्यासहरू:**
- **छोटो समयका टोकनहरू**: बारम्बार टोकन परिवर्तन गरेर जोखिममा रहने अवधि घटाउनुहोस्
- **आवश्यकताअनुसार जारी गर्ने**: विशिष्ट कार्यका लागि आवश्यक हुँदा मात्र टोकन जारी गर्नुहोस्
- **सुरक्षित भण्डारण**: हार्डवेयर सुरक्षा मोड्युलहरू (HSM) वा सुरक्षित कुञ्जी भल्टहरू प्रयोग गर्नुहोस्
- **टोकन आबद्धता**: अभिप्रेत MCP स्रोतका लागि टोकनको लक्षित-समूह र जारीकर्ता प्रमाणित गर्नुहोस्
  स्रोत, क्लाइन्ट, र कार्य
- **निगरानी तथा सतर्कता**: टोकनको दुरुपयोग वा अनधिकृत पहुँचका ढाँचाहरूको वास्तविक-समयमा पहिचान

## 3. **एप्लिकेसन अवस्था सुरक्षा नियन्त्रणहरू**

### **अवस्था ह्यान्डल अपहरण रोकथाम**

**सम्बोधन गरिएका आक्रमणका मार्गहरू:**
- **ह्यान्डल अनुमान**: अनुमान गर्न सकिने पहिचानकर्ताले अर्को कलकर्ताको अवस्था खुलासा गर्छन्
- **प्रयोगकर्ताबीच पुनःप्रयोग**: चोरिएको ह्यान्डल फरक पहिचानसँग प्रयोग गरिन्छ
- **अन्तर्निहित प्राधिकरण**: ह्यान्डलको स्वामित्वलाई गलत रूपमा
  पहुँचको प्रमाण मानिन्छ

**अवस्था ह्यान्डल नियन्त्रणहरू:**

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
- **HTTPS अनिवार्य**: टाढाबाट प्रयोग गरिने HTTP ट्रान्सपोर्टका लागि HTTPS अनिवार्य गर्नुहोस्
- **प्रमाण-पत्र ह्यान्डलिङ**: हरेक HTTP अनुरोधमा प्राधिकरण पठाउनुहोस् र प्रमाणित गर्नुहोस्
- **stdio पृथकीकरण**: स्थानीय stdio सर्भरहरूलाई प्रक्रिया पृथकीकरण र
  वातावरणीय प्रमाण-पत्र नियन्त्रणमार्फत सुरक्षित गर्नुहोस्

### **अवस्था-सहित र अवस्था-रहितसम्बन्धी विचारहरू**

MCP `2026-07-28` प्रोटोकल तहमा अवस्था-रहित छ। एप्लिकेसनहरूले भने अझै पनि
एउटा टुल कलबाट स्पष्ट ह्यान्डल फर्काएर र पछिल्ला कलहरूमा
सामान्य आर्गुमेन्टका रूपमा स्वीकार गरेर अवस्था कायम राख्न सक्छन्।

- अवस्थालाई कुनै एउटा ट्रान्सपोर्ट जडानबाट स्वतन्त्र रूपमा भण्डारण गर्नुहोस्।
- सर्भर-पक्षमा अवस्था ह्यान्डललाई प्रमाणीकृत प्रमुख पहिचानसँग बाँध्नुहोस्।
- ह्यान्डललाई नामका रूपमा लिनुहोस्, वाहक प्रमाण-पत्रका रूपमा होइन।
- पुराना ह्यान्डलका लागि म्याद सकिने र पुनःप्राप्ति व्यवहार परिभाषित गर्नुहोस्।

## 4. **AI-विशिष्ट सुरक्षा नियन्त्रणहरू**

**सम्बोधन गरिएका OWASP MCP जोखिमहरू**:
- [MCP06 - आशय प्रवाहमा फेरबदल](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - टुलमा विषाक्तता](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - आदेश घुसपैठ तथा कार्यान्वयन](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **प्रम्प्ट घुसपैठबाट सुरक्षा**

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

**कार्यान्वयन नियन्त्रणहरू:**

- **इनपुट प्रमाणीकरण**: आर्गुमेन्टहरूमा स्किमा र व्यावसायिक सर्तहरू लागू गर्नुहोस्;
  टुलको आउटपुट, प्राप्त सामग्री, र मेटाडेटालाई अविश्वसनीय डेटा मान्नुहोस्, कहिल्यै
  निर्देशन वा अधिकारका रूपमा होइन
- **सामग्रीको सीमा निर्धारण**: प्रणाली निर्देशन र प्रयोगकर्ता सामग्रीबीच स्पष्ट पृथकीकरण
- **निर्देशनको श्रेणीक्रम**: बाझिने निर्देशनका लागि उचित प्राथमिकता नियमहरू
- **आउटपुट निगरानी**: सम्भावित रूपमा हानिकारक वा फेरबदल गरिएका आउटपुटको पहिचान

### **टुलमा विषाक्तता रोकथाम**

**टुल सुरक्षा संरचना:**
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

**गतिशील टुल व्यवस्थापन:**
- **स्वीकृति कार्यप्रवाह**: टुलमा गरिने परिवर्तनका लागि प्रयोगकर्ताको स्पष्ट सहमति
- **पुनर्स्थापना क्षमता**: टुलका अघिल्ला संस्करणमा फर्कन सक्ने क्षमता
- **परिवर्तनको लेखापरीक्षण**: टुल परिभाषामा गरिएका परिवर्तनहरूको पूर्ण इतिहास
- **जोखिम मूल्याङ्कन**: टुलको सुरक्षा स्थितिको स्वचालित मूल्याङ्कन

## 5. **भ्रमित प्रतिनिधि आक्रमण रोकथाम**

### **OAuth प्रोक्सी सुरक्षा**

**आक्रमण रोकथामका नियन्त्रणहरू:**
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

**कार्यान्वयनका आवश्यकताहरू:**
- **क्लाइन्ट दर्ता**: पूर्व-दर्ता वा Client ID Metadata
  Documents लाई प्राथमिकता दिनुहोस्; Dynamic Client Registration लाई अनुकूलताका लागि वैकल्पिक उपाय मान्नुहोस्
- **प्रयोगकर्ताको सहमति प्रमाणीकरण**: स्थिर तेस्रो-पक्ष क्लाइन्ट प्रयोग गर्ने MCP प्रोक्सीहरूले
  प्राधिकरण अग्रेषित गर्नुअघि प्रत्येक क्लाइन्टको सहमति लिनुपर्छ
- **Redirect URI प्रमाणीकरण**: रिडाइरेक्ट गन्तव्यहरूलाई कडा अनुमति-सूचीका आधारमा प्रमाणीकरण
- **प्राधिकरण कोड सुरक्षा**: एकपटक मात्र प्रयोग गर्न मिल्ने गरी लागू गरिएका छोटो समयका कोडहरू
- **क्लाइन्ट पहिचान प्रमाणीकरण**: क्लाइन्ट प्रमाण-पत्र र मेटाडेटाको बलियो प्रमाणीकरण

## 6. **टुल कार्यान्वयन सुरक्षा**

### **स्यान्डबक्सिङ तथा पृथकीकरण**

**कन्टेनरमा आधारित पृथकीकरण:**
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

**प्रक्रिया पृथकीकरण:**
- **छुट्टाछुट्टै प्रक्रिया सन्दर्भहरू**: प्रत्येक टुल कार्यान्वयनलाई पृथक् प्रक्रिया स्थानमा चलाउनुहोस्
- **प्रक्रियाबीचको सञ्चार**: प्रमाणीकरणसहितका सुरक्षित IPC संयन्त्रहरू
- **प्रक्रिया निगरानी**: रनटाइम व्यवहार विश्लेषण र असामान्यताको पहिचान
- **स्रोतसाधन सीमाको कार्यान्वयन**: CPU, मेमोरी, र I को कडा सीमा/O सञ्चालन

### **न्यूनतम विशेषाधिकार कार्यान्वयन**

**अनुमति व्यवस्थापन:**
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

## 7. **आपूर्ति शृङ्खला सुरक्षा नियन्त्रणहरू**

**सम्बोधन गरिएको OWASP MCP जोखिम**: [MCP04 - सफ्टवेयर आपूर्ति शृङ्खला आक्रमण तथा निर्भरतामा छेडछाड](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **निर्भरता प्रमाणीकरण**

**अवयव सुरक्षाको व्यापक व्यवस्था:**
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

### **निरन्तर निगरानी**

**आपूर्ति शृङ्खलाका खतरा पहिचान:**
- **निर्भरताको स्वास्थ्य निगरानी**: सबै निर्भरतामा सुरक्षा समस्याहरू छन् कि छैनन् भन्ने निरन्तर मूल्याङ्कन
- **खतरा सूचनासँग एकीकरण**: उदीयमान आपूर्ति शृङ्खला खतराबारे वास्तविक-समय अद्यावधिकहरू
- **व्यवहार विश्लेषण**: बाह्य अवयवहरूको असामान्य व्यवहारको पहिचान
- **स्वचालित प्रतिक्रिया**: सम्झौता भएका अवयवहरूलाई तत्काल नियन्त्रणमा लिनु

## 8. **निगरानी तथा पहिचान नियन्त्रणहरू**

**सम्बोधन गरिएको OWASP MCP जोखिम**: [MCP08 - लेखापरीक्षण तथा टेलिमेट्रीको अभाव](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **सुरक्षा सूचना तथा घटना व्यवस्थापन (SIEM)**

**व्यापक लगिङ रणनीति:**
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

### **वास्तविक-समयमा खतरा पत्ता लगाउने**

**व्यवहार विश्लेषण:**
- **प्रयोगकर्ता व्यवहार विश्लेषण (UBA)**: असामान्य प्रयोगकर्ता पहुँच ढाँचाहरू पत्ता लगाउने
- **इकाइ व्यवहार विश्लेषण (EBA)**: MCP सर्भर र उपकरणहरूको व्यवहार निगरानी
- **मेसिन लर्निङद्वारा विसङ्गति पत्ता लगाउने**: AI-सञ्चालित सुरक्षा खतरा पहिचान
- **खतरा जानकारीको सहसम्बन्ध**: अवलोकन गरिएका गतिविधिहरूलाई ज्ञात आक्रमण ढाँचाहरूसँग मिलाउने

## 9. **घटना प्रतिक्रिया र पुनःप्राप्ति**

### **स्वचालित प्रतिक्रिया क्षमता**

**तत्काल प्रतिक्रिया कार्यहरू:**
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

### **फरेन्सिक क्षमता**

**अनुसन्धान सहयोग:**
- **अडिट ट्रेल संरक्षण**: क्रिप्टोग्राफिक अखण्डतासहित अपरिवर्तनीय लगिङ
- **प्रमाण सङ्कलन**: सम्बन्धित सुरक्षा सामग्रीको स्वचालित सङ्कलन
- **समयरेखा पुनर्निर्माण**: सुरक्षा घटनासम्म पुर्‍याउने घटनाक्रमको विस्तृत क्रम
- **प्रभाव मूल्याङ्कन**: सम्झौताको दायरा र डेटा खुलासाको मूल्याङ्कन

## **सुरक्षा वास्तुकलाका प्रमुख सिद्धान्तहरू**

### **गहिराइमा प्रतिरक्षा**
- **सुरक्षाका बहु तहहरू**: सुरक्षा वास्तुकलामा विफलताको एउटै बिन्दु नहुने
- **अतिरिक्त नियन्त्रणहरू**: महत्त्वपूर्ण कार्यहरूका लागि एकअर्कालाई पूरक हुने सुरक्षा उपायहरू
- **विफलता-सुरक्षित संयन्त्रहरू**: प्रणालीमा त्रुटि वा आक्रमण हुँदा सुरक्षित पूर्वनिर्धारित व्यवस्था

### **शून्य विश्वास कार्यान्वयन**
- **कहिल्यै विश्वास नगर्नुहोस्, सधैँ प्रमाणीकरण गर्नुहोस्**: सबै निकाय र अनुरोधहरूको निरन्तर प्रमाणीकरण
- **न्यूनतम विशेषाधिकारको सिद्धान्त**: सबै घटकहरूका लागि न्यूनतम पहुँच अधिकार
- **माइक्रो-सेग्मेन्टेसन**: सूक्ष्म नेटवर्क तथा पहुँच नियन्त्रणहरू

### **निरन्तर सुरक्षा विकास**
- **खतरा परिदृश्यअनुसार अनुकूलन**: नयाँ रूपमा देखा पर्ने खतराहरू सम्बोधन गर्न नियमित अद्यावधिक
- **सुरक्षा नियन्त्रणहरूको प्रभावकारिता**: नियन्त्रणहरूको निरन्तर मूल्याङ्कन र सुधार
- **निर्दिष्टीकरण अनुपालन**: विकसित हुँदै गरेका MCP सुरक्षा मापदण्डहरूसँग तालमेल

---

## **कार्यान्वयनका स्रोतहरू**

### **आधिकारिक MCP दस्तावेजीकरण**
- [MCP निर्दिष्टीकरण (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP सुरक्षा सर्वोत्तम अभ्यासहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP प्राधिकरण निर्दिष्टीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP सुरक्षा स्रोतहरू**
- [OWASP MCP Azure सुरक्षा मार्गदर्शिका](https://microsoft.github.io/mcp-azure-security-guide/) - Azure कार्यान्वयनसहितको व्यापक OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - आधिकारिक OWASP MCP सुरक्षा जोखिमहरू
- [MCP सुरक्षा शिखर सम्मेलन कार्यशाला (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure मा MCP का लागि व्यावहारिक सुरक्षा तालिम

### **Microsoft सुरक्षा समाधानहरू**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **सुरक्षा मापदण्डहरू**
- [OAuth 2.0 सुरक्षा सर्वोत्तम अभ्यासहरू (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [ठूला भाषा मोडेलहरूका लागि OWASP Top 10](https://genai.owasp.org/)
- [NIST साइबर सुरक्षा रूपरेखा](https://www.nist.gov/cyberframework)

---

> **महत्त्वपूर्ण:** यी सुरक्षा नियन्त्रणहरू MCP निर्दिष्टीकरणमा आधारित छन्
> `2026-07-28`. मापदण्डहरू निरन्तर विकसित भइरहेकाले सधैँ आधिकारिक
> [हालको दस्तावेजीकरण](https://modelcontextprotocol.io/specification/2026-07-28/)
> अनुसार भए नभएको जाँच गर्नुहोस्।

## मुख्य सन्देश

प्रत्येक विश्वास सीमाका लागि नियन्त्रणहरू छान्नुहोस्, त्यसपछि कार्यान्वयनको प्रमाणीकरण गर्नुहोस्;
उदाहरणका नीतिहरूको सूचीले नियन्त्रण लागू गर्ने व्यवस्थाको ठाउँ लिन सक्दैन।

## अब के गर्ने

- अघिल्लो: [MCP सुरक्षा सर्वोत्तम अभ्यासहरू](./mcp-security-best-practices.md)
- फिर्ता जानुहोस्: [सुरक्षा पाठ](./README.md)
- मुख्य सिकाइ यात्रा जारी राख्नुहोस्: [सरल प्रमाणीकरण](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->