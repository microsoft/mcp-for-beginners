# ఎంటర్‌ప్రైజ్ ప్రామాణీకరణ ప్రయోగశాల: TypeScript పరిష్కారం

> ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ పోర్ట్ ప్రయోగశాల యొక్క ప్రధాన ఒప్పందాన్ని ఒకే ప్రాసెస్‌లో అమలు చేస్తుంది; ఇందులో అదే స్థానిక ఇష్యూయర్లు,
ఆడియెన్స్‌లు మరియు క్లయింట్ IDలు ఉన్నాయి [Python పరిష్కారం](../python/README.md). దీనికి
MCP SDK అవసరం లేదు, ఎందుకంటే ఇది MCP ట్రాన్స్‌పోర్ట్‌ను కాకుండా టోకెన్ జారీ మరియు తనిఖీలను కవర్ చేస్తుంది. ప్రతి రన్
తన సంతకం కీలను రూపొందిస్తుంది, కాబట్టి రిపాజిటరీలో
కీలు ఉండవు.

## ముందస్తు అవసరాలు

- Node.js 26.14.0
- క్లౌడ్ వనరులు, ఖాతాలు లేదా నెట్‌వర్క్ యాక్సెస్ అవసరం లేదు

## దీన్ని అమలు చేయండి

ఈ ఫోల్డర్‌ నుంచి, ఈ ఆదేశాన్ని అమలు చేయండి:

```powershell
npm ci
npm run build
npm test
```

ఇలా కనిపిస్తుంది `tests 13`, `pass 13`, మరియు `fail 0`. ప్రతి సన్నివేశానికి సంబంధించిన
టోకెన్-రహిత సారాంశాన్ని ముద్రించడానికి, అమలు చేయండి `npm start`.

## పరీక్షలు ఏమి నిరూపిస్తాయి

ప్రతి పరీక్ష చివరలో ఆడిట్ ఉంటుంది; అది, `src/audit.ts`లో ప్రతి టోకెన్‌ను
జారీ చేసినా లేదా అంగీకరించినా ధృవీకరిస్తుంది; ఏదైనా ప్రవాహం యాక్సెస్‌ను విస్తరించినట్లయితే లోపం విసురుతుంది. ఆగాల్సిన ప్రవాహం
టోకెన్ ప్రతిస్పందనను లేదా సాధన ఫలితాన్ని కూడా ఇవ్వదు.

| ప్రమాణం | పరీక్ష |
| --- | --- |
| ID-JAG మార్పిడిలో మూడు వేర్వేరు ఆడియెన్స్‌లు ఉంటాయి, మరియు MCP సర్వర్ ID-JAG‌ను తిరస్కరిస్తుంది | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| క్లయింట్ credentials టోకెన్‌లో వినియోగదారు subject ఉండదు; అది వినియోగదారుకు delegated సాధనాన్ని పిలవలేడు | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| తప్పు ఆడియెన్స్ ఉన్న టోకెన్ తిరస్కరించబడుతుంది; సరైన ఆడియెన్స్ ఉన్న నియంత్రణ టోకెన్‌తో | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA ప్రకటించబడనప్పుడు వినియోగదారు delegation‌కు fallback | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA తప్పనిసరి అయినప్పుడు లేదా fallback లేనప్పుడు స్పష్టమైన వైఫల్యం | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` mismatch ఉంటే, ఏ టోకెన్ అభ్యర్థనకూ ముందు క్లయింట్ ఆగిపోతుంది | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| తిరస్కరించబడిన refresh token వల్ల అదే scopes‌తో మళ్లీ authorization జరుగుతుంది | `handles a declined refresh token by re-authorizing with the same scopes` |
| AS దాన్ని జాబితా చేయనప్పుడు ఆ `offline_access` కోసం అభ్యర్థన ఉండదు | `doesn't ask for offline_access when the AS doesn't list it` |
| refresh ఎప్పుడూ scopes‌ను జోడించదు | `never lets a refresh add scopes` |
| SEP-2351 క్రమంలో path కలిగిన metadata URLs | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| credentials ఇష్యూయర్ ఆధారంగా కీలుగా గుర్తించబడతాయి | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCEతో వినియోగదారు delegation, `resource`, అలాగే step-up | `user delegation steps up to notes:write and acts for Alice` |

మీరు `iss` తులనను `checkAuthorizationResponse` నుండి
`src/client.ts`, రెండు RFC 9207 పరీక్షలు విఫలమవుతాయి.

## ఈ పోర్ట్‌లో మళ్లీ చేయనివి

Python ప్రయోగశాల వీటినీ కవర్ చేస్తుంది, కానీ ఈ పోర్ట్‌లో ఇవి లేవు:

- fixtures‌కు వ్యతిరేకంగా MCP Python SDK auth providers
- సర్వర్ మారిన తర్వాత CIMD మరియు DCR నమోదు, అలాగే DCR `application_type`
- ID-JAG claim ఉల్లంఘనలు మరియు IdP group policy పట్టికలు
- సరిపోలని `Mcp-Method` లేదా `Mcp-Name` headers‌ను పంపే పరీక్ష.
  రిసోర్స్ సర్వర్ వాటిని తనిఖీ చేస్తుంది, కానీ ఈ పోర్ట్‌లోని ఏ పరీక్షా mismatch‌ను పంపదు.
- transcript మరియు README స్థిరత్వ తనిఖీలు

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->