# Python मधील Tasks

हा धडा यासाठी तयार केला आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यामध्ये सहभागी होण्यासाठी `io.modelcontextprotocol/tasks` एक्स्टेंशन सक्षम करा, टास्क हँडल जतन करा,
रीस्टार्ट करा आणि त्याच हँडलचा वापर करून निकाल येईपर्यंत तपासणी करा. आधी वाचा
[धड्याचा आढावा](../../README.md) प्रथम.

## पूर्वतयारी आणि सेटअप

Python 3.13.17 वापरा. या निर्देशिकेत:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS वर/Linux वर `source .venv/bin/activate` ऐवजी.
एकमेव निश्चित केलेली आवृत्ती MCP SDK 2.3.0 आहे. SQLite Python सोबत येते.

## फाइल्स

| फाइल | कार्य |
| --- | --- |
| `server.py` | अहवाल सर्व्हर. `TasksExtension` हा Tasks वायर करार पुरवतो आणि tasks SQLite मध्ये साठवतो. |
| `client.py` | Tasks मॉडेल्स, `TaskClient`, `TasksClientExtension`, आणि काम सुरू असताना रीस्टार्ट होणारा stdio डेमो. |
| `wire_trace.py` | दोन डेमो कॉलर्ससह इन-मेमरी Streamable HTTP वर सर्व्हर चालवतो आणि वायरची नोंद ठेवतो. |
| `fixtures/wire-trace-2026-07-28.json` | कमिट केलेला वायर ट्रेस. |
| `test_tasks.py` | 21 चाचण्या, प्रत्येक चाचणी [धड्यातील](../../README.md#verify-the-behavior). |

## चालवा

```powershell
python -W error client.py
```

क्लायंट सुरू होतो `server.py` stdio वर तीन वेळा. प्रत्येक सर्व्हर प्रक्रिया
एकच SQLite फाइल सामायिक करते, त्यामुळे तिसरी प्रक्रिया दुसऱ्या प्रक्रियेने तयार केलेले कार्य पुन्हा सुरू करू शकते
प्रक्रियेने तयार केले. क्लायंट JSON अहवाल छापतो. त्याची तुलना करा
[अपेक्षित आउटपुटशी](../../README.md#run-the-lab).

क्लायंट बाहेर पडताना त्याची स्थिती निर्देशिका हटवतो (`.task-state`) तो बाहेर पडल्यावर. जतन करण्यासाठी
`tasks.db` आणि `handle.json` जेणेकरून तुम्ही त्यांची तपासणी करू शकाल, चालवा
`python -W error client.py --keep-state`.

## वायर ट्रेस तपासा

```powershell
python -W error wire_trace.py --check
```

यापासून सुरू होणारी ओळ अपेक्षित आहे `Checked 8 exchanges` आणि यावर संपते
`every request sent 2026-07-28.` तपासणी याचीही खात्री करते की प्रत्येक
`tasks/*` विनंतीमध्ये तिचा task ID या `Mcp-Name` हेडरमध्ये होता.

फिक्स्चरमध्ये SDK चे स्वतःचे क्लायंट नाव आणि आवृत्ती नोंदवलेली आहे. SDK अपग्रेड केल्यानंतर
ते पुन्हा तयार करा `python -W error wire_trace.py` आणि
कमिट करण्यापूर्वी diff तपासा.

## पडताळणी करा

```powershell
python -W error -m unittest -v test_tasks
```

21 चाचण्या यशस्वी झालेल्या अपेक्षित आहेत. बहुतेक चाचण्या बनावट घड्याळासह इन-मेमरी Streamable HTTP सर्व्हरवर चालतात
त्यामुळे काहीही थांबत नाही आणि कोणताही पोर्ट ऐकत नाही. रीस्टार्ट चाचणीमध्ये
एक सर्व्हर आणि क्लायंट बंद करून, त्याच SQLite फाइलवर नवीन सर्व्हर आणि क्लायंट सुरू केले जातात.
दस्तऐवजीकृत-क्लायंट चाचणी चालते `client.py` उपप्रक्रिया म्हणून
.

तुम्ही pytest वापरूनही त्याच चाचण्या चालवू शकता:

```powershell
python -m pytest -q -p no:cacheprovider
```

अपेक्षा करा `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->