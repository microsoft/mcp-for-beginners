# चाचणी आणि डीबगिंग

हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

वापरा CPython **3.13.17**, **mcp 2.3.0**, आणि पर्यायी Inspector **2.18.0**.
ही [test directory](../../../../11-MCPServerHandsOnLabs/solution/tests) हा pseudocode नसून executable source आहे.
सेटअप वगळून 45–90 मिनिटे द्या. पूर्ण करा
[tool development](../06-Tools/README.md) आणि
[offline setup](../solution/README.md#run-without-external-services).
थेट डेटाबेस आणि provider तपासण्यांसाठी labs 04 मधील पर्यायी सेवा आवश्यक आहेत
आणि 07; त्यांशिवायही तुम्ही offline मार्ग पूर्ण करू शकता.

## अध्ययनाची उद्दिष्टे

- unit आणि integration चाचणी संच लागू करा.
- योग्य tool निवडा/डेटाबेस चाचणीच्या सीमा
- protocol, application, database आणि provider मधील त्रुटी डीबग करा.
- वास्तववादी भाराखाली कामगिरीची पडताळणी करा.
- कृतीयोग्य telemetry वापरून परिणामांचे निरीक्षण करा.
- CI मध्ये निर्धारक तपासण्या स्वयंचलित करा.

## offline चाचणी संच चालवा

येथून `solution`पासून, स्थापित केल्यानंतर `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| चाचणी फाइल | पुरावा | यावरून सिद्ध होत नाही |
| --- | --- | --- |
| `test_protocol.py` | वास्तविक अधिकृत client/server routing, सर्व tools, निर्धारक list क्रम, MRTR, validation, नाकारलेले stores, dependency त्रुटी | डेटाबेस धोरणाची अंमलबजावणी |
| `test_stdio.py` | वास्तविक JSON-RPC subprocess transport, discovery, `resultType`, version error, missing resource error, MRTR, protocol log notifications शिवाय stderr logging | HTTP authorization किंवा host interoperability |
| `test_database.py` | transaction-स्थानिक settings, parameter binding, rollback/release contract | PostgreSQL द्वारे RLS ची अंमलबजावणी |
| `test_embeddings.py` | injected transport असलेला वास्तविक HTTP client, deployment/body/audience contract, provider त्रुटी | प्रत्यक्ष Foundry विनंती |
| `test_documents.py` | सध्याची target statements, Python/SQL syntax, JSON shapes, source excerpts, स्थानिक links | Cloud/configuration च्या runtime वर्तनाची |
| `test_live_database.py` | कॉन्फिगर केल्यावर वास्तविक restricted-role RLS आणि pool reuse | Cloud HA किंवा production scale |

चाचणीतील बनावट घटक बाह्य repository/provider interfaces लागू करतात. app
मध्ये mock mode किंवा bypass flag नाही. wire harness चाचणीपुरता
composition root चालवतो, ज्यामध्ये तेच tool registration आणि वास्तविक SDK वापरले जातात.

## अनेक round-trip चे वर्तन तपासा

मॅन्युअल MRTR चाचणी मधल्या `InputRequiredResult`ची तपासणी करते,
method चा/schema आकार तपासते आणि पुन्हा प्रयत्न करते `ElicitResult`सह. ती एक
अनधिकृत store प्रतिसाद आणि decline/cancel परिणामही तपासते. JSON-RPC चाचणी
वास्तविक stdio pipe वर हाच प्रवाह पाहते.

चाचणी client सध्याचा mode वापरतो आणि स्पष्टपणे पाठवतो `server/discover`,
प्रतिसादाची पडताळणी करून तो स्वीकारतो आणि निवडलेली protocol आवृत्ती तपासतो.
regression चाचणी sample client चा entry point वास्तविक SDK routing मधून चालवते
आणि fixed mode च्या synthetic discovery cache असूनही discovery विनंती आवश्यक ठरवते.
ती legacy session सुरू करत नाही किंवा फक्त package
आवृत्तीवरून protocol समर्थनाचा अंदाज लावत नाही.
`input_required` हा मधला परिणाम आहे, यशस्वीरीत्या पूर्ण झालेला अहवाल नाही.

## वास्तविक PostgreSQL स्वतंत्रपणे तपासा

वर्णन केल्याप्रमाणे स्वतंत्र database तयार करून seed करा
[lab 04](../04-Database/README.md). सेट करा `TEST_DATABASE_URL` restricted
runtime login वर, आणि मग चालवा:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

चाचणी database तयार किंवा हटवत नाही. ती superuser किंवा
`BYPASSRLS` credentials यांना वैध पुरावा मानण्यास नकार देते. context reuse
तपासण्यासाठी ती one-connection pool वापरते, Seattle चे ज्ञात/आणि Redmond चे एकूण तपासते, context नसताना नकार तपासते
rollback घडवून आणते आणि निषिद्ध write करण्याचा प्रयत्न करते.

तो DSN उपलब्ध नसल्यास pytest थेट तपासणी वगळते. संचातील बाकी चाचण्यांवरून
PostgreSQL ने RLS लागू केले हे सिद्ध होत नाही. production credentials ऐवजी
तात्पुरता वापरता येणारा seed केलेला database वापरा.

## सीमेवरून डीबग करा

यापासून सुरुवात करा `test_protocol.py` व्यावसायिक वर्तनासाठी, आणि मग `test_stdio.py` यासाठी
serialization/framing. प्रत्यक्षातील त्रुटींसाठी, MCP host सुरू करण्यापूर्वी
restricted login वापरून database connectivity तपासा. provider configuration
मंजूर tools आणि sanitized logs वापरून स्वतंत्रपणे पडताळा.

यामध्ये breakpoints वापरा `operation`, repository transaction मध्ये आणि provider
adapter मध्ये. input values किंवा access tokens नव्हे, तर tool name, outcome आणि duration log करा.
stderr operator ला दिसत राहू द्या; diagnostic `print` calls कधीही
stdio server च्या stdout मध्ये जोडू नका.

server Python च्या `logging` module द्वारे stderr वर logs लिहितो. MCP protocol
logging 2026-07-28 मध्ये deprecated झाले आहे, त्यामुळे sample SDK चे
log-notification helper वापरत नाही. wire चाचणी तपासते की विनंतीत
हा `io.modelcontextprotocol/logLevel` metadata key दिला असतानाही कोणतेही
`notifications/message`नाही, operator log line stderr वर दिसते, आणि
stdout शुद्ध JSON-RPC राहतो. ती काढून टाकलेली persistent
log-level method वापरत नाही. app कोणताही deprecated SDK helper वापरत नाही हे सिद्ध करण्यासाठी
warnings ला errors मानून चाचणी संच चालवा:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## अर्थपूर्ण load चाचण्या तयार करा

Latency म्हणजे विनंतीला लागणारा वेळ. p95 latency हे असे मूल्य आहे, ज्याच्या बरोबरीचा किंवा त्यापेक्षा कमी
निरीक्षण केलेल्या विनंतीच्या latency पैकी 95% येतात. सतत एकत्रीकरणाचे (CI)
job बदलांवर आपोआप तपासण्या चालवते.

synthetic data आणि स्वतंत्र load identities वापरा. टप्प्याटप्प्याने concurrency वाढवा,
आणि query चा निश्चित/relevance corpus ठेवा. p50/p95/p99 latency, timeout
rate, pool wait, database CPU/I/O, provider throttling आणि वेगवेगळ्या stores मधील
योग्यता मोजा. cancellation, provider 429/5xx, cold caches आणि दुसरा store सक्रिय असताना एक संथ
query यांचा समावेश करा.

dataset चा आकार, pool bounds, index configuration, hardware/service tier,
request mix आणि निरीक्षण केलेला कालावधी नोंदवा. पटकन केलेली mocked tool loop ही routing
microbenchmark आहे; production throughput किंवा tenant isolation चा निष्कर्ष नाही.

## CI करार

CI ने CPython 3.13.17 वापरावे, स्थापित करावे `solution/requirements-test.txt`, आणि चालवावे
`python -m pytest -q` येथून `solution`. exit code शून्य नसल्यास job अयशस्वी करा.
मुलभूत तपासण्यांसाठी live credentials आवश्यक नाहीत. integration credentials
फक्त निवडून चालवल्या जाणाऱ्या संरक्षित job पुरते मर्यादित ठेवा; अविश्वसनीय code ला ती देऊ नका.

Container builds, cloud deployment आणि UI interaction या स्वतंत्र तपासण्या आहेत
हिरव्या unit test शी जोडलेल्या गृहितकांऐवजी.

## तपासा

चाचणीपुरत्या request मध्ये चुकीचा store आणि mock transport मध्ये चुकीचा provider
response घाला. प्रत्येक अपेक्षित boundary वर अपयशी ठरते याची खात्री करा.
त्यानंतर बदल काढून पुन्हा चालवा. वास्तविक वातावरणात प्रत्येक बाह्य dependency तपासण्यासाठी
कोणता पुरावा लागेल ते लिहून ठेवा.

तुमचे आकलन तपासा: पास होणे `test_database.py` mocked
transaction contract दाखवते; प्रत्यक्ष RLS enforcement नाही. धोरण स्वतः तपासण्यासाठी
कॉन्फिगर केलेली live database चाचणी आवश्यक आहे.

## तुम्ही काय शिकलात

चाचण्या फक्त त्यांनी तपासलेल्या boundaries वरील गुणधर्म सिद्ध करतात.
[मागील: semantic search](../07-Semantic-Search/README.md) |
[पुढील: VS Code integration](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->