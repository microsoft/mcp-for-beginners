# Go और Ruby संदर्भ नोट्स

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ये संदर्भ नोट्स हैं, कोई पाठ्यक्रम-क्रम नहीं। इस पाठ्यक्रम में Go या Ruby का
समाधान नहीं है, इसलिए साझा ट्रांसक्रिप्ट के विरुद्ध चलाने के लिए यहाँ कुछ नहीं है। हर
नोट उस एक सवाल का जवाब देता है जो माइग्रेशन टीम अक्सर पूछती है, और उस
रिलीज़ का लिंक देता है जो उसका जवाब देती है।

> [!NOTE]
> **असत्यापित:** इस लैब के लिए न तो Go और न ही Ruby इंस्टॉल या चलाए गए। नीचे दिया गया हर
> कथन लिंक किए गए टैग किए गए स्रोत और रिलीज़ नोट्स से उद्धृत या उनका
> भावानुवाद है।

## Go 1.9.0: स्टेटफुल HTTP चुपचाप पुराने संस्करण पर बातचीत करता है

Go SDK 1.9.0 सुधारों और मजबूती पर केंद्रित रिलीज़ है। इसके
[रिलीज़ नोट्स](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
कहते हैं, “यह कोई नया प्रोटोकॉल संशोधन नहीं जोड़ता: `2026-07-28` नवीनतम संस्करण बना हुआ है
जिस पर SDK बातचीत करता है।” 2026-07-28 के लिए समर्थन
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
में आया, और उस रिलीज़ में जाँचने की सेटिंग का नाम दिया गया है:

> स्ट्रीम करने योग्य HTTP ट्रांसपोर्ट, प्रोटोकॉल संस्करण
> `2026-07-28` पर ही अनुरोध स्वीकार करता है, जब `StreamableHTTPOptions.Stateless = true`। अगर आप
> HTTP पर नया प्रोटोकॉल उपलब्ध कराना चाहते हैं, तो `Stateless = true`सेट करें; अगर आप
> स्टेटफुल सत्र बनाए रखना चाहते हैं, तो आपके क्लाइंट पुराने संस्करण पर बातचीत करके `2025-11-25`.

फ़ील्ड को `Stateless bool` पर सेट करते हैं `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 पर L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
इसकी टिप्पणी इसे सेशनरहित MCP से जोड़ती है
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)).
स्टेटलेस मोड में, हैंडलर केवल `POST`स्वीकार करता है, और `GET` तथा `DELETE` को प्राप्त होते हैं
`405 Method Not Allowed` (L157, L414-423).

**इस लैब के लिए यह क्यों मायने रखता है.** स्टेटफुल Go सर्वर किसी आधुनिक
क्लाइंट को विफल नहीं करता। वह जवाब देता है, और क्लाइंट 2025-11-25 पर पहुँचता है। Python SDK 2.3.0 में भी इस मामले के लिए एक टिप्पणी
है: ऐसा सर्वर जो जवाब देता है `server/discover` लेकिन
किसी आधुनिक संस्करण का विज्ञापन नहीं करता (“go-sdk का स्टेटफुल स्ट्रीम करने योग्य डिफ़ॉल्ट
ऐसा करता है”) को `initialize` फ़ॉलबैक (`mcp/client/_probe.py` L104-111)मिलता है। यही
वह चुपचाप होने वाला डाउनग्रेड है जिसे इस लैब का `require_modern()` गार्ड पकड़ता है। अगर आप
Go HTTP सर्वर को माइग्रेट करते हैं, तो `Stateless = true` सेट करें और केवल बिल्ड नहीं, बल्कि
ट्रेस भी जाँचें।

## Ruby 1.13.0: एक से अधिक प्रक्रियाओं के लिए सब्सक्रिप्शन बस

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
एक प्लग-इन योग्य सब्सक्रिप्शन बस जोड़ता है
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). यह
जिस समस्या को हल करता है, वह स्केलिंग से जुड़ी है: एक `subscriptions/listen` स्ट्रीम उसी प्रक्रिया में रहती है
जिसने उसे स्वीकार किया था, इसलिए किसी दूसरे वर्कर या रेप्लिका द्वारा प्रकाशित बदलाव उस तक
कभी नहीं पहुँचता। PR इसे “आधुनिक जीवनचक्र में क्रॉस-प्रोसेस स्थिति का आख़िरी बचा हुआ हिस्सा” कहता है।
।

- Streamable HTTP ट्रांसपोर्ट को एक बस दें, साथ में `subscription_bus:`
  कीवर्ड
  ([`streamable_http_transport.rb` v1.13.0 पर L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  उसे इनका जवाब देना होगा: `publish` और `subscribe`नहीं तो ट्रांसपोर्ट यह त्रुटि उठाता है:
  `ArgumentError` (L380-382).
- डिफ़ॉल्ट `MCP::Server::SubscriptionBus` प्रक्रिया के भीतर का है
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- यह [सब्सक्रिप्शन गाइड](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  Redis-समर्थित बस का उदाहरण देती है। SDK के साथ कोई ब्रोकर अडैप्टर नहीं आता।

**इसकी तुलना Python से करें.** Python का
[सब्सक्रिप्शन पाठ](../../19-subscriptions/README.md) Python के
`InMemorySubscriptionBus` का उपयोग करता है और बताता है कि लोड बैलेंसर के पीछे की रेप्लिकाओं को
एक `SubscriptionBus` की ज़रूरत होती है, जो साझा पब्लिश-सब्सक्राइब सेवा पर आधारित हो। Ruby PR
कहता है कि यह Python के `SubscriptionBus` और TypeScript के
`ServerEventBus`जैसा ही इंटरफ़ेस उपलब्ध कराता है। तीनों में डिज़ाइन का सवाल एक ही है:
स्ट्रीम किस प्रक्रिया में रहती है, और कहीं और किया गया बदलाव उस तक कैसे पहुँचता है?

## टियर, सुविधाओं के वादे नहीं हैं

SDK [सूची में](https://modelcontextprotocol.io/docs/sdk), Go और Ruby
दोनों टियर 1 हैं। [SDK टियर पेज](https://modelcontextprotocol.io/community/sdk-tiers)
कहता है कि Tasks जैसे प्रोटोकॉल एक्सटेंशन “किसी भी टियर के लिए आवश्यक नहीं हैं।” अपनी ज़रूरत वाली सुविधा के लिए
हर रिलीज़ के नोट्स देखें।

वापस जाएँ [पाठ्यक्रम के अवलोकन पर](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->