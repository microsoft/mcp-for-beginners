# एंटरप्राइज़ प्रमाणीकरण लैब: TypeScript समाधान

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह पोर्ट लैब के मुख्य अनुबंध को in-process चलाता है, उन्हीं स्थानीय जारीकर्ताओं,
ऑडियंस और क्लाइंट ID के साथ, जैसे [Python समाधान](../python/README.md)। इसे
MCP ट्रांसपोर्ट की ज़रूरत नहीं है, क्योंकि इसमें टोकन जारी करने और जाँचने को शामिल किया गया है, न कि किसी
MCP ट्रांसपोर्ट को। हर रन अपनी हस्ताक्षर कुंजियाँ बनाता है, इसलिए रिपॉज़िटरी में कोई
कुंजियाँ नहीं हैं।

## आवश्यकताएँ

- Node.js 26.14.0
- कोई क्लाउड संसाधन, खाते या नेटवर्क एक्सेस नहीं

## इसे चलाएँ

इस फ़ोल्डर से यह चलाएँ:

```powershell
npm ci
npm run build
npm test
```

अपेक्षा करें `tests 13`, `pass 13`, और `fail 0`। हर परिदृश्य का
टोकन-रहित सारांश प्रिंट करने के लिए, यह चलाएँ `npm start`.

## परीक्षण क्या साबित करते हैं

हर परीक्षण का अंत एक ऑडिट से होता है, जो `src/audit.ts`में यह सत्यापित करता है कि हर टोकन
जारी किया गया या स्वीकार किया गया, और यदि किसी फ़्लो ने पहुँच का दायरा बढ़ाया हो तो त्रुटि देता है। जिस फ़्लो को
रुकना चाहिए, उसमें कोई टोकन प्रतिक्रिया या टूल परिणाम भी नहीं होता।

| मानदंड | परीक्षण |
| --- | --- |
| ID-JAG एक्सचेंज में तीन अलग-अलग ऑडियंस, और MCP सर्वर ID-JAG को अस्वीकार करता है | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| क्लाइंट क्रेडेंशियल टोकन में कोई उपयोगकर्ता विषय नहीं होता और वह उपयोगकर्ता-प्रतिनिधित टूल को कॉल नहीं कर सकता | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| गलत ऑडियंस वाला टोकन अस्वीकार किया जाता है, जबकि सही ऑडियंस वाला नियंत्रण टोकन स्वीकार होता है | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| जब EMA का विज्ञापन नहीं किया जाता, तब उपयोगकर्ता प्रतिनिधित्व पर फ़ॉलबैक | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| जब EMA आवश्यक हो या फ़ॉलबैक उपलब्ध न हो, तब साफ़ तौर पर विफलता | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| एक RFC 9207 `iss` बेमेल स्थिति किसी भी टोकन अनुरोध से पहले क्लाइंट को रोक देती है | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| अस्वीकृत रिफ़्रेश टोकन के कारण उन्हीं स्कोप के साथ फिर से प्राधिकरण करना पड़ता है | `handles a declined refresh token by re-authorizing with the same scopes` |
| कोई `offline_access` अनुरोध नहीं, जब AS उसे सूचीबद्ध न करे | `doesn't ask for offline_access when the AS doesn't list it` |
| रिफ़्रेश से स्कोप कभी नहीं बढ़ते | `never lets a refresh add scopes` |
| SEP-2351 क्रम में पाथ वाले मेटाडेटा URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| क्रेडेंशियल जारीकर्ता के आधार पर कुंजीबद्ध होते हैं | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE के साथ उपयोगकर्ता प्रतिनिधित्व, `resource`, और स्टेप-अप | `user delegation steps up to notes:write and acts for Alice` |

यदि आप `iss` तुलना को `checkAuthorizationResponse` में से हटा दें
`src/client.ts`, तो RFC 9207 के दोनों परीक्षण विफल हो जाते हैं।

## यह पोर्ट किन चीज़ों को दोहराता नहीं है

Python लैब में ये चीज़ें भी शामिल हैं, लेकिन इस पोर्ट में नहीं:

- फ़िक्स्चर के विरुद्ध MCP Python SDK प्रमाणीकरण प्रदाता
- सर्वर के स्थानांतरित होने के बाद CIMD और DCR पंजीकरण, और DCR `application_type`
- ID-JAG क्लेम उल्लंघनों और IdP समूह नीति की तालिकाएँ
- एक परीक्षण जो बेमेल `Mcp-Method` या `Mcp-Name` हेडर भेजता है।
  संसाधन सर्वर उनकी जाँच करता है, लेकिन इस पोर्ट का कोई परीक्षण बेमेल नहीं भेजता।
- ट्रांसक्रिप्ट और README की संगतता जाँचें

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->