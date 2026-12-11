# Python में टास्क

यह पाठ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ऑप्ट-इन करें `io.modelcontextprotocol/tasks` एक्सटेंशन में, टास्क हैंडल सहेजें,
रीस्टार्ट करें, और उसी हैंडल को उसके परिणाम तक पोल करें।
[पाठ का अवलोकन](../../README.md) पहले।

## आवश्यकताएँ और सेटअप

Python 3.13.17 का उपयोग करें। इस डायरेक्टरी में:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS पर/Linux पर, इसके बजाय `source .venv/bin/activate` से सक्रिय करें।
एकमात्र पिन MCP SDK 2.3.0 है। SQLite, Python के साथ आता है।

## फ़ाइलें

| फ़ाइल | यह क्या करती है |
| --- | --- |
| `server.py` | रिपोर्ट सर्वर। `TasksExtension` Tasks वायर अनुबंध प्रदान करता है और SQLite में टास्क संग्रहीत करता है। |
| `client.py` | Tasks मॉडल `TaskClient`, `TasksClientExtension`, और एक stdio डेमो जो टास्क के बीच में रीस्टार्ट होता है। |
| `wire_trace.py` | दो डेमो कॉलर के साथ इन-मेमोरी Streamable HTTP पर सर्वर चलाता है और वायर रिकॉर्ड करता है। |
| `fixtures/wire-trace-2026-07-28.json` | कमिट किया गया वायर ट्रेस। |
| `test_tasks.py` | 21 टेस्ट, पाठ में हर व्यवहार के लिए एक [पाठ](../../README.md#verify-the-behavior). |

## चलाएँ

```powershell
python -W error client.py
```

क्लाइंट शुरू करता है `server.py` stdio पर तीन बार। प्रत्येक सर्वर प्रक्रिया
एक ही SQLite फ़ाइल साझा करती है, इसलिए तीसरी प्रक्रिया उस टास्क को फिर से शुरू कर सकती है जिसे दूसरी
ने बनाया था। क्लाइंट JSON रिपोर्ट प्रिंट करता है। इसकी तुलना
[अपेक्षित आउटपुट](../../README.md#run-the-lab).

क्लाइंट बाहर निकलते समय अपनी स्थिति डायरेक्टरी हटा देता है। (`.task-state`) इन्हें बनाए रखने के लिए
`tasks.db` और `handle.json` ताकि आप उनका निरीक्षण कर सकें, चलाएँ
`python -W error client.py --keep-state`.

## वायर ट्रेस की जाँच करें

```powershell
python -W error wire_trace.py --check
```

ऐसी पंक्ति की अपेक्षा करें जो इससे शुरू होती है `Checked 8 exchanges` और इससे समाप्त होती है
`every request sent 2026-07-28.` जाँच यह भी पुष्टि करती है कि हर
`tasks/*` अनुरोध ने अपना टास्क ID इस `Mcp-Name` हेडर में भेजा था।

फ़िक्स्चर SDK का अपना क्लाइंट नाम और संस्करण दर्ज करता है। SDK अपग्रेड करने के बाद
इसे फिर से जनरेट करें `python -W error wire_trace.py` और
कमिट करने से पहले अंतर की समीक्षा करें।

## सत्यापित करें

```powershell
python -W error -m unittest -v test_tasks
```

21 टेस्ट पास होने की अपेक्षा करें। अधिकांश नकली घड़ी के साथ इन-मेमोरी Streamable HTTP सर्वर पर चलते हैं
इसलिए कुछ भी प्रतीक्षा में नहीं रहता और कोई पोर्ट पर सुनता नहीं है।
रीस्टार्ट टेस्ट एक सर्वर और क्लाइंट को बंद करता है, फिर उसी SQLite फ़ाइल पर एक नया सर्वर और क्लाइंट खोलता है।
दस्तावेज़ीकृत क्लाइंट टेस्ट चलता है `client.py` एक
सबप्रोसेस के रूप में।

आप pytest के साथ भी वही टेस्ट चला सकते हैं:

```powershell
python -m pytest -q -p no:cacheprovider
```

अपेक्षा करें `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->