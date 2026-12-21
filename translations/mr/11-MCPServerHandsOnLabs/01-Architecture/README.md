# मूलभूत आर्किटेक्चर संकल्पना

हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython वापरा **3.13.17**, **mcp 2.3.0**, आणि पर्यायी Inspector **2.18.0**.
हा सामायिक अॅपसाठीचा [आर्किटेक्चरचा धडा आहे](../solution/README.md),
हा दुसरा स्वतंत्र सर्व्हर नाही.
सेटअप आणि डाउनलोडचा वेळ वगळून ४५–९० मिनिटे द्या. आधी
[प्रस्तावना](../00-Introduction/README.md) वाचा; ऑफलाइन सरावासाठी
हे देखील आवश्यक आहे [उपायाचा सेटअप](../solution/README.md#run-without-external-services).

## अध्ययनाची उद्दिष्टे

- प्रोटोकॉल, व्यवसाय, डेटा आणि पायाभूत सुविधांच्या स्तरांचे विश्लेषण करा.
- प्रत्येक घटकाची जबाबदारी स्पष्ट करा.
- बहु-भाडेकरू रिलेशनल स्कीमा तयार करा.
- पूलिंग आणि संसाधनांचे आयुष्यचक्र व्यवस्थापन अंमलात आणा.
- त्रुटी हाताळणी आणि लॉगिंगचे नमुने वापरा.
- आर्किटेक्चरमधील तडजोडींचे मूल्यमापन करा.

## अवलंबित्व आलेखाचे अनुसरण करा

| फाइल | जबाबदारी | कशासाठी वाचावे |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, tools, principal तपासण्या, MRTR | विनंतीच्या सीमा |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | सेटिंग्ज, repository आणि embedder प्रोटोकॉल, वास्तविक adapters | संसाधनांचे आयुष्यचक्र आणि SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | रिटेल टेबल्स, कीज, RLS आणि इंडेक्सेस | डेटाची अखंडता |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | अधिकृत client, स्पष्ट discovery आणि calls | होस्ट-साइड प्रोटोकॉल प्रवाह |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | फक्त ऑपरेटरसाठीचे embedding ingestion | वाचन आणि लेखन अधिकार वेगळे ठेवणे |

`create_server(repository, embedder, principal)` अधिकृत SDK सोबत
इंजेक्ट केलेल्या बाह्य अवलंबित्वांची रचना करते. Production मध्ये वास्तविक adapters तयार केले जातात
`dependencies`; tests मध्ये test package मधील बनावट घटक तयार केले जातात. Production मध्ये असे कोणतेही
पर्यावरण चल नाही जे सुरक्षा बंद करते किंवा डेटाबेसऐवजी बनावट डेटा वापरते.

Production lifespan एकदाच pool आणि HTTP client उघडतो आणि
बंद करताना ते बंद करतो. प्रत्येक डेटाबेस ऑपरेशन स्वतःचे connection आणि transaction मिळवते.
तपासून घेतलेले connection, store निवड किंवा bearer token
प्रक्रिया-व्यापी “सध्याचा वापरकर्ता” ऑब्जेक्टमध्ये कधीही ठेवू नका.

## वाहतूक आयुष्यचक्र आणि अधिकार वेगळे ठेवा

MCP 2026-07-28 च्या विनंत्या स्वयंपूर्ण असतात. HTTP connection किंवा stdio
pipe पुन्हा वापरल्याने नवीन ऑपरेशनचे प्रमाणीकरण होत नाही. स्थानिक प्रक्रियेचा principal
विश्वसनीय ऑपरेटरद्वारे निश्चित केला जातो; प्रत्येक tool call मध्ये त्याचे store आणि
query parameters दिलेले असतात.

दूरस्थ बहु-वापरकर्ता वापरासाठी, प्रत्येक HTTP विनंतीवर प्रमाणित केलेल्या token मधून
**principal मिळवा**, आणि त्याच service
सीमेमध्ये त्या विनंतीच्या व्याप्तीतील principal वापरा. तो `ALLOWED_STORES` client च्या नियंत्रणाखाली ठेवू नका किंवा ओळख म्हणून forwarded header वापरू नका
जोपर्यंत संरक्षित, प्रमाणित gateway करार अस्तित्वात नाही.

या मर्यादित queries साठी कॉल्सदरम्यान सामायिक application handle ची गरज नाही. तुम्ही
pagination किंवा report job जोडल्यास, handle स्पष्ट, अपारदर्शक, अल्पकालीन,
रद्द करता येण्याजोगा आणि प्रमाणित caller, tenant, operation व
सामान्यीकृत arguments यांच्याशी बांधलेला ठेवा. प्रत्येक lookup वेळी पुन्हा अधिकार तपासा. Handle हे bearer
credential नाही किंवा store बदलण्याची परवानगी नाही.

## डेटाबेस स्तराची रचना करा

प्रत्येक tenant-मालकीच्या टेबलमध्ये `store_id`. संयुक्त foreign keys मुळे प्रतिबंध होतो की
एका store मधील line item दुसऱ्या store मधील product किंवा sale कडे निर्देश करेल.
Queries मध्ये स्पष्ट store predicate समाविष्ट करा **आणि** अतिरिक्त संरक्षण म्हणून RLS वापरा.

`PostgresRepository.connection` उघडतो `transaction(readonly=True)` आणि कॉल करतो
`set_config('app.store_id', $1, true)`. अंतिम `true` context ला
transaction-पुरते मर्यादित करते. Commit, rollback आणि cancellation या सर्वांनंतर
पुढील caller चे store जोडलेले न ठेवता connection मुक्त झाला पाहिजे.

Runtime role हा table owner, superuser किंवा `BYPASSRLS` role नाही. त्याला फक्त
SELECT privileges आहेत. Pool एकावेळी जास्तीत जास्त पाच concurrent connections ठेवतो आणि
दहा सेकंदांची command/statement timeout लागू करतो. या नमुना मर्यादा आहेत,
सर्वांसाठी लागू होणारा आकार ठरवण्याचा सल्ला नाही.

## उपयुक्त त्रुटी आणि टेलिमेट्री निवडा

अपेक्षित इनपुट, प्राधिकरण आणि अवलंबित्वातील अपयशांमुळे tool errors निर्माण होतात,
रिकामे यशस्वी अहवाल नाहीत. डेटाबेस/provider चे तपशील फक्त ऑपरेटरच्या
निदानासाठी स्वच्छ केलेल्या failure types म्हणूनच राहतात. Tool names आणि लागलेला वेळ ही
सुरक्षित परिचालन लेबले आहेत; मूळ prompts, SQL values, tokens आणि ग्राहकांच्या rows
नाहीत.

Report tool Python च्या
`logging` module द्वारे स्वच्छ केलेली row count stderr वर लिहिते. ते MCP log notifications पाठवत नाही: protocol logging
(`logging/setLevel`, `notifications/message`) 2026-07-28 मध्ये कालबाह्य झाले आहे, त्यामुळे
नमुना SDK च्या कालबाह्य log helper वर अवलंबून नाही. एखादी विनंती
ही `io.modelcontextprotocol/logLevel` metadata key पुरवली तरी तिला कोणतीही
protocol log notification मिळत नाही. ऑपरेटरचे logs stderr वर राहतात, त्यामुळे stdout मध्ये MCP
JSON-RPC अबाधित राहते.

## सराव

चालवा [ऑफलाइन चाचणी-संच](../solution/README.md#run-without-external-services).
एक यशस्वी report आणि एक डेटाबेस अपयश यांचा source आणि
tests मधून मागोवा घ्या. त्यानंतर repository interface न बदलता दूरस्थ, token-प्रमाणित
principal साठी स्वतःची layer boundary रेखाटा.

सामायिक-schema RLS रचनेची प्रत्येक tenant साठी स्वतंत्र डेटाबेसशी तुलना करा. चर्चा करा
connection संख्या, migrations, backup recovery, ऑपरेटरच्या चुका आणि स्फोटक
परिघाबद्दल. मोजमापांशिवाय index scans सक्तीचे करणे किंवा pool वाढवणे
कामगिरी आणखी खराब का करू शकते, ते स्पष्ट करा.

तुमचे उत्तर तपासा: transaction-पुरती store setting transaction संपल्यावर संपते,
तर pool तो connection पुन्हा वापरू शकतो. प्रत्येक tenant साठी स्वतंत्र डेटाबेसमुळे
वेगळी isolation boundary मिळते, पण provisioning आणि migration चे काम वाढते.

## तुम्ही काय शिकलात

पायाभूत सुविधा सामायिक करा; वापरकर्त्याचा अधिकार गृहीत धरू नका.
[मागील: प्रस्तावना](../00-Introduction/README.md) |
[पुढील: सुरक्षा आणि बहु-भाडेकरू व्यवस्था](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->