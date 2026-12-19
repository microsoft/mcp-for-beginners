# Python मधील सबस्क्रिप्शन्स

या धड्याचे लक्ष्य आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

बोर्डमधील बदल ऐका, प्रत्येक इव्हेंटनंतर पुन्हा डेटा मिळवा आणि सर्व्हरने
स्ट्रीम बंद केल्यानंतर पुनर्प्राप्ती करा. आधी [धड्याचा आढावा](../../README.md) वाचा.

## पूर्वतयारी आणि सेटअप

Python 3.13.17 वापरा. या डिरेक्टरीमध्ये:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS वर/Linux वर, सक्रिय करण्यासाठी `source .venv/bin/activate` त्याऐवजी.
एकमेव पिन MCP SDK 2.3.0 आहे.

## चालवा

```powershell
python -W error client.py
```

क्लायंट सुरू होतो `server.py` stdio वरून, एका सबस्क्रिप्शनच्या
जीवनचक्रातून जातो आणि JSON अहवाल छापतो. त्याची तुलना
[अपेक्षित आउटपुटशी](../../README.md#run-the-lab).

## पडताळा

```powershell
python -W error -m unittest -v test_subscriptions
```

१४ चाचण्या पास होण्याची अपेक्षा ठेवा. त्यांपैकी बहुतेक इन-प्रोसेस सर्व्हरशी थेट जोडतात.
वाहतूक खंडित होण्याची चाचणी मात्र SDK चा JSON-RPC डिस्पॅचर मेमरी
स्ट्रीम्सवर चालवते, पूर्णत्वाचा निकाल न देता सर्व्हरचे आउटपुट बंद करते आणि नवीन
कनेक्शन उघडते. ती तपासते `SubscriptionLost`, पुन्हा ऐकणे, नवीन स्नॅपशॉट
चुकलेल्या बदलानंतर, इव्हेंट पुन्हा प्ले न होणे आणि नवीन इव्हेंट्स पोहोचणे.
पुन्हा प्रयत्नांच्या चाचण्या सर्व्हरला यामधून मार्गस्थ करतात `recording_relay` कडून
`wire_recorder.py`, पहिला प्रतिसाद टाकून देतात `add_task` आणि यासह तसेच याशिवाय पुन्हा प्रयत्न करतात
एक `operation_key`. दस्तऐवजीकृत-क्लायंट चाचणी stdio क्लायंटला
सबप्रोसेस म्हणून चालवते, ज्यात `--record`आणि नंतर नोंदवलेला ट्रेस तपासते.

## वायर ट्रेस नोंदवा

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

कोणत्याही भाषेतील कोणत्याही stdio सर्व्हरचा ट्रेस नोंदवण्यासाठी, त्याच्या
कमांडच्या पुढे रेकॉर्डर ठेवा: `python wire_recorder.py --out trace.jsonl -- <server command>`.
पाहा [listen स्ट्रीम आणि call स्ट्रीम यांतील फरक ओळखा](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->