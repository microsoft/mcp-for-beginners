# Java-வில் URL-mode elicitation client

> இந்தப் பாடம் [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

இது `url_client.py`பாடத்தில் உள்ள client-இன் Java வடிவம்
[URL-mode ஆய்வகத்தின்](../../README.md#run-the-url-mode-lab)ஆகும். இது அதிகாரப்பூர்வமான
API-ஐ (`io.modelcontextprotocol.modern`) மட்டுமே பயன்படுத்துகிறது; அதன்
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ஐப் பயன்படுத்தி Python `url_server.py`உடன் தொடர்புகொள்கிறது. இந்த ஆய்வகத்திற்கான Java server இல்லை.

client, server பெயர், முழு URL, இலக்கு host ஆகியவற்றைக் காட்டிவிட்டு,
எதையும் திறப்பதற்கு முன் கேட்கிறது. URL-க்குத் தானாகவே கோரிக்கை அனுப்புவதில்லை;
அசல் கோரிக்கையை மீண்டும் முயற்சிப்பதன் மூலமே முடிவை அறிகிறது `tools/call`.

## முன்தேவைகள்

- Temurin JDK 25 (25.0.5.1+2 உடன் சரிபார்க்கப்பட்டது) மற்றும் Maven 3.9.x.
- Python [தீர்வு](../python/README.md) சூழலை
  `url_server.py` மற்றும் இணைநிலைச் சரிபார்ப்பை இயக்குகிறது.

## கட்டமைத்துச் சோதித்தல்

இல் `solution/java`:

```powershell
mvn -B -ntp verify
```

எதிர்பார்க்கவும் `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` மற்றும்
`BUILD SUCCESS`ஆகியவற்றை. கட்டமைப்பு `target/url-client.jar`.

## இயக்குதல்

STDIO வழியாக, client தொடங்குவது `../python/url_server.py` உடன் `python` இலிருந்து
உங்கள் `PATH`இல். Python சூழலைச் செயல்படுத்திவிட்டு, `solution/java`:

```powershell
java -jar target/url-client.jar
```

கூட்டவும் `--python <path>` வேறொரு interpreter-ஐப் பயன்படுத்த, `--no-browser` ஐ
உலாவியைத் திறப்பதற்குப் பதிலாக URL-ஐ அச்சிட, அல்லது `--city` நகரத்தை மாற்ற.

உள்ளிடவும் `open`உங்கள் இயல்புநிலை உலாவி பக்கத்தைத் திறக்கும். இவ்வாறு உள்நுழையவும்: `local-process`,
போன்ற கற்பனையான விசையை உள்ளிட்டு `demo-key-12345`என்பதைத் தேர்ந்தெடுக்கவும் **இணை**. திரும்பி
முனையத்திற்குச் சென்று Enter அழுத்தவும்.

HTTP-க்காக, server-ஐ `solution/python` சூழல் செயல்பாட்டில் இருக்கும்போது தொடங்கவும்:

```powershell
python -W error url_server.py --http
```

பின்னர், மற்றொரு முனையத்தில் `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

client அனுப்புவது `Bearer local-alice`; ஆகவே, பக்கத்தில் இவ்வாறு உள்நுழையவும்: `local-alice`.
இந்த இயக்கத்தில் பயன்படுத்தப்பட்டது `--no-browser`; உலாவிப் படி
முடிவடைவதற்கு முன் Enter ஒருமுறை அழுத்தப்பட்டது. ஒவ்வொரு இயக்கத்திலும் port மற்றும் link ID மாறுபடும்:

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

server-ஐ மறுதொடக்கம் செய்து, client-ஐ மீண்டும் இயக்கி, தட்டச்சிடவும் `decline` தெளிவான
வெற்றியடையாத முடிவைக் காண:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python client-உடன் இணைநிலையைச் சரிபார்க்கவும்

Python சூழல் செயல்பாட்டில் இருக்கும்போது, `solution/java`இல், கட்டமைப்புக்குப் பிறகு:

```powershell
python -W error parity_check.py
```

எதிர்பார்க்கவும் `Ran 6 tests` மற்றும் `OK`ஆகியவற்றை. ஒவ்வொரு சூழ்நிலையும் புதிய `url_server.py`,
ஐத் தொடங்குகிறது; ஏனெனில் server இணைக்கப்பட்ட விசையை நினைவில் வைத்திருக்கும். அந்த நபரின்
பதில்களை script தட்டச்சிட்டு, உலாவியாகச் செயல்படுகிறது: அது பக்கத்தை ஏற்றியபின், படிவத்தை
அந்தப் பக்கத்தின் சொந்த `Origin`உடன் சமர்ப்பிக்கிறது. உண்மையான உலாவி எதுவும் திறக்கப்படாது. சோதனைகள் நிரூபிப்பவை:

- `test_http_open_connect_and_retry`: port-களும் link ID-களும் மறைக்கப்பட்ட பிறகு,
  Java மற்றும் Python பதிவுகள் ஒன்றுபோல இருக்கும். இரண்டும் ஒப்புதல், முன்கூட்டிய
  மீண்டும் முயற்சி, உலாவிப் படி, பின்னர் `complete:`.
- `test_http_decline`ஆகியவற்றைக் காட்டும்: `error: decline:`.
- `test_http_unrecognized_answer_cancels`: முடிவில்
  உள்ள ஒரே மாதிரியான பதிவுகள்: அடையாளம் காணப்படாத பதில் செயலை ரத்துசெய்து, உலாவியை ஒருபோதும் திறக்காது.
- `test_stdio_open_connect_and_retry`: STDIO வழியாக ஒரே மாதிரியான பதிவுகள்; அவற்றில்
  உள்ள `local-process` உள்நுழைவு.
- `test_unknown_result_type_is_invalid_not_complete`: proxy ஒன்று
  இறுதி `resultType` ஐ `mystery`ஆக மாற்றுகிறது; Java client முடிவை
  அச்சிடுவதற்குப் பதிலாக தோல்வியடைகிறது.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: proxy ஒன்று
  இறுதி `resultType`ஐ நீக்குகிறது; Java client முடிவை முழுமையானதாக ஏற்றுக்கொள்கிறது.
  பார்க்கவும் [இங்கே Java SDK என்ன செய்கிறது, என்ன செய்வதில்லை](#what-the-java-sdk-does-and-doesnt-do-here).

இல் உள்ள JUnit சோதனைகள் `UrlClientTest` கட்டுப்பாட்டு எழுத்துகள் மற்றும் அவற்றைப் போலத் தோன்றும் எழுத்துகளின் URL ஆய்வு, escaping,
ஒப்புதல், ஒரே இணைப்பை இருமுறை திறக்காமல் இருப்பது ஆகியவற்றைச் சரிபார்க்கின்றன.

## பயிற்சிப் படிகளும் சான்றுகளும்

இவை பாடத்தின் Java இணைநிலைப் பயிற்சியில் உள்ள ஆறு படிகள்.

1. **அறிவிக்கவும் `elicitation.url` ஒவ்வொரு கோரிக்கையிலும்.** client பதிவு செய்வது
   உடன் URL handler ஒன்றை மட்டுமே `ToolSpec.urlElicitation`; SDK ஒவ்வொரு
   கோரிக்கைக்குமான client திறன்களைப் பதிவுசெய்யப்பட்ட handler-களிலிருந்து உருவாக்குகிறது. `url_server.py`
   இல்லாத கோரிக்கையை `elicitation.url` உடன் `-32021` அது உருவாக்குவதற்கு முன்பே
   ஒரு இணைப்பை; எனவே முதல் அழைப்பும் முன்கூட்டிய மறுமுயற்சியும் இதை நிரூபிக்கின்றன.
2. **server, முழு URL, host ஆகியவற்றைக் காட்டிவிட்டுக் கேட்கவும்.** பார்க்கவும்
   `UrlModeUser.consent`; பதிவுகள் Python client-இன் பதிவுகளுடன் பொருந்துகின்றன.
3. **இதற்குப் பிறகே திறக்கவும் `open`.** மட்டுமே `open` அழைப்புகள் `java.awt.Desktop.browse` (அல்லது
   URL-ஐ `--no-browser`)உடன் அச்சிடுகிறது. URL-க்கு
   கோரிக்கை அனுப்பும் குறியீட்டுப் பாதை client-இல் இல்லை. `onlyOpenStartsTheBrowser` ஒப்புதல் விதியைச் சரிபார்க்கிறது.
4. **அசல் அழைப்பை மீண்டும் முயற்சிக்கவும்.** ஒவ்வொரு `callOnce()` புதிய ID-யுடன் புதிய JSON-RPC கோரிக்கையை அனுப்புகிறது
   புதிய ID-யுடன். மறுமுயற்சியில் அதே arguments, துல்லியமான `requestState`,
   மற்றும் `inputResponses.connect`ஆகியவை இருக்கும். server, சீல் செய்யப்பட்ட நிலையை ஏற்று, அதை
   அழைப்பவருடனும் arguments-உடனும் பிணைத்து, செயலை நிறைவு செய்கிறது.
5. **அறியப்படாத ஒன்றை நிராகரிக்கவும் `resultType`.** SDK இதைச் செய்கிறது; இதை
   `test_unknown_result_type_is_invalid_not_complete` காட்டுகிறது. இல்லாத
   `resultType` என்பது அடுத்து விவரிக்கப்படும் அறியப்பட்ட குறைபாடு.
6. **Python client-இன் அதே வரிகளை அச்சிடவும்.** நான்கு பதிவு சோதனைகளும்
   முழு வெளியீட்டையும் ஒப்பிடுகின்றன; அதில் `complete:` மற்றும் `error: decline:` வரிகளும் அடங்கும்.

## இங்கே Java SDK என்ன செய்கிறது, என்ன செய்வதில்லை

- **செய்கிறதா:** `ToolSpec.callOnce()` இரண்டில் ஒன்றைத் திருப்பித் தருகிறது: `CallToolResult` அல்லது ஒரு
  `InputRequiredResult`; எனவே client சுற்றுகளைத் தானே இயக்கி, ஒவ்வொரு
  `input_required` வரியையும் Python client போல அச்சிடுகிறது. `call()` பதிவுசெய்யப்பட்ட handler மூலம் சுற்றுகளை
  உங்களுக்காகவே இயக்கும்; பார்க்கவும்
  [சுற்றுகளை நீங்களே இயக்குதல்](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **செய்கிறதா:** ஒவ்வொரு கோரிக்கையும் அதற்கான handler உள்ள elicitation mode-களை மட்டுமே அறிவிக்கிறது. இந்த client URL mode-ஐ மட்டுமே அறிவிக்கிறது. Python client form மற்றும் URL ஆகிய இரண்டையும் அறிவிக்கிறது; ஏனெனில் அதன் SDK ஒரே callback-க்காக இரண்டையும் விளம்பரப்படுத்துகிறது.
  ஒவ்வொரு கோரிக்கையும் அதற்கான handler உள்ள elicitation mode-களை மட்டுமே அறிவிக்கிறது. இந்த client URL mode-ஐ மட்டுமே அறிவிக்கிறது. Python client form மற்றும் URL ஆகிய இரண்டையும் அறிவிக்கிறது; ஏனெனில் அதன் SDK ஒரே callback-க்காக இரண்டையும் விளம்பரப்படுத்துகிறது.
  ஒவ்வொரு கோரிக்கையும் அதற்கான handler உள்ள elicitation mode-களை மட்டுமே அறிவிக்கிறது. இந்த client URL mode-ஐ மட்டுமே அறிவிக்கிறது. Python client form மற்றும் URL ஆகிய இரண்டையும் அறிவிக்கிறது; ஏனெனில் அதன் SDK ஒரே callback-க்காக இரண்டையும் விளம்பரப்படுத்துகிறது.
- **செய்வதில்லை:** இல்லாத ஒன்றை நிராகரிப்பது `resultType`. 2026-07-28 முதல், முடிவு
  ஐ உள்ளடக்கும் `resultType`; client ஒன்று இல்லாத மதிப்பை `complete` எனக் கருதுவது
  முந்தைய பதிப்புகளிலுள்ள server-களுக்கு மட்டுமே. Java SDK 2.2.0, இல்லாத மதிப்பை எல்லா server-களுக்கும்
  `complete` எனப் படிக்கிறது; படிக்கப்பட்ட பதிவுகளில் அது
  இல்லாமல் இருந்ததா என்பதைக் குறிப்பிடுவதில்லை. எனவே இந்த client அந்தச் சரிபார்ப்பைச் சேர்க்க முடியாது. `url_client.py` அதை நிராகரிக்கிறது.
- **வடிவமைப்பின்படி வேறுபட்டது:** முனையத்தில் உள்ளீடு முடிவது `cancel`.
  எனக் கருதப்படுகிறது. Python client `EOFError`.
- **வடிவமைப்பின்படி வேறுபட்டது:** client URL-களைப் பகுப்பாய்வு செய்ய `java.net.URI`ஐப் பயன்படுத்துகிறது; அது
  Python-இன் `urlsplit`ஐவிடக் கடுமையானது. பகுப்பாய்வு செய்ய `URI` முடியாத URL-ஐ அது ரத்துசெய்கிறது.
  raw authority-யிலிருந்து host-ஐப் படிப்பதால், ASCII அல்லாத host-களுக்கும்
  Punycode எச்சரிக்கை கிடைக்கும்.
- **சரிபார்க்கப்படவில்லை:** உண்மையான உலாவியைத் திறப்பது `Desktop.browse`உடன். தானியக்க
  சோதனைகள் `--no-browser`ஐப் பயன்படுத்துவதால் உலாவி எதுவும் தொடங்காது.
- **இதில் சேர்க்கப்படவில்லை:** Java URL-mode server, form mode, Tasks மற்றும் பிற
  extension-கள்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->