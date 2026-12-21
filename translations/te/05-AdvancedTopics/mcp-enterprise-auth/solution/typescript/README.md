# ఎంటర్‌ప్రైజ్ ప్రామాణీకరణ ప్రయోగశాల: TypeScript పరిష్కారం

> ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ పోర్ట్ ప్రయోగశాల యొక్క ప్రధాన కాంట్రాక్ట్‌ను అదే ప్రాసెస్‌లో అమలు చేస్తుంది; ఇందులో అదే స్థానిక ఇష్యూయర్‌లు,
ఆడియన్స్‌లు మరియు క్లయింట్ IDలు [Python పరిష్కారంలో ఉన్నట్లే](../python/README.md). దీనికి
MCP ట్రాన్స్‌పోర్ట్‌ అవసరం లేదు, ఎందుకంటే ఇది టోకెన్ జారీ మరియు తనిఖీలను కవర్ చేస్తుంది కానీ
MCP ట్రాన్స్‌పోర్ట్‌ను కాదు. ప్రతి రన్ దాని సంతకం కీలను రూపొందిస్తుంది, కాబట్టి రిపాజిటరీలో
కీలు ఉండవు.

## ముందస్తు అవసరాలు

- Node.js 26.14.0
- క్లౌడ్ వనరులు, ఖాతాలు లేదా నెట్‌వర్క్ యాక్సెస్ అవసరం లేదు

## దీన్ని అమలు చేయండి

ఈ ఫోల్డర్ నుండి, ఈ ఆదేశాన్ని అమలు చేయండి:

```powershell
npm ci
npm run build
npm test
```

ఇలా ఆశించండి `tests 13`, `pass 13`మరియు `fail 0`. ప్రతి సన్నివేశం యొక్క
టోకెన్-రహిత సారాంశాన్ని ముద్రించడానికి, ఈ ఆదేశాన్ని అమలు చేయండి `npm start`.

## పరీక్షలు ఏమి నిరూపిస్తాయి

ప్రతి పరీక్ష ఆడిట్‌తో ముగుస్తుంది, `src/audit.ts`లో ప్రతి టోకెన్‌ను ధృవీకరించి
జారీ చేయబడిందా లేదా ఆమోదించబడిందా అని తనిఖీ చేస్తుంది; ఏదైనా ప్రవాహం యాక్సెస్‌ను విస్తరించిందని తేలితే విఫలమవుతుంది. ఆగాల్సిన ప్రవాహానికి
టోకెన్ ప్రతిస్పందన లేదా టూల్ ఫలితం కూడా ఉండదు.

| ప్రమాణం | పరీక్ష |
| --- | --- |
| ID-JAG మార్పిడిలో మూడు వేర్వేరు ఆడియన్స్‌లు ఉంటాయి; MCP సర్వర్ ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| క్లయింట్ క్రెడెన్షియల్స్ టోకెన్‌లో వినియోగదారు సబ్జెక్ట్ ఉండదు; అది వినియోగదారు ప్రతినిధి ద్వారా పనిచేసే టూల్‌ను పిలవలేదు | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| తప్పు ఆడియన్స్ ఉన్న టోకెన్ తిరస్కరించబడుతుంది; సరైన ఆడియన్స్ ఉన్న నియంత్రణ టోకెన్‌తో పోల్చి చూస్తారు | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA ప్రకటించబడనప్పుడు వినియోగదారు ప్రతినిధి ద్వారా పనిచేయడానికి మారుతుంది | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA తప్పనిసరి అయినప్పుడు లేదా ప్రత్యామ్నాయం లేనప్పుడు సరిగ్గా విఫలమవుతుంది | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` అసమతుల్యత ఏ టోకెన్ అభ్యర్థనకూ ముందే క్లయింట్‌ను ఆపుతుంది | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| రిఫ్రెష్ టోకెన్ తిరస్కరించబడితే, అదే స్కోప్‌లతో మళ్లీ ప్రామాణీకరణ జరుగుతుంది | `handles a declined refresh token by re-authorizing with the same scopes` |
| ఏ `offline_access` అభ్యర్థనను AS జాబితా చేయనప్పుడు పంపదు | `doesn't ask for offline_access when the AS doesn't list it` |
| రిఫ్రెష్ ఎప్పుడూ స్కోప్‌లను జోడించదు | `never lets a refresh add scopes` |
| SEP-2351 క్రమంలో పాత్ ఉన్న మెటాడేటా URLలు | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| క్రెడెన్షియల్స్ ఇష్యూయర్ ఆధారంగా కీ చేయబడతాయి | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCEతో వినియోగదారు ప్రతినిధి ద్వారా యాక్సెస్, `resource`మరియు అదనపు ధృవీకరణ | `user delegation steps up to notes:write and acts for Alice` |

మీరు `iss` పోలికను `checkAuthorizationResponse` నుండి
`src/client.ts`లో తీసివేస్తే, RFC 9207కు సంబంధించిన రెండు పరీక్షలు విఫలమవుతాయి.

## ఈ పోర్ట్‌లో మళ్లీ అమలు చేయనివి

Python ప్రయోగశాల వీటినీ కవర్ చేస్తుంది; ఈ పోర్ట్‌లో మాత్రం లేవు:

- ఫిక్చర్‌లకు వ్యతిరేకంగా MCP Python SDK ప్రామాణీకరణ ప్రొవైడర్‌లు
- సర్వర్ మారిన తర్వాత CIMD మరియు DCR నమోదు, అలాగే DCR `application_type`
- ID-JAG క్లెయిమ్ ఉల్లంఘనలు మరియు IdP గ్రూప్ విధానాల పట్టికలు
- అసమతుల్యమైన `Mcp-Method` లేదా `Mcp-Name` హెడర్‌లను పంపే పరీక్ష. వాటిని
  రిసోర్స్ సర్వర్ తనిఖీ చేస్తుంది, కానీ ఈ పోర్ట్‌లోని ఏ పరీక్షా అసమతుల్యతను పంపదు.
- ట్రాన్స్‌క్రిప్ట్ మరియు README స్థిరత్వ తనిఖీలు

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->