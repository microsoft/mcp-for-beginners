# मॉड्यूल 02 स्थलांतराचा पुरावा

निरीक्षण केले **3 डिसेंबर 2026 (UTC)**. हा अहवाल इंग्रजीतील
मॉड्यूल 02 चे धडे आणि `samples/cimd-dcr-auth`, संपूर्ण अभ्यासक्रम नव्हे.
हे स्थलांतर स्वतंत्र अवलंबित्व अद्यतनावर आधारित आहे
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
ही पुल रिक्वेस्ट त्यात एकत्र केलेली, बदललेली किंवा तिची जागा घेतलेली नाही.

## लक्ष्य आणि स्रोत-आधार

- प्रोटोकॉल: [MCP `2026-07-28`][spec]नवीनतम अधिकृत स्थिर आवृत्ती,
  पडताळणीच्या दिवशी निरीक्षण केलेली.
- रनटाइम: Node.js **26.14.0**, npm **11.21.3**.
- अधिकृत TypeScript SDK: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, अधिकृत प्रकाशन स्रोताच्या या commit वरून तयार केलेले
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  तयार CLI चे `--version` परत करते `2.17.0`.

नमुना पडताळलेल्या SDK घोषणांचे आणि या upstream स्रोतांचे अनुसरण करतो:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([आधुनिक सेवा-पुरवठा फॅक्टरी][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([primitive नोंदणी आणि scope आव्हाने][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth ऑर्केस्ट्रेशन आणि issuer बाइंडिंग][oauth]).

हे स्रोत-संदर्भ आहेत; अभ्यासक्रमातील नमुना कॉपी केला आहे असा दावा नाही
upstream नमुन्यातून. अभ्यासक्रमातील चाचण्या मूळ integration code आहेत.

## मूळ कमांडचे परिणाम

येथून चालवा `02-Security/samples/cimd-dcr-auth` वरील रनटाइमसह:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| तपासणी | निरीक्षित परिणाम |
| --- | --- |
| स्वच्छ lockfile स्थापना | उत्तीर्ण |
| TypeScript strict build | उत्तीर्ण |
| मूळ चाचण्या | 21 उत्तीर्ण, मूळ 12 चाचण्यांसह |
| प्रत्यक्ष Inspector CLI integration | 1 उत्तीर्ण: साधनांची यादी मिळवणे, दोन्ही साधने कॉल करणे |
| यापूर्वीचे मूळ npm audit | Exit 0; शून्य निष्कर्ष मिळाले |
| अंतिम audit रीफ्रेश | अप्रमाणित: HTTP 429; थेट registry TLS अपयश |

`test:inspector` यासाठी आवश्यक आहे `INSPECTOR_CLI` स्थापित किंवा
स्रोतावरून तयार केलेल्या 2.17.0 CLI entry point चे नाव सांगणे. ते हेच Node
चाचणी रनरप्रमाणे executable वापरून ती फाइल चालवते. Inspector जागतिक स्तरावर स्थापित केले जात नाही किंवा
एखाद्या व्यक्तीची जतन केलेली OAuth credentials वापरली जात नाहीत.

Inspector चे npm artifact पडताळले गेले नाही: audit ची तयारी सुरू असताना कॉन्फिगर केलेल्या registry ने
2.17.0 artifact उपलब्ध करून दिले नाही. येथे यशस्वी
अंमलबजावणी हा अधिकृत **स्रोत बिल्डचा पुरावा आहे**, , पण
की `npx` प्रत्येक registry मध्ये ती आवृत्ती उपलब्ध होते, याचा पुरावा नाही.

कॉन्फिगर केलेल्या registry वरील अंतिम advisory रीफ्रेशमध्ये HTTP
`429 Too Many Requests`परत आला. स्वतंत्र विनंती `registry.npmjs.org` अपयशी ठरली
तिच्या TLS handshake मध्ये; TLS पडताळणी बंद केलेली नव्हती. यापूर्वी यशस्वी
audit मध्ये शून्य निष्कर्ष मिळाले, पण दोन्ही अयशस्वी रीफ्रेश हे स्वच्छ audit नव्हते.

## चाचण्या काय तपासतात

resource server चाचण्यांमध्ये आणि सामान्य startup वेळी समान application factory आणि JWT verifier वापरतो.
उत्पादनातील authentication bypass नाही.
वेगळा issuer फक्त `test/` येथे अस्तित्वात असतो आणि प्रत्येक fixture साठी नव्या signing
keys तयार करतो.

- प्रत्यक्ष HTTP `server/discover`, `tools/list`आणि दोन्ही `tools/call`
  क्रिया; आधुनिक request metadata आणि समांतर headers.
- `resultType: "complete"`, खाजगी discovery/यादीतील cache सूचना, असमर्थित
  आवृत्ती `-32022`, legacy initialization नाकारणे, आणि `405` साठी
  session-शैलीतील GET/DELETE क्रिया.
- JWT पडताळणी, authorization नसणे किंवा चुकीचे असणे, मुदत संपणे, issuer,
  audience, client identity, scopes, Host आणि Origin वर्तन.
- `403 insufficient_scope` यापूर्वी शोधता येण्याजोगे scope आव्हान देऊन
  `greet` चालते; `registration-info` पडताळलेल्या callers साठी उपलब्ध राहते.
- resource indicators सह अधिकृत SDK S256 authorization-code exchange.
  चाचणी issuer कोडला त्याच्या challenge, client, redirect URI
  आणि resource शी बांधतो, त्यानंतर resource server ने स्वीकारलेला वास्तविक JWT जारी करतो.
- exchange पूर्वी RFC 9207 issuer तपासण्या, issuer ची अचूक तुलना आणि
  दुसरा authorization server निवडताना issuer-keyed नोंदणी.
- DCR विनंती/प्रतिसाद सुसंगतता, CIMD identifier/दस्तऐवजाची रचना, आणि
  सेवेतील अपयशांना authentication
  यश किंवा अवैध user-token पर्यायाऐवजी त्रुटी म्हणून जतन करणे.

या नमुन्यात resources, prompts, subscriptions, application state handles किंवा MRTR
परस्परक्रिया जाहीर केलेल्या नाहीत. त्यांच्या सुरक्षा आवश्यकता
धड्यांमध्ये स्पष्ट केल्या आहेत; अंमलात आणलेल्या चाचणी व्याप्ती म्हणून दाखवलेल्या नाहीत.

## दस्तऐवजीकरण आणि व्याप्तीच्या मर्यादा

सर्व सहा इंग्रजी सुरक्षा धडे आणि नमुन्याचा README लक्ष्य
आवृत्ती आणि सध्याचे authorization/सुरक्षा स्रोत नमूद करतात. दिलेल्या संदर्भांतील
दुव्यांच्या दुरुस्त्या समाविष्ट आहेत. अनुवाद आणि अनुवादित प्रतिमा बदललेल्या नाहीत;
अनुवाद प्रक्रियेने इंग्रजी स्रोतांवरून त्या पुन्हा तयार करणे आवश्यक आहे.

यांच्या तुलनेत अनुवाद स्रोत `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

नियमित मर्यादित Markdown lint अजूनही **अपयशी ठरते** आधीपासूनच्या स्वरूपन समस्यांमुळे:
मूळ सात दस्तऐवजांमध्ये, न बदललेल्या सुरक्षा बेसलाइनवरील 666 निष्कर्षांच्या तुलनेत 659 निष्कर्ष.
ओळींची लांबी वगळून केलेल्या स्वतंत्र तुलनेत
272 विरुद्ध 278 निष्कर्ष आढळतात. स्थलांतर स्वच्छ lint
निकालाचा दावा करत नाही किंवा repository-व्यापी lint नियम दडपून टाकत नाही.

मर्यादित Markdown दुवा तपासणीत सर्व 37 स्थानिक फाइल दुवे सोडवले आणि
नवीन request-model anchors तपासले. 77 वेगवेगळ्या बाह्य URL पैकी 75 नी
यशस्वीरित्या प्रतिसाद दिला. ISO 27001 पृष्ठाने HTTP 403 दिला, आणि जोडलेल्या Microsoft
Tech Community API Management लेखाने HTTP 400 दिला; दोन्ही
**अप्रमाणित आहेत**, तुटलेले असल्याची पुष्टी झालेली नाही किंवा त्यांना गुपचूप यशस्वी मानलेले नाही.
raw HTML दुवे, code blocks मधील URL आणि असंबंधित anchors
या तपासणीचा भाग नव्हते.

OAuth चाचण्यांमध्ये loopback issuer वापरून संमती आणि redirects चे अनुकरण केले आहे.
ही प्रत्यक्ष identity-provider ची/browser चाचणी नाही. सार्वजनिक HTTPS CIMD
होस्टिंग आणि माहिती मिळवणे, वास्तविक वापरकर्त्याची संमती, provider dashboard सेटिंग्ज,
refresh-token धोरण, cloud deployment आणि उत्पादनातील SSRF/egress
अंमलबजावणी अजूनही **अप्रमाणित आहे**. देखभाल केली जाणारी authorization provider वापरा
आणि [सध्याचे authorization][auth] आणि [सुरक्षा मार्गदर्शन][security]
उत्पादनात तैनात करण्यापूर्वी लागू करा.

अवलंबित्व audit हा विशिष्ट वेळेचा package-manager निकाल आहे; तो
सुरक्षा मंजुरी, GitHub alerts चे निराकरण किंवा प्रत्येक
साधनाच्या वर्तनाचे audit नाही. मूळ alert नोंदी आणि खाजगी audit माहिती या
सार्वजनिक अहवालात समाविष्ट केलेली नाही.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->