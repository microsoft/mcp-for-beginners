# Java मा URL-मोड एलिसिटेसन क्लाइन्ट

> यो पाठको लक्ष्य [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यो `url_client.py`, यस पाठको क्लाइन्टको Java पोर्ट हो
[URL-मोड प्रयोगशाला](../../README.md#run-the-url-mode-lab)। यसले आधिकारिक
API (`io.modelcontextprotocol.modern`) को मात्र प्रयोग गर्छ
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
र Python सँग सञ्चार गर्छ `url_server.py`। यस प्रयोगशालाका लागि Java सर्भर छैन।

क्लाइन्टले सर्भरको नाम, पूरा URL र गन्तव्य होस्ट देखाउँछ, अनि
केही खोल्नुअघि सोध्छ। यसले URL मा आफैँ अनुरोध पठाउँदैन, र
मूल अनुरोध पुनः प्रयास गरेर मात्र नतिजा थाहा पाउँछ `tools/call`.

## पूर्वापेक्षाहरू

- Temurin JDK 25 (25.0.5.1+2 मा जाँच गरिएको) र Maven 3.9.x।
- चलाउन [Python समाधानको](../python/README.md) वातावरण, जसले चलाउँछ
  `url_server.py` र समानता जाँच।

## बिल्ड र परीक्षण

मा `solution/java`:

```powershell
mvn -B -ntp verify
```

अपेक्षा गर्नुहोस् `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` र
`BUILD SUCCESS`। बिल्डले लेख्छ `target/url-client.jar`.

## चलाउनुहोस्

STDIO मार्फत, क्लाइन्टले सुरु गर्छ `../python/url_server.py` सँग `python` बाट
आफ्नो `PATH`। Python वातावरण सक्रिय गर्नुहोस्, त्यसपछि `solution/java`:

```powershell
java -jar target/url-client.jar
```

थप्नुहोस् `--python <path>` अर्को इन्टरप्रिटर प्रयोग गर्न, `--no-browser` ब्राउजर खोल्नुको सट्टा URL देखाउन, वा
सहर परिवर्तन गर्न `--city` ।

टाइप गर्नुहोस् `open`। तपाईंको पूर्वनिर्धारित ब्राउजरमा पृष्ठ खुल्छ। यस रूपमा साइन इन गर्नुहोस् `local-process`,
जस्तै बनावटी कुञ्जी प्रविष्ट गर्नुहोस् `demo-key-12345`, र चयन गर्नुहोस् **जडान गर्नुहोस्**. फिर्ता जानुहोस्
टर्मिनलमा र Enter थिच्नुहोस्।

HTTP का लागि, सर्भर सुरु गर्नुहोस् `solution/python` वातावरण सक्रिय भएको अवस्थामा:

```powershell
python -W error url_server.py --http
```

त्यसपछि, अर्को टर्मिनलमा `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

क्लाइन्टले पठाउँछ `Bearer local-alice`, त्यसैले पृष्ठमा यस रूपमा साइन इन गर्नुहोस् `local-alice`.
यो चलाउँदा प्रयोग गरियो `--no-browser`, र ब्राउजरको
चरण पूरा हुनुअघि Enter एकपटक थिचियो। प्रत्येक पटक पोर्ट र लिंक ID फरक हुन्छन्:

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

सर्भर पुनः सुरु गर्नुहोस्, क्लाइन्ट फेरि चलाउनुहोस्, र टाइप गर्नुहोस् `decline` स्पष्ट
गैर-सफल नतिजा हेर्न:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python क्लाइन्टसँग समानता जाँच्नुहोस्

Python वातावरण सक्रिय भएपछि, `solution/java`मा, बिल्डपछि:

```powershell
python -W error parity_check.py
```

अपेक्षा गर्नुहोस् `Ran 6 tests` र `OK`। प्रत्येक परिदृश्य नयाँ `url_server.py`,
बाट सुरु हुन्छ, किनकि सर्भरले जडान गरिएको कुञ्जी सम्झिरहन्छ। स्क्रिप्टले व्यक्तिका
जवाफहरू टाइप गर्छ र ब्राउजरको भूमिका खेल्छ: यसले पृष्ठ लोड गर्छ, त्यसपछि
पृष्ठकै `Origin`सहित फाराम पठाउँछ। वास्तविक ब्राउजर खुल्दैन। परीक्षणहरूले यी कुरा प्रमाणित गर्छन्:

- `test_http_open_connect_and_retry`: पोर्ट र लिंक ID हटाएपछि
  Java र Python का ट्रान्सक्रिप्टहरू एकै हुन्छन्। दुवैले सहमति, सुरुको
  पुनः प्रयास, ब्राउजर चरण, अनि `complete:`.
- `test_http_decline`: अन्त्यमा आउने ट्रान्सक्रिप्टहरू एकै हुन्छन् `error: decline:`.
- `test_http_unrecognized_answer_cancels`: ट्रान्सक्रिप्टहरू एकै हुन्छन्; एउटा
  नचिनिएको जवाफले रद्द गर्छ र ब्राउजर कहिल्यै खोल्दैन।
- `test_stdio_open_connect_and_retry`: STDIO मार्फतका ट्रान्सक्रिप्टहरू एकै हुन्छन्,
  सहितको `local-process` साइन-इन।
- `test_unknown_result_type_is_invalid_not_complete`: प्रोक्सीले
  अन्तिम `resultType` लाई `mystery`मा बदल्छ, र Java क्लाइन्टले नतिजा
  देखाउनुको सट्टा असफल हुन्छ।
- `test_known_gap_absent_result_type_is_accepted_as_complete`: प्रोक्सीले
  अन्तिम `resultType`हटाउँछ, र Java क्लाइन्टले नतिजालाई पूरा भएको मान्छ।
  हेर्नुहोस् [Java SDK ले यहाँ के गर्छ र के गर्दैन](#what-the-java-sdk-does-and-doesnt-do-here).

भित्रका JUnit परीक्षणहरूले `UrlClientTest` नियन्त्रण अक्षर र मिल्दोजुल्दो देखिने अक्षरहरूको निरीक्षण,
सहमति, र लिंकलाई दुईपटक नखोल्ने कुरा जाँच्छन्।

## अभ्यासका चरण र प्रमाण

यी पाठको Java समानता अभ्यासका छ चरणहरू हुन्।

1. **घोषणा गर्नुहोस् `elicitation.url` प्रत्येक अनुरोधमा.** क्लाइन्टले केवल
   सहितको URL ह्यान्डलर दर्ता गर्छ `ToolSpec.urlElicitation`र SDK ले दर्ता भएका ह्यान्डलरहरूका आधारमा प्रत्येक अनुरोधका क्लाइन्ट क्षमता बनाउँछ।
   दर्ता गरिएका ह्यान्डलरहरूबाट अनुरोधका क्लाइन्ट क्षमताहरू बनाउँछ। `url_server.py`
   बिनाको अनुरोध अस्वीकार गर्छ `elicitation.url` सँग `-32021` लिंक बनाउनुअघि
   त्यसैले पहिलो कल र सुरुको पुनः प्रयास दुवैले यो प्रमाणित गर्छन्।
2. **सर्भर, पूरा URL र होस्ट देखाएर सोध्नुहोस्.** हेर्नुहोस्
   `UrlModeUser.consent`; ट्रान्सक्रिप्टहरू Python क्लाइन्टसँग मेल खान्छन्।
3. **पछि मात्र खोल्नुहोस् `open`.** केवल `open` कल गर्छ `java.awt.Desktop.browse` (वा
   URL लाई `--no-browser`)सहित देखाउँछ। क्लाइन्टसँग
   URL मा अनुरोध पठाउने कुनै कोडमार्ग छैन। `onlyOpenStartsTheBrowser` सहमतिको नियम जाँच्छ।
4. **मूल कल पुनः प्रयास गर्नुहोस्.** प्रत्येक `callOnce()` नयाँ ID सहित नयाँ JSON-RPC अनुरोध पठाउँछ
   । पुनः प्रयासमा उही आर्गुमेन्टहरू, ठ्याक्कै उही `requestState`,
   र `inputResponses.connect`हुन्छ। सर्भरले सिल गरिएको अवस्थालाई स्वीकार गर्छ, जसलाई उसले
   कलकर्ता र आर्गुमेन्टसँग बाँधेर पूरा गर्छ।
5. **अज्ञातलाई अस्वीकार गर्नुहोस् `resultType`.** SDK ले यो गर्छ, जसरी
   `test_unknown_result_type_is_invalid_not_complete` देखाउँछ। अनुपस्थित
   `resultType` ज्ञात कमी हो, जसको चर्चा अर्को खण्डमा छ।
6. **Python क्लाइन्टकै पङ्क्तिहरू देखाउनुहोस्.** चारवटा ट्रान्सक्रिप्ट परीक्षणहरूले
   सहितको पूरा आउटपुट `complete:` र `error: decline:` पङ्क्तिहरू तुलना गर्छन्।

## Java SDK ले यहाँ के गर्छ र के गर्दैन

- **गर्छ:** `ToolSpec.callOnce()` ले या त एउटा `CallToolResult` वा एउटा
  `InputRequiredResult`फिर्ता गर्छ, त्यसैले क्लाइन्टले चरणहरू आफैँ चलाउँछ र प्रत्येक
  `input_required` पङ्क्ति Python क्लाइन्टले जस्तै देखाउँछ। `call()` चरणहरू चलाउँछ
  तपाईंका लागि दर्ता गरिएको ह्यान्डलरमार्फत; हेर्नुहोस्
  [चरणहरू आफैँ चलाउने](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **गर्छ:** प्रत्येक अनुरोधले ह्यान्डलर भएको एलिसिटेसन मोड मात्र घोषणा गर्छ।
  यो क्लाइन्टले URL मोड मात्र घोषणा गर्छ। Python क्लाइन्टले फाराम
  र URL दुवै घोषणा गर्छ, किनकि यसको SDK ले एउटै कलब्याकका लागि दुवै विज्ञापन गर्छ।
- **गर्दैन:** अनुपस्थितलाई अस्वीकार `resultType`। 2026-07-28 देखि, नतिजामा
  समावेश हुन्छ `resultType`र क्लाइन्टले अनुपस्थित मानलाई `complete` मात्र मान्छ
  अघिल्ला संशोधनका सर्भरहरूका लागि। Java SDK 2.2.0 ले अनुपस्थित मानलाई
  `complete` सबै सर्भरका लागि रूपमा डिकोड गर्छ, र डिकोड गरिएका रेकर्डहरूले त्यो
  अनुपस्थित थियो कि थिएन भन्ने बताउँदैनन्, त्यसैले यो क्लाइन्टले जाँच थप्न सक्दैन। `url_client.py` यसलाई अस्वीकार गर्छ।
- **डिजाइनअनुसार फरक:** टर्मिनलमा इनपुट सकिनुलाई `cancel`.
  मानिन्छ। Python क्लाइन्ट `EOFError`.
- **डिजाइनअनुसार फरक:** क्लाइन्टले URL पार्स गर्न `java.net.URI`प्रयोग गर्छ, जुन
  Python को `urlsplit`भन्दा कडा छ। यसले पार्स गर्न `URI` नसकिने URL रद्द गर्छ।
  यसले कच्चा authority बाट होस्ट पढ्छ, त्यसैले गैर-ASCII होस्टमा पनि
  Punycode को चेतावनी देखिन्छ।
- **अप्रमाणित:** सहित वास्तविक ब्राउजर खोल्ने। स्वचालित `Desktop.browse`जाँचहरूले
  प्रयोग गर्छन् `--no-browser`त्यसैले ब्राउजर सुरु हुँदैन।
- **समेटिएको छैन:** Java URL-मोड सर्भर, फाराम मोड, Tasks र अन्य
  विस्तारहरू।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->