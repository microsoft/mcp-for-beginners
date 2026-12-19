# Java मधील URL-मोड elicitation क्लायंट

> हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ही Java आवृत्ती आहे `url_client.py`, त्या धड्यातील क्लायंटची
[URL-मोड प्रयोगशाळा](../../README.md#run-the-url-mode-lab). यात फक्त अधिक आधुनिक
API (`io.modelcontextprotocol.modern`) अधिकृत
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
वापरले आहे आणि हा Python शी संवाद साधतो `url_server.py`. या प्रयोगशाळेसाठी Java सर्व्हर नाही.

क्लायंट सर्व्हरचे नाव, पूर्ण URL आणि गंतव्य होस्ट दाखवतो, त्यानंतर
काहीही उघडण्यापूर्वी विचारतो. तो स्वतः URL वर कधीही विनंती पाठवत नाही आणि
मूळ विनंती पुन्हा करूनच परिणाम जाणून घेतो `tools/call`.

## पूर्वतयारी

- Temurin JDK 25 (25.0.5.1+2 सह तपासलेले) आणि Maven 3.9.x.
- ही [Python सोल्यूशनची](../python/README.md) परिसर आहे, जो चालवतो
  `url_server.py` आणि समतुल्यता तपासणी.

## बिल्ड आणि चाचणी

मध्ये `solution/java`:

```powershell
mvn -B -ntp verify
```

अपेक्षित `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` आणि
`BUILD SUCCESS`. बिल्ड लिहितो `target/url-client.jar`.

## चालवा

STDIO वर, क्लायंट सुरू होतो `../python/url_server.py` सह `python` पासून
तुमचे `PATH`. Python वातावरण सक्रिय करा, नंतर `solution/java`:

```powershell
java -jar target/url-client.jar
```

जोडा `--python <path>` दुसरा इंटरप्रिटर वापरण्यासाठी, `--no-browser` छापण्यासाठी
ब्राउझर उघडण्याऐवजी URL, किंवा `--city` शहर बदलण्यासाठी.

टाइप करा `open`. तुमचा डीफॉल्ट ब्राउझर पृष्ठ उघडतो. याप्रमाणे साइन इन करा `local-process`,
बनावट की प्रविष्ट करा, उदाहरणार्थ `demo-key-12345`, आणि निवडा **Connect**. परत जा
टर्मिनलमध्ये आणि Enter दाबा.

HTTP साठी, सर्व्हर सुरू करा `solution/python` त्याचे वातावरण सक्रिय असताना:

```powershell
python -W error url_server.py --http
```

त्यानंतर, दुसऱ्या टर्मिनलमध्ये `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

क्लायंट पाठवतो `Bearer local-alice`, म्हणून पृष्ठावर याप्रमाणे साइन इन करा `local-alice`.
या रनमध्ये वापरले `--no-browser`, आणि ब्राउझरची पायरी
पूर्ण होण्यापूर्वी Enter एकदा दाबले. प्रत्येक रनमध्ये पोर्ट आणि लिंक ID वेगवेगळे असतात:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

सर्व्हर पुन्हा सुरू करा, क्लायंट पुन्हा चालवा आणि टाइप करा `decline` स्पष्ट
यशस्वी नसलेला परिणाम पाहण्यासाठी:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python क्लायंटशी समतुल्यता तपासा

Python वातावरण सक्रिय असताना, `solution/java`मध्ये, बिल्डनंतर:

```powershell
python -W error parity_check.py
```

अपेक्षित `Ran 6 tests` आणि `OK`. प्रत्येक प्रसंगात नवीन सुरू होते `url_server.py`,
कारण सर्व्हरला जोडलेली की लक्षात राहते. स्क्रिप्ट व्यक्तीची उत्तरे टाइप करते
आणि ब्राउझरप्रमाणे वागते: ती पृष्ठ लोड करते, नंतर फॉर्म सबमिट करते
पृष्ठाच्या स्वतःच्या `Origin`सह. खरा ब्राउझर उघडत नाही. चाचण्या सिद्ध करतात:

- `test_http_open_connect_and_retry`: पोर्ट आणि लिंक ID लपवल्यावर
  Java आणि Python ट्रान्सक्रिप्ट एकसारखे असतात. दोन्ही संमती, सुरुवातीचा
  पुन्हा प्रयत्न, ब्राउझरची पायरी आणि त्यानंतर `complete:`.
- `test_http_decline`: एकसारखे ट्रान्सक्रिप्ट, ज्यांचा शेवट होतो `error: decline:`.
- `test_http_unrecognized_answer_cancels`: एकसारखे ट्रान्सक्रिप्ट; एक
  अनोळखी उत्तर व्यवहार रद्द करते आणि ब्राउझर कधीही उघडत नाही.
- `test_stdio_open_connect_and_retry`: STDIO वरील एकसारखे ट्रान्सक्रिप्ट, ज्यात
  आहे `local-process` साइन-इन.
- `test_unknown_result_type_is_invalid_not_complete`: प्रॉक्सी अंतिम
  बदलते `resultType` मध्ये `mystery`, आणि Java क्लायंट परिणाम
  छापण्याऐवजी अयशस्वी होतो.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: प्रॉक्सी अंतिम
  काढून टाकते `resultType`, आणि Java क्लायंट परिणाम पूर्ण झाल्याचे स्वीकारतो.
  पाहा [Java SDK येथे काय करतो आणि काय करत नाही](#what-the-java-sdk-does-and-doesnt-do-here).

मधील JUnit चाचण्या `UrlClientTest` कंट्रोल आणि सारख्या दिसणाऱ्या अक्षरांची तपासणी, संमती आणि लिंक दोनदा न उघडणे यांचा समावेश करतात.
कंट्रोल आणि सारख्या दिसणाऱ्या अक्षरांची तपासणी, संमती आणि लिंक दोनदा न उघडणे यांचा समावेश करतात.

## सरावाच्या पायऱ्या आणि पुरावे

या धड्यातील Java समतुल्यता सरावाच्या सहा पायऱ्या आहेत.

1. **नोंदवा `elicitation.url` प्रत्येक विनंतीवर.** क्लायंट फक्त
   URL हँडलर नोंदवतो `ToolSpec.urlElicitation`, आणि SDK प्रत्येक
   विनंतीची क्लायंट क्षमता नोंदवलेल्या हँडलरवरून तयार करतो. `url_server.py`
   शिवाय आलेली विनंती नाकारतो `elicitation.url` यासह `-32021` तयार करण्यापूर्वी
   लिंक, त्यामुळे पहिली कॉल आणि सुरुवातीचा पुन्हा प्रयत्न दोन्ही हे सिद्ध करतात.
2. **सर्व्हर, पूर्ण URL आणि होस्ट दाखवा, मग विचारा.** पाहा
   `UrlModeUser.consent`; ट्रान्सक्रिप्ट Python क्लायंटच्या ट्रान्सक्रिप्टशी जुळतात.
3. **यानंतरच उघडा `open`.** फक्त `open` कॉल करतो `java.awt.Desktop.browse` (किंवा
   URL छापतो `--no-browser`). क्लायंटमध्ये URL वर
   विनंती पाठवणारा कोणताही कोडमार्ग नाही. `onlyOpenStartsTheBrowser` संमतीचा नियम तपासतो.
4. **मूळ कॉलचा पुन्हा प्रयत्न करा.** प्रत्येक `callOnce()` नवीन ID सह नवीन JSON-RPC विनंती पाठवतो
   आणि पुन्हा प्रयत्नात तेच आर्ग्युमेंट्स, तंतोतंत `requestState`,
   आणि `inputResponses.connect`असतात. सर्व्हर सीलबंद स्थिती स्वीकारतो, जी तो
   कॉलर आणि आर्ग्युमेंट्सशी बांधतो आणि विनंती पूर्ण करतो.
5. **अनोळखी `resultType`.** SDK हे करतो, जसे
   `test_unknown_result_type_is_invalid_not_complete` दाखवते. अनुपस्थित
   `resultType` ही ज्ञात त्रुटी आहे, तिचे वर्णन पुढे आहे.
6. **Python क्लायंटसारख्याच ओळी छापा.** चार ट्रान्सक्रिप्ट चाचण्या
   पूर्ण आउटपुटची तुलना करतात, ज्यात `complete:` आणि `error: decline:` ओळींचाही समावेश आहे.

## Java SDK येथे काय करतो आणि काय करत नाही

- **करतो:** `ToolSpec.callOnce()` यापैकी एक परत करतो `CallToolResult` किंवा एक
  `InputRequiredResult`, म्हणून क्लायंट स्वतः फेऱ्या चालवतो आणि प्रत्येक
  `input_required` ओळ Python क्लायंटप्रमाणे छापतो. `call()` नोंदवलेल्या हँडलरमार्फत तुमच्यासाठी फेऱ्या चालवतो
  पाहा
  [फेऱ्या स्वतः चालवणे](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **करतो:** प्रत्येक विनंतीत फक्त अशाच elicitation modes जाहीर होतात ज्यांसाठी
  हँडलर आहे. हा क्लायंट फक्त URL मोड जाहीर करतो. Python क्लायंट फॉर्म
  आणि URL दोन्ही जाहीर करतो, कारण त्याचे SDK एका कॉलबॅकसाठी दोन्ही उपलब्ध करून देते.
- **करत नाही:** अनुपस्थित `resultType`नाकारत नाही. 2026-07-28 पासून, परिणामात
  समाविष्ट असते `resultType`, आणि क्लायंट अनुपस्थित मूल्याला `complete` फक्त
  यापूर्वीच्या आवृत्त्यांवरील सर्व्हरसाठी मानतो. Java SDK 2.2.0 अनुपस्थित मूल्याला प्रत्येक सर्व्हरसाठी
  `complete` म्हणून डीकोड करतो, आणि डीकोड केलेल्या रेकॉर्डमध्ये ते
  अनुपस्थित होते की नाही हे नमूद नसते, त्यामुळे हा क्लायंट ही तपासणी जोडू शकत नाही. `url_client.py` त्याला नाकारतो.
- **रचनेनुसार वेगळे:** टर्मिनलवरील इनपुट संपल्यास ते `cancel`.
  Python क्लायंट थांबतो `EOFError`.
- **रचनेनुसार वेगळे:** क्लायंट URL चे विश्लेषण करतो `java.net.URI`, जे
  Python च्या तुलनेत अधिक कडक आहे `urlsplit`. विश्लेषित `URI` करता न येणारा URL तो रद्द करतो.
  तो रॉ अथॉरिटीमधून होस्ट वाचतो, त्यामुळे नॉन-ASCII होस्टसाठीही
  Punycode ची सूचना मिळते.
- **अप्रमाणित:** यासह खरा ब्राउझर उघडणे `Desktop.browse`. स्वयंचलित
  तपासण्यांमध्ये वापरतात `--no-browser`, त्यामुळे ब्राउझर सुरू होत नाही.
- **व्याप्तीबाहेर:** Java URL-मोड सर्व्हर, फॉर्म मोड, Tasks आणि इतर
  एक्स्टेंशन्स.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->