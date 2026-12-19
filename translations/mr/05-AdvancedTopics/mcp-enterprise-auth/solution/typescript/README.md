# एंटरप्राइझ ऑथ लॅब: TypeScript समाधान

> हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

हा पोर्ट लॅबचा मुख्य करार प्रक्रियेच्या आत चालवतो, त्याच स्थानिक जारीकर्त्यांसह,
प्रेक्षक आणि क्लायंट IDs, जे [Python समाधानात आहेत](../python/README.md). यात
MCP SDK ची गरज नाही, कारण यात token जारी करणे आणि तपासण्या समाविष्ट आहेत,
प्रत्येक रनमध्ये स्वाक्षरीसाठीच्या keys तयार होतात, त्यामुळे repository मध्ये कोणत्याही
keys साठवलेल्या नाहीत.

## पूर्वअट

- Node.js 26.14.0
- कोणतेही cloud resources, accounts किंवा network access नाही

## चालवा

या फोल्डरमधून, चालवा:

```powershell
npm ci
npm run build
npm test
```

पुढील अपेक्षा ठेवा `tests 13`, `pass 13`आणि `fail 0`. प्रत्येक scenario चा
token-free सारांश छापण्यासाठी, चालवा `npm start`.

## चाचण्या काय सिद्ध करतात

प्रत्येक चाचणी audit ने संपते, जो `src/audit.ts`मध्ये
जारी केलेला किंवा स्वीकारलेला प्रत्येक token तपासतो आणि कोणत्याही flow ने access वाढवला असल्यास त्रुटी देतो. ज्या flow ने
थांबलेच पाहिजे, त्यात token response किंवा tool result देखील नसतो.

| निकष | चाचणी |
| --- | --- |
| ID-JAG देवाणघेवाणीत तीन वेगवेगळे audiences, आणि MCP server ID-JAG नाकारतो | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| client credentials token मध्ये वापरकर्त्याचा subject नसतो आणि तो वापरकर्त्याने सोपवलेले tool वापरू शकत नाही | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| चुकीच्या audience असलेला token नाकारला जातो, आणि योग्य audience असलेला control स्वीकारला जातो | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA ची जाहिरात केलेली नसल्यास वापरकर्ता delegation कडे fallback | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA आवश्यक असल्यास किंवा fallback उपलब्ध नसल्यास स्वच्छपणे अपयश | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 मधील `iss` mismatch मुळे token साठी कोणतीही विनंती करण्यापूर्वी client थांबतो | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| नाकारलेल्या refresh token मुळे त्याच scopes सह पुन्हा authorization केले जाते | `handles a declined refresh token by re-authorizing with the same scopes` |
| कोणतीही `offline_access` AS ने ते सूचीबद्ध केलेले नसल्यास | `doesn't ask for offline_access when the AS doesn't list it` |
| refresh मुळे scopes कधीही वाढत नाहीत | `never lets a refresh add scopes` |
| SEP-2351 क्रमातील path असलेले metadata URLs | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| credentials ची मांडणी issuer नुसार केली जाते | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE सह वापरकर्ता delegation, `resource`, आणि step-up | `user delegation steps up to notes:write and acts for Alice` |

तुम्ही `iss` मधून `checkAuthorizationResponse` मधील
`src/client.ts`तुलना काढून टाकल्यास, RFC 9207 च्या दोन्ही चाचण्या अयशस्वी होतात.

## या पोर्टमध्ये काय समाविष्ट नाही

Python लॅबमध्ये पुढील गोष्टींचाही समावेश आहे, पण या पोर्टमध्ये नाही:

- fixtures विरुद्ध MCP Python SDK चे auth providers
- server हलवल्यानंतरचे CIMD आणि DCR registration, तसेच DCR `application_type`
- ID-JAG claim उल्लंघने आणि IdP group policy यांची तक्त्यांतील मांडणी
- विसंगत `Mcp-Method` किंवा `Mcp-Name` headers पाठवणारी चाचणी. हे
  resource server तपासतो, पण या पोर्टमधील कोणतीही चाचणी विसंगत मूल्य पाठवत नाही.
- transcript आणि README सुसंगतता तपासण्या

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->