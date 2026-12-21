# उद्यम प्रमाणीकरण प्रयोगशाला: TypeScript समाधान

> यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यो पोर्टले प्रयोगशालाको मुख्य सम्झौता प्रक्रियाभित्रै चलाउँछ, उही स्थानीय issuer हरू,
audience र client ID हरू सहित, जुन [Python समाधानमा छन्](../python/README.md)। यसलाई
MCP transport भन्दा टोकन जारी गर्ने र जाँच्ने कुराहरू समेटेकाले MCP SDK चाहिँदैन। प्रत्येक पटक चलाउँदा हस्ताक्षर कुञ्जीहरू उत्पन्न हुन्छन्, त्यसैले रिपोजिटरीमा कुनै
कुञ्जीहरू राखिएका हुँदैनन्।
।

## पूर्वापेक्षाहरू

- Node.js 26.14.0
- कुनै क्लाउड स्रोत, खाता वा नेटवर्क पहुँच आवश्यक छैन

## यसलाई चलाउनुहोस्

यो फोल्डरबाट चलाउनुहोस्:

```powershell
npm ci
npm run build
npm test
```

अपेक्षा गर्नुहोस् `tests 13`, `pass 13`र `fail 0`। प्रत्येक परिदृश्यको
टोकनरहित सारांश छाप्न, चलाउनुहोस् `npm start`.

## परीक्षणहरूले के प्रमाणित गर्छन्

हरेक परीक्षणको अन्त्यमा एउटा अडिट हुन्छ, जुन `src/audit.ts`मा, प्रत्येक टोकनलाई जाँच गर्छ
जारी गरिएको वा स्वीकार गरिएको, र कुनै पनि प्रवाहले पहुँच विस्तार गरेको भए त्रुटि दिन्छ। रोक्नुपर्ने प्रवाहले
टोकनको जवाफ वा उपकरणको नतिजा पनि दिँदैन।

| मापदण्ड | परीक्षण |
| --- | --- |
| ID-JAG आदानप्रदानमा तीनवटा भिन्न audience हुन्छन्, र MCP सर्भरले ID-JAG अस्वीकार गर्छ | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| client credentials टोकनमा प्रयोगकर्ता subject हुँदैन र यसले प्रयोगकर्ताले प्रत्यायोजित गरेको उपकरण चलाउन सक्दैन | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| गलत audience भएको टोकन अस्वीकार गरिन्छ, र सही audience भएको नियन्त्रण टोकन स्वीकार गरिन्छ | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA को विज्ञापन नगरिएको अवस्थामा प्रयोगकर्ता प्रत्यायोजनमा फर्कन्छ | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA आवश्यक हुँदा वा fallback नहुँदा स्पष्ट रूपमा असफल हुन्छ | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 को `iss` बेमेलले कुनै टोकन अनुरोध गर्नुअघि नै client लाई रोक्छ | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| अस्वीकृत refresh token ले उही scopes सहित पुनःप्राधिकरण गराउँछ | `handles a declined refresh token by re-authorizing with the same scopes` |
| कुनै `offline_access` अनुरोध हुँदैन जब AS ले त्यसलाई सूचीबद्ध गरेको हुँदैन | `doesn't ask for offline_access when the AS doesn't list it` |
| refresh ले कहिल्यै scopes थप्दैन | `never lets a refresh add scopes` |
| SEP-2351 को क्रमअनुसार path भएका metadata URL हरू | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| प्रमाणपत्रहरू issuer का आधारमा राखिन्छन् | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE सहितको प्रयोगकर्ता प्रत्यायोजन, `resource`र step-up | `user delegation steps up to notes:write and acts for Alice` |

यदि तपाईंले `iss` तुलना हटाउनुभयो भने `checkAuthorizationResponse` बाट
`src/client.ts`मा, RFC 9207 का दुवै परीक्षण असफल हुन्छन्।

## यो पोर्टले के दोहोर्‍याउँदैन

Python प्रयोगशालाले यी कुराहरू पनि समेट्छ, तर यो पोर्टले समेट्दैन:

- fixture हरूविरुद्ध MCP Python SDK का प्रमाणीकरण provider हरू
- सर्भर सारिएपछि CIMD र DCR दर्ता, साथै DCR `application_type`
- ID-JAG claim उल्लङ्घन र IdP समूह नीतिका तालिकाहरू
- बेमेल `Mcp-Method` वा `Mcp-Name` हेडरहरू पठाउने परीक्षण।
  resource server ले तिनलाई जाँच्छ, तर यस पोर्टको कुनै पनि परीक्षणले बेमेल मान पठाउँदैन।
- transcript र README बीचको एकरूपता जाँचहरू

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->