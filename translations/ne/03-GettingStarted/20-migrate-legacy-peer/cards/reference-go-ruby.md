# Go र Ruby का सन्दर्भ टिप्पणीहरू

> यो पाठले लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यी सन्दर्भ टिप्पणीहरू हुन्, पाठ्यक्रम होइनन्। पाठ्यक्रममा Go वा Ruby को
समाधान छैन, त्यसैले साझा ट्रान्सक्रिप्टमा परीक्षण गर्न यहाँ केही छैन। प्रत्येक
टिप्पणीले माइग्रेसन टोलीले सामान्यतया सोध्ने एउटा प्रश्नको जवाफ दिन्छ, साथै त्यसको जवाफ दिने
रिलीजको लिङ्क पनि दिन्छ।

> [!NOTE]
> **अपुष्ट:** यो प्रयोगशालाका लागि Go वा Ruby मध्ये कुनै पनि इन्स्टल गरिएको वा चलाइएको थिएन। तलका प्रत्येक
> कथन ट्याग गरिएको स्रोत वा त्यसले लिङ्क गरेका रिलीज नोटहरूबाट उद्धृत वा
> भावानुवाद गरिएको हो।

## Go 1.9.0: अवस्था-सहितको HTTP ले चुपचाप संस्करण घटाएर मिलाउँछ

Go SDK 1.9.0 सुधार र सुदृढीकरणको रिलीज हो। यसका
[रिलीज नोटहरू](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
ले भन्छन्, यसले "कुनै नयाँ प्रोटोकल संशोधन थप्दैन: `2026-07-28` नै सबैभन्दा नयाँ संस्करण रहन्छ
जसमा SDK ले मिलाउँछ"। 2026-07-28 को समर्थन
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
मा आयो, र त्यस रिलीजले जाँच्नुपर्ने सेटिङको नाम दिन्छ:

> Streamable HTTP ट्रान्सपोर्टले प्रोटोकल संस्करणमा अनुरोधहरू स्वीकार गर्छ
> `2026-07-28` त्यतिबेला मात्र जब `StreamableHTTPOptions.Stateless = true`। यदि तपाईं
> HTTP मार्फत नयाँ प्रोटोकल उपलब्ध गराउन चाहनुहुन्छ भने, सेट गर्नुहोस् `Stateless = true`; यदि तपाईं
> अवस्था-सहितका सत्रहरू कायम राख्न चाहनुहुन्छ भने, तपाईंका क्लाइन्टहरू संस्करण घटाएर मिलाउँदै `2025-11-25`.

यो फिल्ड `Stateless bool` मा `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 को L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
यसको टिप्पणीले यसलाई सत्रविहीन MCP सँग जोड्छ
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))।
अवस्था-रहित मोडमा, ह्यान्डलरले केवल `POST`स्वीकार गर्छ, र `GET` र `DELETE` पाउँछन्
`405 Method Not Allowed` (L157, L414-423).

**यो प्रयोगशालाका लागि यसको महत्त्व.** अवस्था-सहितको Go सर्भरले आधुनिक
क्लाइन्टलाई असफल बनाउँदैन। यसले जवाफ दिन्छ, र क्लाइन्ट 2025-11-25 मा पुग्छ। Python SDK 2.3.0 मा यो अवस्थाका लागि एउटा टिप्पणीसमेत
छ: जवाफ दिने तर `server/discover` नगर्ने सर्भरले
आधुनिक संस्करणको विज्ञापन ("go-sdk को अवस्था-सहितको streamable पूर्वनिर्धारित सेटिङले
यही गर्छ") ले `initialize` फलब्याक (`mcp/client/_probe.py` L104-111)पाउँछ। यही
यो प्रयोगशालाको गार्डले `require_modern()` पत्ता लगाउने मौन संस्करण-घटाइ हो। यदि तपाईं
Go HTTP सर्भर माइग्रेट गर्दै हुनुहुन्छ भने, सेट गर्नुहोस् `Stateless = true` र केवल बिल्ड मात्र होइन, ट्रेस पनि जाँच्नुहोस्।
।

## Ruby 1.13.0: एकभन्दा बढी प्रक्रियाका लागि सदस्यता बस

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
प्लग गर्न मिल्ने सदस्यता बस
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))थप्छ। यसले समाधान गर्ने
समस्या स्केलिङसम्बन्धी हो: एउटा `subscriptions/listen` स्ट्रिम
यसलाई स्वीकार गरेको प्रक्रियामै रहन्छ, त्यसैले अर्को वर्कर वा
रेप्लिकाले प्रकाशित गरेको परिवर्तन त्यहाँ कहिल्यै पुग्दैन। PR ले यसलाई "आधुनिक जीवनचक्रमा प्रक्रियापारि रहने अवस्थाको
अन्तिम बाँकी अंश" भन्छ।

- Streamable HTTP ट्रान्सपोर्टलाई `subscription_bus:`
  कुञ्जीशब्द
  ([`streamable_http_transport.rb` v1.13.0 को L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  सँग प्रतिक्रिया दिनुपर्छ `publish` र `subscribe`; नत्र ट्रान्सपोर्टले
  `ArgumentError` (L380-382).
- उठाउँछ। पूर्वनिर्धारित `MCP::Server::SubscriptionBus` कार्यान्वयन प्रक्रियाभित्रै हुन्छ
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- । [सदस्यता मार्गदर्शिकाले](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  Redis-आधारित बसको रूपरेखा दिन्छ। SDK सँग कुनै ब्रोकर एडाप्टर समावेश हुँदैन।

**यसलाई Python सँग तुलना गर्नुहोस्.** सदस्यता पाठ
[ले](../../19-subscriptions/README.md) Python को
`InMemorySubscriptionBus` प्रयोग गर्छ र लोड ब्यालेन्सर पछाडिका रेप्लिकाहरूलाई
साझा प्रकाशन-सदस्यता सेवामा आधारित `SubscriptionBus` चाहिने कुरा उल्लेख गर्छ। Ruby PR
ले Python को `SubscriptionBus` र TypeScript को
`ServerEventBus`जस्तै एउटै जोड्ने बिन्दु ल्याएको बताउँछ। तीनैमा डिजाइनसम्बन्धी प्रश्न एउटै हो: कुन
प्रक्रियाले स्ट्रिम राख्छ, र अन्यत्र गरिएको परिवर्तन त्यससम्म कसरी पुग्छ?

## टियरहरू सुविधाका प्रतिज्ञा होइनन्

मा [SDK सूची](https://modelcontextprotocol.io/docs/sdk)मा Go र Ruby
दुवै Tier 1 हुन्। [SDK टियर पृष्ठ](https://modelcontextprotocol.io/community/sdk-tiers)
ले Tasks जस्ता प्रोटोकल विस्तारहरू "कुनै पनि टियरका लागि आवश्यक छैनन्" भन्छ। तपाईंलाई चाहिने सुविधाका लागि
हरेक रिलीजका नोटहरू जाँच्नुहोस्।

पाठको [सिंहावलोकनमा फर्कनुहोस्](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->