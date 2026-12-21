# Python में सदस्यताएँ

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

बोर्ड में बदलावों को सुनें, हर इवेंट पर फिर से फ़ेच करें, और सर्वर के
स्ट्रीम बंद करने के बाद स्थिति बहाल करें। पढ़ें [पाठ का अवलोकन](../../README.md) पहले।

## पूर्वापेक्षाएँ और सेटअप

Python 3.13.17 का उपयोग करें। इस डायरेक्टरी में:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS पर/Linux पर, सक्रिय करने के लिए `source .venv/bin/activate` इसके बजाय।
एकमात्र पिन MCP SDK 2.3.0 है।

## चलाएँ

```powershell
python -W error client.py
```

क्लाइंट शुरू होता है `server.py` stdio पर, सदस्यता के एक जीवनचक्र से गुज़रता है
और JSON रिपोर्ट प्रिंट करता है। इसकी तुलना करें
[अपेक्षित आउटपुट](../../README.md#run-the-lab).

## सत्यापित करें

```powershell
python -W error -m unittest -v test_subscriptions
```

14 परीक्षणों के सफल होने की अपेक्षा करें। अधिकांश सीधे एक ही प्रक्रिया में चल रहे सर्वर से कनेक्ट होते हैं।
ट्रांसपोर्ट-हानि परीक्षण इसके बजाय SDK के JSON-RPC डिस्पैचर को मेमोरी
स्ट्रीम पर चलाता है, सर्वर का आउटपुट बिना पूर्णता परिणाम के बंद करता है, और एक
नया कनेक्शन खोलता है। यह जाँचता है `SubscriptionLost`, फिर से सुनना, एक नया स्नैपशॉट
किसी बदलाव के छूट जाने के बाद, इवेंट को दोबारा चलाए बिना, और नए इवेंट की डिलीवरी।
रीट्राई परीक्षण सर्वर को इसके ज़रिए रूट करते हैं `recording_relay` से
`wire_recorder.py`, पहला `add_task` जवाब छोड़ते हैं, और इसके साथ तथा इसके बिना रीट्राई करते हैं
एक `operation_key`. प्रलेखित-क्लाइंट परीक्षण stdio क्लाइंट को एक
उपप्रक्रिया के रूप में चलाता है, जिसमें `--record`, फिर रिकॉर्ड किए गए ट्रेस की जाँच करता है।

## वायर ट्रेस रिकॉर्ड करें

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

किसी भी भाषा में किसी भी stdio सर्वर का ट्रेस रिकॉर्ड करने के लिए, रिकॉर्डर को उसके
कमांड के आगे रखें: `python wire_recorder.py --out trace.jsonl -- <server command>`.
देखें [सुनने वाली स्ट्रीम और कॉल स्ट्रीम में अंतर पहचानें](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->