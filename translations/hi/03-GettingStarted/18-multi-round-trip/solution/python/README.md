# Python में मल्टी-राउंड-ट्रिप इनपुट

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

लौटाना सीखें `input_required`, स्थिति सुरक्षित रखें, उपयोगकर्ता का निर्णय प्राप्त करें, और
सटीक स्थिति प्रतिध्वनि के साथ पुनः प्रयास करें। पढ़ें
[पाठ की पहचान और रीप्ले सीमाएँ](../../README.md#protect-continuation-state).

## पूर्वापेक्षाएँ और सेटअप

Python 3.13.17 का उपयोग करें। इस निर्देशिका में:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS पर/Linux, इसके साथ सक्रिय करें `source .venv/bin/activate` इसके बजाय।
निर्धारित संस्करण MCP SDK 2.3.0, Uvicorn 0.54.0 और httpx2 2.17.0 हैं।
SDK के लिए न्यूनतम समर्थित संस्करण 2.0.0 है; यह नमूना नए repository लक्ष्य का उपयोग करता है।

## चलाएँ

```powershell
python -W error client.py
```

अपेक्षा करें `input_required: original request has ended`। टाइप करें `brief` जब
संकेत मिलने पर, फिर अपेक्षा करें `complete: brief note about MCP`। इसे दोहराएँ `decline`
या `cancel`; किसी नोट की अपेक्षा न करें। क्लाइंट कभी भी सहमति अपने-आप नहीं देता।

HTTP के लिए, इस सर्वर को चालू रखें:

```powershell
python -W error server.py --http
```

समान environment के साथ किसी दूसरे टर्मिनल में:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

इंटरैक्शन वही है। Ctrl+C से सर्वर रोकें।

## URL-मोड लैब चलाएँ

`url_server.py` प्रकट करता है `demo_forecast`, जो एक मनगढ़ंत API key को
अपने अलग loopback पृष्ठ पर एकत्र करता है। `url_client.py` सटीक URL दिखाता है और यह पूछता है कि क्या इसे
ब्राउज़र में खोला जाए; URL को स्वयं कभी fetch नहीं करता, और परिणाम के लिए मूल कॉल का पुनः प्रयास करता है। पढ़ें
पाठ का चरण-दर-चरण विवरण
[पाठ का पूर्वाभ्यास](../../README.md#ask-in-the-browser-without-exposing-credentials)
पहले।

```powershell
python -W error url_client.py
```

टाइप करें `open`, पृष्ठ पर इस रूप में साइन इन करें `local-process`, इस तरह की कुंजी दर्ज करें
`demo-key-12345`, फिर टर्मिनल में Enter दबाएँ। अपेक्षा करें
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
टाइप करें `decline` इसके बजाय, यह देखने के लिए
`error: decline: the demo service isn't connected, so no forecast was fetched`.
जोड़ें `--no-browser` ब्राउज़र खोलने के बजाय URL प्रिंट करने के लिए।

HTTP के लिए, चालू रखें `python -W error url_server.py --http` , फिर चलाएँ:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

पृष्ठ पर इस रूप में साइन इन करें `local-alice`, यह पहचान जिसे यह क्लाइंट भेजता है।

दोनों क्लाइंट किसी ऐसे `resultType` को अस्वीकार करते हैं जिसे वे पहचानते नहीं, उसे
पूर्ण मानने के बजाय; देखें
[कार्रवाई करने से पहले resultType जाँचें](../../README.md#check-resulttype-before-you-act).

## सत्यापित करें

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

पाँच सफल प्रोटोकॉल परीक्षणों की अपेक्षा करें, `Ran 27 tests` साथ `OK` URL-मोड के लिए
और `resultType` परीक्षणों, और `preview_note` टूल। परीक्षण शुरू करते हैं और बंद करते हैं
अपने सर्वर, और शुरू होने से पहले प्रत्येक HTTP सर्वर के जवाब का इंतज़ार करते हैं।
Inspector खोज की जाँच करता है; SDK क्लाइंट परीक्षण पूरे राउंड ट्रिप को जाँचते हैं।
देखें [API स्रोत और साक्ष्य](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->