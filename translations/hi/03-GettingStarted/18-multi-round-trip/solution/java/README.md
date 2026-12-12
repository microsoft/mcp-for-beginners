# Java में URL-मोड एलिसिटेशन क्लाइंट

> यह पाठ लक्षित है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह Java पोर्ट है `url_client.py`, उस क्लाइंट का जो पाठ के
[URL-मोड लैब](../../README.md#run-the-url-mode-lab)से है। यह केवल आधिकारिक
API (`io.modelcontextprotocol.modern`) का उपयोग करता है
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
और Python से बात करता है `url_server.py`। इस लैब के लिए कोई Java सर्वर नहीं है।

क्लाइंट सर्वर का नाम, पूरा URL और गंतव्य होस्ट दिखाता है, फिर
कुछ भी खोलने से पहले पूछता है। यह स्वयं URL पर कभी अनुरोध नहीं भेजता, और
नतीजे का पता केवल मूल अनुरोध को फिर से भेजकर लगाता है `tools/call`.

## पूर्वापेक्षाएँ

- Temurin JDK 25 (25.0.5.1+2 के साथ जाँचा गया) और Maven 3.9.x।
- Python [समाधान](../python/README.md) वातावरण, जो चलाता है
  `url_server.py` और समानता जाँच।

## बिल्ड और परीक्षण

में `solution/java`:

```powershell
mvn -B -ntp verify
```

उम्मीद करें `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` और
`BUILD SUCCESS`। बिल्ड लिखता है `target/url-client.jar`.

## चलाएँ

STDIO पर, क्लाइंट शुरू करता है `../python/url_server.py` के साथ `python` से
अपने `PATH`। Python वातावरण सक्रिय करें, फिर `solution/java`:

```powershell
java -jar target/url-client.jar
```

जोड़ें `--python <path>` किसी दूसरे इंटरप्रेटर का उपयोग करने के लिए, `--no-browser` दिखाने के लिए
ब्राउज़र खोलने के बजाय URL, या `--city` शहर बदलने के लिए।

टाइप करें `open`। आपका डिफ़ॉल्ट ब्राउज़र पृष्ठ खोलता है। इस रूप में साइन इन करें `local-process`,
ऐसी कोई मनगढ़ंत कुंजी दर्ज करें, जैसे `demo-key-12345`, और चुनें **कनेक्ट करें**. वापस जाएँ
टर्मिनल पर और Enter दबाएँ।

HTTP के लिए, सर्वर शुरू करें `solution/python` सक्रिय वातावरण के साथ:

```powershell
python -W error url_server.py --http
```

फिर, दूसरे टर्मिनल में `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

क्लाइंट भेजता है `Bearer local-alice`, इसलिए पृष्ठ पर इस रूप में साइन इन करें `local-alice`.
इस बार इस्तेमाल किया गया `--no-browser`, और ब्राउज़र
चरण पूरा होने से पहले Enter एक बार दबाया गया था। हर बार पोर्ट और लिंक ID अलग होते हैं:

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

सर्वर फिर शुरू करें, क्लाइंट दोबारा चलाएँ और टाइप करें `decline` स्पष्ट
गैर-सफलता देखने के लिए:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python क्लाइंट के साथ समानता की पुष्टि करें

Python वातावरण सक्रिय होने पर, `solution/java`में, बिल्ड के बाद:

```powershell
python -W error parity_check.py
```

उम्मीद करें `Ran 6 tests` और `OK`। हर परिदृश्य एक नया `url_server.py`,
शुरू करता है, क्योंकि सर्वर जुड़े हुए कुंजी को याद रखता है। स्क्रिप्ट व्यक्ति के
उत्तर टाइप करती है और ब्राउज़र की तरह काम करती है: यह पृष्ठ लोड करती है, फिर फ़ॉर्म को
पृष्ठ के अपने `Origin`के साथ सबमिट करती है। कोई असली ब्राउज़र नहीं खुलता। परीक्षण ये साबित करते हैं:

- `test_http_open_connect_and_retry`: पोर्ट और लिंक ID छिपा देने पर
  Java और Python के ट्रांसक्रिप्ट एक जैसे होते हैं। दोनों में सहमति, समय से पहले किया गया
  पुनः प्रयास, ब्राउज़र चरण और फिर `complete:`.
- `test_http_decline`: ऐसे समान ट्रांसक्रिप्ट जिनका अंत `error: decline:`.
- `test_http_unrecognized_answer_cancels`से होता है: समान ट्रांसक्रिप्ट; एक
  अज्ञात उत्तर रद्द कर देता है और ब्राउज़र कभी नहीं खोलता।
- `test_stdio_open_connect_and_retry`: STDIO पर समान ट्रांसक्रिप्ट, जिनमें
  साइन-इन `local-process` होता है।
- `test_unknown_result_type_is_invalid_not_complete`: एक प्रॉक्सी
  अंतिम `resultType` को बदलकर `mystery`कर देता है, और Java क्लाइंट परिणाम
  प्रिंट करने के बजाय विफल हो जाता है।
- `test_known_gap_absent_result_type_is_accepted_as_complete`: एक प्रॉक्सी
  अंतिम `resultType`को हटा देता है, और Java क्लाइंट परिणाम को पूरा मान लेता है।
  देखें [यहाँ Java SDK क्या करता है और क्या नहीं](#what-the-java-sdk-does-and-doesnt-do-here).

में मौजूद JUnit परीक्षण `UrlClientTest` URL निरीक्षण, नियंत्रण
और मिलते-जुलते अक्षरों से बचाव, सहमति और एक ही लिंक को दो बार न खोलने की जाँच करते हैं।

## अभ्यास के चरण और साक्ष्य

ये पाठ के Java समानता अभ्यास के छह चरण हैं।

1. **घोषित करें `elicitation.url` हर अनुरोध पर.** क्लाइंट केवल
   एक URL हैंडलर `ToolSpec.urlElicitation`के साथ पंजीकृत करता है, और SDK प्रत्येक
   अनुरोध की क्लाइंट क्षमताएँ पंजीकृत हैंडलर से बनाता है। `url_server.py`
   बिना `elicitation.url` के अनुरोध को अस्वीकार करता है `-32021` के साथ
   लिंक बनाने से पहले, इसलिए पहली कॉल और समय से पहले किया गया पुनः प्रयास—दोनों इसे साबित करते हैं।
2. **सर्वर, पूरा URL और होस्ट दिखाएँ, फिर पूछें.** देखें
   `UrlModeUser.consent`; ट्रांसक्रिप्ट Python क्लाइंट के ट्रांसक्रिप्ट से मेल खाते हैं।
3. **इसके बाद ही खोलें `open`.** केवल `open` कॉल करता है `java.awt.Desktop.browse` (या
   URL को `--no-browser`)के साथ प्रिंट करता है। क्लाइंट में ऐसा कोई कोड-पथ नहीं है जो
   URL पर अनुरोध भेजे। `onlyOpenStartsTheBrowser` सहमति के नियम की जाँच करता है।
4. **मूल कॉल फिर से करें.** हर `callOnce()` एक नई JSON-RPC अनुरोध भेजता है
   जिसकी ID नई होती है। पुनः प्रयास में वही तर्क, हूबहू `requestState`,
   और `inputResponses.connect`रहते हैं। सर्वर सीलबंद स्थिति स्वीकार करता है, जिसे वह
   कॉल करने वाले और तर्कों से बाँधता है, और अनुरोध पूरा करता है।
5. **अज्ञात को अस्वीकार करें `resultType`.** SDK यह करता है, जैसा कि
   `test_unknown_result_type_is_invalid_not_complete` दिखाता है। अनुपस्थित
   `resultType` एक ज्ञात कमी है, जिसका वर्णन आगे है।
6. **Python क्लाइंट जैसी ही पंक्तियाँ प्रिंट करें.** चार ट्रांसक्रिप्ट परीक्षण
   पूरे आउटपुट की तुलना करते हैं, जिसमें `complete:` और `error: decline:` पंक्तियाँ भी शामिल हैं।

## यहाँ Java SDK क्या करता है और क्या नहीं

- **करता है:** `ToolSpec.callOnce()` या तो एक `CallToolResult` या एक
  `InputRequiredResult`लौटाता है, इसलिए क्लाइंट स्वयं राउंड चलाता है और हर
  `input_required` पंक्ति प्रिंट करता है, Python क्लाइंट की तरह। `call()` राउंड चलाता
  हैंडलर के ज़रिए आपके लिए; देखें
  [राउंड खुद चलाना](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **करता है:** हर अनुरोध में केवल उन्हीं एलिसिटेशन मोड की घोषणा करता है जिनके लिए
  हैंडलर है। यह क्लाइंट केवल URL मोड घोषित करता है। Python क्लाइंट फ़ॉर्म
  और URL—दोनों घोषित करता है, क्योंकि उसका SDK एक कॉलबैक के लिए दोनों का विज्ञापन करता है।
- **नहीं करता:** अनुपस्थित को अस्वीकार `resultType`करना। 2026-07-28 से, एक परिणाम
  शामिल करता है `resultType`, और क्लाइंट अनुपस्थित मान को केवल `complete` मानता है
  पुराने संशोधनों वाले सर्वरों के लिए। Java SDK 2.2.0 अनुपस्थित मान को हर सर्वर के लिए
  `complete` के रूप में डिकोड करता है, और डिकोड किए गए रिकॉर्ड यह नहीं बताते कि मान
  अनुपस्थित था या नहीं, इसलिए यह क्लाइंट यह जाँच नहीं जोड़ सकता। `url_client.py` इसे अस्वीकार करता है।
- **डिज़ाइन के अनुसार अलग:** टर्मिनल पर इनपुट का समाप्त होना `cancel`.
  माना जाता है। Python क्लाइंट `EOFError`.
- **डिज़ाइन के अनुसार अलग:** क्लाइंट URL को `java.net.URI`से पार्स करता है, जो
  Python के `urlsplit`से अधिक सख्त है। यह ऐसे URL को रद्द करता है जिसे `URI` पार्स नहीं किया जा सकता।
  यह होस्ट को रॉ अथॉरिटी से पढ़ता है, इसलिए गैर-ASCII होस्ट पर भी
  Punycode की चेतावनी मिलती है।
- **असत्यापित:** के साथ असली ब्राउज़र खोलना। स्वचालित `Desktop.browse`जाँचें
  का उपयोग करती हैं `--no-browser`, इसलिए कोई ब्राउज़र शुरू नहीं होता।
- **दायरे में शामिल नहीं:** Java URL-मोड सर्वर, फ़ॉर्म मोड, Tasks और अन्य
  एक्सटेंशन।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->