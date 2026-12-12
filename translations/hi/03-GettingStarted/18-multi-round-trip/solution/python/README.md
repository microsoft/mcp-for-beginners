# Python में बहु-राउंड-ट्रिप इनपुट

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

लौटाना सीखें `input_required`, स्थिति सुरक्षित रखें, उपयोगकर्ता का निर्णय लें, और
सटीक स्थिति प्रतिध्वनि के साथ फिर से प्रयास करें। पाठ पढ़ें
[पाठ की पहचान और रीप्ले की सीमाएँ](../../README.md#protect-continuation-state).

## पूर्वापेक्षाएँ और सेटअप

Python 3.13.17 का उपयोग करें। इस डायरेक्टरी में:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS पर/Linux पर, सक्रिय करें `source .venv/bin/activate` इसके बजाय।
निर्धारित संस्करण MCP SDK 2.3.0, Uvicorn 0.54.0, और httpx2 2.17.0 हैं।
SDK का न्यूनतम समर्थित संस्करण 2.0.0 है; यह उदाहरण रिपॉज़िटरी के नए लक्ष्य संस्करण का उपयोग करता है।

## चलाएँ

```powershell
python -W error client.py
```

अपेक्षा करें `input_required: original request has ended`। टाइप करें `brief` जब
संकेत मिले, फिर अपेक्षा करें `complete: brief note about MCP`। इसे दोहराएँ `decline`
या `cancel`; कोई नोट अपेक्षित नहीं है। क्लाइंट सहमति अपने-आप कभी नहीं देता।

HTTP के लिए, इस सर्वर को चालू रखें:

```powershell
python -W error server.py --http
```

उसी परिवेश वाले दूसरे टर्मिनल में:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

इंटरैक्शन वही है। सर्वर रोकने के लिए Ctrl+C दबाएँ।

## URL-मोड लैब चलाएँ

`url_server.py` उपलब्ध कराता है `demo_forecast`, जो एक मनगढ़ंत API key एक
अपने ही लूपबैक पेज पर एकत्र करता है। `url_client.py` सटीक URL दिखाता है और पूछता है, इससे पहले कि वह
ब्राउज़र खोले; URL को स्वयं कभी फ़ेच नहीं करता, और परिणाम के लिए मूल कॉल
दोबारा करता है। पढ़ें
[पाठ का चरण-दर-चरण विवरण](../../README.md#ask-in-the-browser-without-exposing-credentials)
पहले।

```powershell
python -W error url_client.py
```

टाइप करें `open`, पेज पर इस रूप में साइन इन करें `local-process`, और इस तरह की कुंजी दर्ज करें
`demo-key-12345`, फिर टर्मिनल में Enter दबाएँ। अपेक्षा करें
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
टाइप करें `decline` इसके बजाय, यह देखने के लिए
`error: decline: the demo service isn't connected, so no forecast was fetched`.
जोड़ें `--no-browser` ब्राउज़र खोलने के बजाय URL प्रिंट करने के लिए।

HTTP के लिए, `python -W error url_server.py --http` चालू रखें, फिर चलाएँ:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

पेज पर इस रूप में साइन इन करें `local-alice`, यही वह पहचान है जिसे यह क्लाइंट भेजता है।

दोनों क्लाइंट अस्वीकार करते हैं `resultType` जिसे वे पहचानते नहीं हैं, बजाय इसके कि उसे
पूर्ण मान लें; देखें
[कार्रवाई करने से पहले resultType जाँचें](../../README.md#check-resulttype-before-you-act).

## सत्यापित करें

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

पाँच प्रोटोकॉल परीक्षण पास होने की अपेक्षा करें, `Ran 27 tests` साथ में `OK` URL-मोड के लिए
और `resultType` परीक्षणों के लिए, और `preview_note` टूल। परीक्षण अपने सर्वर शुरू और बंद करते हैं
और शुरू होने से पहले हर HTTP सर्वर के जवाब देने की प्रतीक्षा करते हैं।
Inspector डिस्कवरी की जाँच करता है; SDK क्लाइंट परीक्षण पूरे राउंड-ट्रिप को परखते हैं।
देखें [API स्रोत और साक्ष्य](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->