# Python-இல் பல சுற்றுப் பயண உள்ளீடு

இந்தப் பாடம் இலக்காகக் கொண்டது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

திருப்பி வழங்கக் கற்றுக்கொள்ளுங்கள் `input_required`ஐ, நிலையைப் பாதுகாத்து, பயனரின் முடிவைப் பெற்று,
நிலையைத் துல்லியமாக எதிரொலித்து மீண்டும் முயற்சிக்கவும். பாடத்தின்
[அடையாளம் மற்றும் மறுஇயக்க எல்லைகள்](../../README.md#protect-continuation-state).

## முன்தேவைகளும் அமைப்பும்

Python 3.13.17-ஐப் பயன்படுத்தவும். இந்தக் கோப்பகத்தில்:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-இல்/Linux-இல், இதைப் பயன்படுத்திச் செயல்படுத்தவும் `source .venv/bin/activate` அதற்குப் பதிலாக.
பதிப்புகள் MCP SDK 2.3.0, Uvicorn 0.54.0, மற்றும் httpx2 2.17.0.
SDK ஆதரவு குறைந்தபட்சப் பதிப்பு 2.0.0; இந்த எடுத்துக்காட்டு களஞ்சியத்தின் புதிய இலக்குப் பதிப்பைப் பயன்படுத்துகிறது.

## இயக்கவும்

```powershell
python -W error client.py
```

எதிர்பார்க்கவும் `input_required: original request has ended`. தட்டச்சு செய்யவும் `brief` என்று
கேட்கப்படும்போது; பின்னர் இதை எதிர்பார்க்கவும் `complete: brief note about MCP`. இதை மீண்டும் செய்யவும் `decline`
அல்லது `cancel`; எந்தக் குறிப்பும் வராது என எதிர்பார்க்கவும். கிளையன்ட் ஒருபோதும் தானாக ஒப்புதலை வழங்காது.

HTTP-க்காக, இந்தச் சேவையகத்தை இயங்கிக்கொண்டிருக்க விடவும்:

```powershell
python -W error server.py --http
```

அதே சூழலைப் பயன்படுத்தும் மற்றொரு முனையத்தில்:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

தொடர்பு அதேதான். Ctrl+C மூலம் சேவையகத்தை நிறுத்தவும்.

## URL பயன்முறைப் பயிற்சியை இயக்கவும்

`url_server.py` வெளிப்படுத்துகிறது `demo_forecast`; இது உருவாக்கப்பட்ட API விசையை அதன் சொந்த loopback பக்கத்தில் சேகரிக்கிறது.
சரியான URL-ஐக் காட்டி, அது `url_client.py` உலாவியைத் திறப்பதற்கு முன் கேட்கிறது; URL-ஐத் தானாக ஒருபோதும் பெறுவதில்லை; முடிவுக்காக அசல் அழைப்பை மீண்டும் முயற்சிக்கிறது.
முடிவுக்காக. முதலில்
படிக்கவும்.
[பாடத்தின் வழிகாட்டிப் படிநிலைகள்](../../README.md#ask-in-the-browser-without-exposing-credentials)
முதலில்.

```powershell
python -W error url_client.py
```

தட்டச்சு செய்யவும் `open`; பக்கத்தில் `local-process`என உள்நுழைந்து, இது போன்ற ஒரு விசையை உள்ளிடவும்
`demo-key-12345`; பின்னர் முனையத்தில் Enter அழுத்தவும். இதை எதிர்பார்க்கவும்
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
இதற்குப் பதிலாக தட்டச்சு செய்தால் `decline` என்பதைக் காணலாம்
`error: decline: the demo service isn't connected, so no forecast was fetched`.
உலாவியைத் திறப்பதற்குப் பதிலாக URL-ஐ அச்சிட `--no-browser` ஐச் சேர்க்கவும்.

HTTP-க்காக, `python -W error url_server.py --http` ஐ இயங்கிக்கொண்டிருக்க விடவும்; பின்னர் இயக்கவும்:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

பக்கத்தில் `local-alice`என உள்நுழையவும்; இந்தக் கிளையன்ட் அனுப்பும் அடையாளம் இதுவே.

இரண்டு கிளையன்ட்களும் தங்களுக்குத் தெரியாத `resultType` ஐ, அது முழுமையானது எனக் கருதுவதற்குப் பதிலாக நிராகரிக்கின்றன;
முழுமையாக; காண்க
[செயல்படுவதற்கு முன் resultType-ஐச் சரிபார்க்கவும்](../../README.md#check-resulttype-before-you-act).

## சரிபார்க்கவும்

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

ஐந்து நெறிமுறைச் சோதனைகள் வெற்றிபெறும் என எதிர்பார்க்கவும்; `Ran 27 tests` உடன் `OK` URL பயன்முறைக்கான
மற்றும் `resultType` சோதனைகள், மேலும் `preview_note` கருவிக்கும்; சோதனைகள்
தங்களுக்கான சேவையகங்களைத் தொடங்கி நிறுத்துகின்றன; தொடங்குவதற்கு முன் ஒவ்வொரு HTTP சேவையகமும் பதிலளிக்கும் வரை காத்திருக்கின்றன.
Inspector கண்டறிதலைச் சரிபார்க்கிறது; SDK கிளையன்ட் சோதனைகள் முழுச் சுற்றுப் பயணத்தையும் சோதிக்கின்றன.
பார்க்கவும் [API மூலங்களும் ஆதாரங்களும்](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->