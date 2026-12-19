# TypeScript में बहु-राउंड-ट्रिप इनपुट

यह पाठ [MCP विनिर्देश 2026-07-28 को लक्षित करता है](https://modelcontextprotocol.io/specification/2026-07-28).

टाइप किए गए elicitation helpers, signed state, स्पष्ट user input, और retry के बारे में जानें
नए ID के साथ। identity और replay सीमाएँ पढ़ें [पहचान और replay की सीमाएँ](../../README.md#protect-continuation-state).

## पूर्वापेक्षाएँ और सेटअप

मानक लाइब्रेरी टेस्ट रनर के लिए Node.js 26.14.0 और Python 3.13.17 का उपयोग करें।
इस डायरेक्टरी में:

```powershell
npm ci
npm run build
```

मॉड्यूलर क्लाइंट/सर्वर/कोर पैकेज 2.4.0 पर पिन किए गए हैं, Node अडैप्टर को
2.1.2 पर, Zod को 4.6.7 पर, और TypeScript को 6.0.3 पर पिन किया गया है। मॉड्यूलर SDK का न्यूनतम समर्थित संस्करण
2.0.0 है; इस नमूने में repository का नया लक्ष्य इस्तेमाल किया गया है।

यह `cross-spawn` ओवरराइड upstream 7.1.1 रिलीज़ commit को पिन करता है
`f408280b07671b1c24d22c7282259016da80403a`, repository की परंपरा का अनुसरण करते हुए
पैच की गई Windows प्रक्रिया-प्रारंभ निर्भरता के लिए। npm लॉकफ़ाइल के आर्काइव की अखंडता की पुष्टि करता है; TLS बायपास की ज़रूरत नहीं है।
लॉकफ़ाइल की आर्काइव अखंडता की पुष्टि करता है; TLS बायपास की ज़रूरत नहीं है।

## चलाएँ

```powershell
npm run client
```

अपेक्षित है `input_required: original request has ended`. टाइप करें `brief` जब
संकेत मिलने पर। `complete:` कंटेंट ऐरे में शामिल है `brief note about MCP`.
इसके साथ दोहराएँ `decline` या `cancel`; बिना किसी नोट के त्रुटि परिणाम की अपेक्षा करें।

HTTP के लिए, इस सर्वर को चालू रखें:

```powershell
npm start -- --http
```

किसी अन्य टर्मिनल में:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

इंटरैक्शन वही है। सर्वर को Ctrl+C से रोकें।

## सत्यापित करें

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

पाँच टेस्ट पास होने और `preview_note` टूल की अपेक्षा करें। टेस्ट अपने सर्वर शुरू और बंद करते हैं।
वे अपने सर्वर शुरू और बंद करते हैं। Inspector खोज की जाँच करता है; SDK क्लाइंट टेस्ट पूरे राउंड ट्रिप को परखते हैं।
पूरे राउंड ट्रिप को परखते हैं। देखें [API स्रोत और प्रमाण](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->