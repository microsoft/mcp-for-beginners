# MCP सर्वर परिनियोजित करना

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यवर्ती। **अनुमानित समय:** 60–120 मिनट, सेटअप को छोड़कर
और प्रोविज़निंग। **पूर्वापेक्षा:** [परीक्षण](../08-testing/README.md) और
लर्निंग पाथ में वर्णित [लर्निंग पाथ](../README.md#your-learning-path).

**यात्रा:** [पिछला: परीक्षण](../08-testing/README.md) |
[अगला: व्यावहारिक कार्यान्वयन](../../04-PracticalImplementation/README.md).

होस्टिंग प्लेटफ़ॉर्म चुनने से पहले आधुनिक MCP सर्वर को पैकेज करें। केवल पैकेज
अपग्रेड पर्याप्त नहीं है: तैनात क्लाइंटों को आधुनिक खोज का उपयोग करना चाहिए और
हर कॉल पर अनुरोध मेटाडेटा और HTTP रूटिंग हेडर भेजने चाहिए।

## सीखने के उद्देश्य

- स्थानीय सबप्रोसेस और नेटवर्क सेवा के बीच चयन करें।
- चेक-इन किए गए आधुनिक सर्वर को कंटेनर में पैकेज करें।
- क्लाउड परिनियोजन से पहले आवश्यक प्राधिकरण और नेटवर्क नियंत्रण पहचानें।

## स्थानीय सबप्रोसेस

stdio होस्ट स्वयं सर्वर शुरू करता है। बनाएँ
[TypeScript का पहला सर्वर](../01-first-server/solution/typescript/README.md)
Node.js 26.14.0 LTS के साथ:
ये कमांड चलाएँ `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

होस्ट को लॉन्च करने के लिए कॉन्फ़िगर करें `node` का पूर्ण पथ देकर `build/index.js`.
ऐसे होस्ट का उपयोग करें जो समर्थन करता हो `2026-07-28`; कस्टम क्लाइंटों को उस संशोधन को पिन करना होगा।
स्टार्टअप डायग्नोस्टिक्स को stdout पर न डालें।

## स्थानीय HTTP कंटेनर

चेक-इन किए गए का उपयोग करें [Java कैलकुलेटर](../samples/java/calculator/README.md),
जो असंबंधित पुराने weather server के बजाय आधुनिक MCP लागू करता है।
इसकी Dockerfile, Java 25 और Maven 3.9.16 पर बनती है।

से `03-GettingStarted/samples/java/calculator`, चलाएँ:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

पता ओवरराइड सेवा को ट्रैफ़िक प्राप्त करने देता है **कंटेनर के अंदर**.
होस्ट पोर्ट केवल loopback पर बंधा रहता है। होस्ट पोर्ट बाइंडिंग को बदलकर
`0.0.0.0` न करें, और इसे इंटरनेट पर प्रकाशित न करें: यह स्थानीय कैलकुलेटर कोई
प्रमाणित रिमोट सेवा नहीं है।

Inspector 2.18.0 कनेक्ट करें:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

आधुनिक Streamable HTTP स्व-निहित POST अनुरोधों का उपयोग करता है, न कि `/sse`,
`initialize`, सत्र ID, या किसी अलग GET notification stream का। SDK
सेट करता है `MCP-Protocol-Version`, `Mcp-Method`, और नामित ऑपरेशनों के लिए,
`Mcp-Name`, JSON-RPC बॉडी के अनुरूप।

## क्लाउड परिनियोजन

कंटेनर सेवाएँ, Kubernetes और उपयुक्त serverless प्लेटफ़ॉर्म होस्ट कर सकते हैं
इसी प्रोटोकॉल को। इस स्थानीय उदाहरण को उजागर करने से पहले, लागू करें और सत्यापित करें:

1. HTTPS और प्राधिकरण, इनके अनुसार
   [वर्तमान प्राधिकरण आवश्यकताएँ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. परिनियोजित endpoint के लिए सटीक विश्वसनीय Host और Origin नीतियाँ।
1. Secret storage, token audience validation और हर operation पर authorization।
1. अनुरोध सीमाएँ, cancellation, timeouts, health probes और stderr या telemetry logging।
1. आवश्यकता पड़ने पर स्पष्ट application handles के लिए साझा स्थायी स्टोरेज, साथ में
   caller binding, expiry और प्रति-operation authorization।

प्रोटोकॉल सत्रों को पहचान या प्राधिकरण के रूप में उपयोग न करें। कॉन्फ़िगर करें
परिनियोजित endpoint के लिए क्लाइंट और सत्यापित करें `/mcp` खोज, हर उजागर किए गए
tool, routing-header rejection और unsupported-version error। `-32022`.

**सत्यापन की सीमाएँ:** स्थानीय Java प्रोटोकॉल परीक्षण क्लाउड संसाधनों के बिना चलते हैं।
Docker image निर्माण, platform provisioning, public ingress और लाइव क्लाउड
authorization को अभी भी आपके परिवेश में जाँचना होगा।
इस अभ्यास में कोई क्लाउड परिनियोजन या बिल योग्य संसाधन निर्माण शामिल नहीं है।

## समस्या निवारण

यदि स्थानीय कंटेनर शुरू नहीं हो सकता, तो Docker का आउटपुट देखें और जाँचें कि पोर्ट
8080 पहले से उपयोग में तो नहीं है। यदि Inspector कनेक्ट नहीं हो सकता, तो जाँचें कि कंटेनर
चल रहा है और होस्ट पोर्ट loopback पर बंधा है।

## अपनी समझ जाँचें

1. कंटेनर उदाहरण होस्ट पोर्ट को किससे बाँधता है `127.0.0.1`?
2. क्या MCP प्रोटोकॉल सत्र प्रमाणीकरण तंत्र है?

loopback बाइंडिंग अन्य होस्टों से पहुँच सीमित करती है। प्रोटोकॉल सत्र
प्रमाणीकरण तंत्र नहीं हैं; इसके बजाय हर operation पर प्राधिकरण लागू करें।

## सारांश

स्थानीय सर्वरों को सीमित एक्सपोज़र के साथ चलाएँ, और परिवहन तथा प्राधिकरण
नियंत्रणों को दूरस्थ पहुँच के लिए सर्वर परिनियोजित करने से पहले सत्यापित करें।

## अतिरिक्त संसाधन

- [Azure Container Apps का अवलोकन](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP परिवहन आवश्यकताएँ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP सुरक्षा के सर्वोत्तम अभ्यास](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## आगे क्या

आगे बढ़ें [व्यावहारिक कार्यान्वयन](../../04-PracticalImplementation/README.md).
वैकल्पिक गहन अध्ययन के लिए, देखें [उन्नत सर्वर विषय](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->