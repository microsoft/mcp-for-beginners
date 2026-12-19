# MCP एंडपॉइंट संरक्षित करा

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

issuer-प्रदत्त टोकनने संरक्षित सर्व्हरशी स्थानिक MCP क्लायंट जोडा.

## तुम्ही काय शिकाल

टोकन पडताळणी कॉन्फिगर करा आणि प्रमाणीकरण व टोकन जारी करणे यांतील फरक ओळखा.

## पूर्वअटी

CPython वापरा **3.13.17**, **mcp==2.3.0**, आणि **PyJWT==2.15.1**.
या स्थानिक resource साठी access token जारी करू शकणारा विश्वसनीय issuer आवश्यक आहे.
JWT, RS256 आणि JWKS या संज्ञांसाठी पहा [JWT प्रयोगशाळा](../../jwt-lab/python/README.md).

## सेटअप करा आणि चालवा

या डिरेक्टरीतून:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS किंवा Linux वर वापरा `source .venv/bin/activate` आणि
`[ -e .env ] || cp .env.example .env`. कॉपी करण्याची पायरी आधीपासून अस्तित्वात असलेली
`.env` फाइल जतन करते.
सेट करा `OAUTH_ISSUER` आणि `OAUTH_JWKS_URL` तुमच्या विश्वसनीय issuer आणि त्याच्या सार्वजनिक
की-सेट URL वर सेट करा, आणि
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
त्या issuer कडून audience/resource समान
असलेले `MCP_RESOURCE` आणि अचूक scope `mcp:read`यासह RS256 access token मिळवा. तो `MCP_ACCESS_TOKEN`.
मध्ये ठेवा. स्थानिक विकासाबाहेर issuer आणि JWKS साठी HTTPS वापरा.

```powershell
python server.py
```

चालवा `python client.py` त्याच environment चा वापर करून दुसऱ्या टर्मिनलमध्ये.
क्लायंट आधुनिक सर्व्हर शोधतो आणि `get_time`कॉल करतो; त्यातून
UTC मधील जागरूक timestamp परत मिळतो. कधीही कमिट करू नका `.env` किंवा provider API key ला
MCP access token म्हणून वापरू नका.

## तुम्ही काय शिकाल

अधिकृत SDK चे `TokenVerifier` आणि `AuthSettings` प्रमाणीकरण लागू करतात,
अचूक scopes आणि resource binding. या टप्प्यात सामायिक
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py)वापरले आहे, जे JWKS, issuer, audience, आवश्यक identity claims आणि
कालबाह्यता यांच्याविरुद्ध RS256 स्वाक्षऱ्या तपासते. समाधानाच्या टप्प्यात
ऐवजी `Admin.Write` आवश्यक आहे. `mcp:read`.
कोणतेही स्थिर टोकन किंवा सानुकूल header-पार्सिंग middleware शिल्लक राहत नाही.

SDK प्रकाशित करते `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
प्रमाणीकरण न केलेल्या कॉलना 401 प्रतिसादासह `WWW-Authenticate` आणि metadata कडे निर्देश करणारा
दुवा मिळतो. आवश्यक scope नसलेल्या वैध टोकनना 403 प्रतिसाद मिळतो.
अचूक resource साठी टोकन मागणे RFC 8707 चे अनुसरण करते.
हा नमुना आधीपासून अस्तित्वात असलेले टोकन वापरतो; तो परस्परसंवादी
लॉगिन, संमती किंवा PKCE दाखवत नाही.

चालवा [सामायिक Python चाचण्या](../../../../tests/python/README.md) येथून
रिपॉझिटरीच्या मूळ डिरेक्टरीतून. त्या प्रत्यक्ष RSA
स्वाक्षऱ्या असलेला, केवळ चाचण्यांसाठीचा स्थानिक JWKS issuer वापरतात; पडताळणीला बगल देणारा verifier नाही. बाह्य issuer एकत्रीकरणासाठी
प्रमाणपत्रे आणि विश्वसनीय issuer आवश्यक आहे.

स्रोत नमुना: [अधिकृत SDK प्राधिकरण](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## तुमची समज तपासा

हा नमुना access tokens जारी करतो का? नाही. तो विश्वसनीय
issuer कडील टोकनची पडताळणी करतो.

## समस्यानिवारण

क्लायंट कनेक्ट होत नसेल, तर सर्व्हर पोर्ट 8000 वर चालू आहे याची खात्री करा.
401 किंवा 403 साठी, टोकनचा issuer, audience, expiry आणि `mcp:read`
scope सेटिंग्जशी जुळतात याची खात्री करा. टोकन किंवा त्यात असलेले लॉग शेअर करू नका.

## सारांश

विनंती पूर्ण करण्यापूर्वी सर्व्हर issuer-प्रदत्त टोकनची पडताळणी करतो.

## पुढे काय

पुढे सुरू ठेवा [प्रमाणीकरण समाधानासह](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->