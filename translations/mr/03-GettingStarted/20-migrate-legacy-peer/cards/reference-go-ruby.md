# Go आणि Ruby संदर्भ नोंदी

> हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

या संदर्भ नोंदी आहेत, अभ्यासक्रम नाही. कोर्समध्ये Go किंवा Ruby
सोल्यूशन नाही, त्यामुळे सामायिक ट्रान्सक्रिप्टवर चालवून पाहण्यासाठी येथे काही नाही. प्रत्येक
नोंद स्थलांतर पथकाला पडणाऱ्या एका सामान्य प्रश्नाचे उत्तर देते आणि त्या उत्तर देणाऱ्या
रिलीजची लिंक देते.

> [!NOTE]
> **अपडताळलेले:** या लॅबसाठी Go किंवा Ruby पैकी काहीही इन्स्टॉल केलेले किंवा चालवलेले नाही. खालील प्रत्येक
> विधान लिंक केलेल्या टॅग केलेल्या स्रोत आणि रिलीज
> नोंदींमधून उद्धृत किंवा परिभाषित केलेले आहे.

## Go 1.9.0: stateful HTTP शांतपणे डाउनग्रेड करतो

Go SDK 1.9.0 ही दुरुस्त्या आणि मजबुतीकरणाची रिलीज आहे. तिच्या
[रिलीज नोंदी](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
म्हणतात की ते "नवीन प्रोटोकॉल आवृत्ती जोडत नाही: `2026-07-28` सर्वात नवीन आवृत्ती राहते
SDK जिच्याशी वाटाघाटी करते". 2026-07-28 साठीचे समर्थन आले
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
आणि त्या रिलीजमध्ये तपासायची सेटिंग नमूद केली आहे:

> streamable HTTP transport प्रोटोकॉल आवृत्तीवरील विनंत्या स्वीकारतो
> `2026-07-28` फक्त तेव्हाच `StreamableHTTPOptions.Stateless = true`. तुम्हाला
> HTTP वर नवीन प्रोटोकॉल उपलब्ध करून द्यायचा असेल, तर सेट करा `Stateless = true`; तुम्हाला
> stateful sessions ठेवायची असतील, तर तुमचे clients डाउनग्रेड होऊन `2025-11-25`.

हे फील्ड आहे `Stateless bool` वर `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 at v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
त्याची टिप्पणी याचा संबंध sessionless MCP शी जोडते
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). मध्ये
stateless mode मध्ये, handler फक्त `POST`स्वीकारतो, आणि `GET` आणि `DELETE` मिळवतात
`405 Method Not Allowed` (L157, L414-423).

**या लॅबसाठी हे का महत्त्वाचे आहे.** Go stateful server आधुनिक
client ला अपयशी ठरवत नाही. तो उत्तर देतो आणि client 2025-11-25 वर येतो. Python SDK 2.3.0 मध्ये या प्रकरणासाठी टिप्पणीदेखील
आहे: असा server जो उत्तर देतो `server/discover` पण
आधुनिक आवृत्तीची जाहिरात करत नाही ("go-sdk चे stateful streamable default हेच
करते") त्याला मिळते `initialize` fallback (`mcp/client/_probe.py` L104-111). हेच
या लॅबचा guard पकडतो ते शांतपणे होणारे `require_modern()` downgrade आहे. तुम्ही
Go HTTP server स्थलांतरित करत असाल, तर सेट करा `Stateless = true` आणि फक्त build नव्हे, trace तपासा.
आणि build तपासा.

## Ruby 1.13.0: एकाहून अधिक प्रक्रियांसाठी subscription bus

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
जोडते pluggable subscription bus
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). तो
ज्या समस्येवर उपाय करतो ती स्केलिंगची आहे: एक `subscriptions/listen` stream चालू असतो
तो स्वीकारलेल्या process मध्येच, त्यामुळे दुसऱ्या worker किंवा
replica ने प्रकाशित केलेला बदल त्याच्यापर्यंत पोहोचत नव्हता. PR याला "आधुनिक lifecycle मधील
cross-process state चा उरलेला एकमेव भाग" म्हणते.

- Streamable HTTP transport ला bus द्या, त्यासोबत `subscription_bus:`
  कीवर्ड
  ([`streamable_http_transport.rb` L262 at v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  त्यात पुढील मेथड्स असल्या पाहिजेत `publish` आणि `subscribe`, अन्यथा transport त्रुटी निर्माण करतो
  `ArgumentError` (L380-382).
- डीफॉल्ट `MCP::Server::SubscriptionBus` एकाच process मध्ये असतो
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- ही [subscriptions मार्गदर्शिका](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  Redis-आधारित bus ची रूपरेषा देते. SDK सोबत कोणताही broker adapter येत नाही.

**Python शी तुलना करा.** हा
[subscriptions धडा](../../19-subscriptions/README.md) Python चे वापरतो
`InMemorySubscriptionBus` आणि नोंदवतो की load balancer मागील replicas ना आवश्यक आहे
सामायिक `SubscriptionBus` publish-subscribe सेवेद्वारे समर्थित. Ruby PR
म्हणतो की ते Python च्या `SubscriptionBus` आणि TypeScript च्या पद्धतीप्रमाणेच seam पोर्ट करते
`ServerEventBus`. तिन्हींचा रचनात्मक प्रश्न एकच आहे: कोणती
process stream धरून ठेवते आणि अन्यत्र केलेला बदल तिच्यापर्यंत कसा पोहोचतो?

## Tiers म्हणजे वैशिष्ट्यांची हमी नव्हे

येथील [SDK सूची](https://modelcontextprotocol.io/docs/sdk), Go आणि Ruby
दोन्ही Tier 1 आहेत. या [SDK tiers पृष्ठावर](https://modelcontextprotocol.io/community/sdk-tiers)
म्हटले आहे की Tasks सारखे protocol extensions "कोणत्याही tier साठी आवश्यक नाहीत". तुम्हाला हवे असलेले वैशिष्ट्य शोधण्यासाठी
प्रत्येक रिलीजच्या नोंदी तपासा.

परत जा [धड्याच्या आढाव्याकडे](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->