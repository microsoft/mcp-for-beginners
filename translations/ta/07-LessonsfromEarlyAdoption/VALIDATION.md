# தொகுதி 07 சரிபார்ப்பு ஆதாரங்கள்

**சரிபார்க்கப்பட்டது:** 2026-12-03. **வரம்பு:** ஆங்கில மூலமும் புதிய உள்ளூர் Python
மாதிரி மட்டும் `07-LessonsfromEarlyAdoption` இந்தப் பதிவு சான்றளிக்கவில்லை
பிற தொகுதிகள், மொழிபெயர்க்கப்பட்ட பிரதிகள், வெளிப்புற சேவையகங்கள் அல்லது தயாரிப்பு வரிசைப் பயன்பாடுகளுக்கு.

## முடிவு

மாற்றியமைக்கப்பட்ட Python சேவையகமும் கிளையண்டும் அதிகாரப்பூர்வ
`mcp==2.3.0` தொகுப்புக்கு எதிராக இயங்குகின்றன. **ஒன்பது ஒருங்கிணைப்புச் சோதனைகள் வெற்றியடைந்தன** மீட்டமைத்த பிறகு
புதிதாக உருவாக்கிய சூழலில் பதிப்புப் பூட்டப்பட்ட நேரடி சார்புகள். அவை உண்மையான
stdio துணைச் செயல்முறைகளையும் நவீன மூலக் கோரிக்கைகளையும் சோதிக்கின்றன; போலியான SDK-ஐ அல்ல.

மூன்று வணிகச் சூழல்களும் விளக்கத்திற்கானவை. முன்பு கூறப்பட்ட வாடிக்கையாளர்
முடிவுகளுக்கும் இணக்க உறுதிமொழிகளுக்கும் கட்டுரைகளில் ஆதாரம்
இல்லாததால் அவை நீக்கப்பட்டுள்ளன. உண்மையான வாடிக்கையாளர் முடிவுகள் இன்னமும் **சரிபார்க்கப்படவில்லை**.

## கண்டறிதல்களுக்கும் மாற்றீடுகளுக்குமான ஆதாரங்கள்

கீழுள்ள அசல் மூல இணைப்புகள் மதிப்பாய்வு செய்யப்பட்ட அடிப்படைப் பதிப்புக்குக் குறிக்கப்பட்டுள்ளன,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`மாறிக்கொண்டிருக்கும் கிளைக்கல்ல.

| கண்டறிதல் | அசல் ஆதாரம் | தீர்வும் ஆதாரமும் |
| --- | --- | --- |
| 07-01: ஆதாரமற்ற பயனாளர் குறிப்புகளும் எண்ணியல் முடிவுகளும் | [ஆதரவு முடிவு](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) செலவில் 30% குறைவு, சீர்மையில் 45% மேம்பாடு எனக் கூறுகிறது; [நிதி முடிவு](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) பயன்படுத்தல்களை 40% வேகப்படுத்தியதாகக் கூறுகிறது. அந்த எண்களுடன் ஆய்வு, வாடிக்கையாளர் அடையாளம், தரவுத்தொகுப்பு அல்லது அளவீட்டு முறை எதுவும் வழங்கப்படவில்லை. | **சரிபார்க்கப்படவில்லை**, அளவிடப்பட்ட முடிவுகள் அல்ல. [README.md](README.md) இப்போது கற்பனையான சூழல்கள் என அடையாளப்படுத்தி, அவற்றின் துறைசார் பாடங்களைப் பாதுகாத்து, முடிவுகளை எவ்வாறு அளவிடலாம் என்பதைக் குறிப்பிடுகிறது. மாற்றாகச் செயல்திறன் எண்கள் எதுவும் கூறப்படவில்லை. |
| 07-02: Python துணுக்கு இயங்கக்கூடிய அதிகாரப்பூர்வ SDK எடுத்துக்காட்டு அல்ல | [அசல் இறக்குமதிகளும் கையாளிகளும்](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) பயன்படுத்துகின்றன `modelcontextprotocol.create_server`, `ServerConfig`மற்றும் வரையறுக்கப்படாத பயன்பாட்டுக் கையாளிகள். சுத்தமான அதிகாரப்பூர்வ SDK சூழலில், `find_spec("modelcontextprotocol")` இறக்குமதி செய்யப்பட்டது `None`; `mcp.server.mcpserver.MCPServer` வெற்றிகரமாக. | இதனால் மாற்றப்பட்டது [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) மற்றும் [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)ஆகியவை [அதிகாரப்பூர்வ பதிவு எடுத்துக்காட்டை](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)அடிப்படையாகக் கொண்டவை; கூடவே உண்மையான stdio சோதனைகளும் உள்ளன. |
| 07-03: சுகாதாரத் துணுக்குக்கும் இணக்க உறுதிமொழிக்கும் இயங்கக்கூடிய அடிப்படை இல்லை | [அசல் C# துணுக்கு](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) பயன்படுத்துகிறது `MCPHostClient`, `EncryptionLevel.Medical`மற்றும் `HIPAACompliantAuthProvider` தொகுப்பு/திட்டச் செயலாக்கம் இன்றி, பின்னர் முழுமையான HIPAA இணக்கம் எனக் கூறுகிறது. | செயல்படுத்தப்பட்ட செயற்கை சுகாதாரக் குறிப்பு கருவியால் மாற்றப்பட்டது. மருத்துவப் பயனும் இணக்கமும் இன்னமும் **சரிபார்க்கப்படவில்லை**; மருத்துவ அல்லது சட்ட மதிப்பீடு எதுவும் செய்யப்படவில்லை. நீக்கப்பட்ட துணுக்கு தொகுக்கப்பட்டது எனக் கூறப்படவில்லை. |
| 07-04: நிதித் துணுக்கில் இயங்கக்கூடிய செயலாக்கம் இல்லை | [அசல் Java துணுக்கு](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) குறிப்பிடுகிறது `org.mcp`, `SOCCompliantAccessControl`மூலக் குறியீடு அல்லது உருவாக்கப் பட்டியல் இல்லாத, பயன்பாட்டுக்கே உரிய வழங்குநர்களை. | MCP வழியாக வரையறுக்கப்பட்ட தசமக் கணிதத்தால் மாற்றப்பட்டது. சோதனைகள் அறியப்பட்ட முடிவு, பூஜ்ஜிய/முழு நிகழ்தகவுகளும் மீட்பும், அதிகபட்ச வெளிப்பாடும், அரை-சென்ட் முழுமைப்படுத்தலும், தவறான உள்ளீடும் ஆகியவற்றை உள்ளடக்குகின்றன. பழைய துணுக்கின் Java தொகுப்பு **சரிபார்க்கப்படவில்லை**; இந்தத் தொகுதியில் முழுமையான Java திட்டம் எதுவும் இல்லை. |
| 07-05: மீளமைக்கப்பட்ட Playwright, Azure எடுத்துக்காட்டுகள் வெளியீட்டாளர் செயலாக்கங்களாக இயங்காது | [அசல் உலாவிக் குறியீடு](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) பயன்படுத்துகிறது `createServer` இலிருந்து `modelcontextprotocol`; [Azure பிரிவு](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) நிர்வகிக்கப்படும் ஹோஸ்டிங்கையும் `mcp.microsoft.com/v1` செயலாக்கமில்லாத தனிப்பயன் வளத்தையும் | வெளியீட்டாளர் மூல இணைப்புகளாலும் தெளிவான சோதனை வரம்புகளாலும் மாற்றப்பட்டது. அந்த [Playwright மூலமானது](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) அதன் உண்மையான தொகுப்பை அடையாளப்படுத்துகிறது. அந்த [Azure மூலம்](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) சேவை கருவிகளையும் தொலைநிலை ஹோஸ்டிங்கையும் வேறுபடுத்திக் காட்டுகிறது. வெளிப்புறச் செயலாக்கங்கள் எதுவும் இயக்கிச் சோதிக்கப்படவில்லை. |
| 07-06: அமைவு வழிமுறைகளில் பொருந்தாத தொகுப்புகளும் காலாவதியான ஹோஸ்ட் வழிகாட்டுதலும் உள்ளன | [அசல் விற்பனையாளர் வழிகாட்டி](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code கட்டமைப்பை அனுப்புகிறது `settings.json`க்கு; 278, 319, 338 ஆகிய வரிகளில் பழைய MarkItDown, Playwright, Dev Box தொகுப்புப் பெயர்கள் உள்ளன. | [திருத்தப்பட்ட வழிகாட்டி](microsoft-mcp-servers.md) தற்போதைய ஹோஸ்ட் வழிகாட்டுதலுக்கும், பதிப்புக் குறியிடப்பட்ட வெளியீட்டாளர் ஆதாரத்துக்கும் இணைக்கிறது. ஆவணப்படுத்தப்பட்ட சரியான அடையாளங்கள் Python `markitdown-mcp`, npm `@playwright/mcp`மற்றும் கோப்பகத்தில் பட்டியலிடப்பட்ட `@microsoft/devbox-mcp`ஆகியவை. நிறுவல் இன்னமும் **சரிபார்க்கப்படவில்லை**; பதிப்புக் குறியீடற்ற ஒரே சொடுக்குக் கட்டளைகள், அமைதியாக மாற்றீடு செய்வதற்குப் பதிலாக நீக்கப்பட்டன. |
| 07-07: பழைய Foundry கட்டளை தற்போதைய சேவை வழிகாட்டுதல் அல்ல | [அசல் Foundry அமைவு](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) சோதனை நிலையிலுள்ள Git-அடிப்படையிலான செயலாக்கத்தை நிறுவுகிறது. | அந்த [வெளியீட்டாளர் அறிவிப்பு](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) அந்தத் தகவல் காலாவதியானது எனத் தெளிவாகக் குறித்துத் தொலைநிலை முன்னோட்டத்துக்கு வழிகாட்டுகிறது. வழிகாட்டி இப்போது அந்த வேறுபாட்டைப் பாதுகாக்கிறது. முன்னோட்டக் கிடைப்பும் நெறிமுறை ஆதரவும் இன்னமும் **சரிபார்க்கப்படவில்லை**. |
| 07-08: வெளிப்புறச் சேவையக விவரிப்புகள் இணக்கத்தன்மையையும் முடிவுகளையும் மிகைப்படுத்துகின்றன | [அசல் மேலோட்டம்](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) அளவீடுகள் இன்றி நிஜ உலகத் தாக்கத்தைக் கூறுகிறது; [உலாவி தொடர்பான நிகழ்வுக் குறிப்பு](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) இயங்கக்கூடிய கலைப்பொருள் இல்லாமல், உருவாக்கப்பட்ட சோதனை முதல் முயற்சியிலேயே வெற்றியடைந்ததாகக் கூறுகிறது. | ஒவ்வொரு வெளிப்புற ஒருங்கிணைப்புக்கும் இப்போது வெளிப்படையான **சரிபார்க்கப்படாத** நெறிமுறை/செயலாக்க வரம்பு உள்ளது. மூல விவரிப்புகள் கண்டறிதல் முடிவுகளோ, பாதுகாப்புச் சான்றிதழ்களோ, அளவிடப்பட்ட உற்பத்தித்திறன் ஆதாரமோ அல்ல. கிடைக்காத SQL வலைப்பதிவு மேற்கோளும் ஆதாரமற்ற நிகழ்வுக் குறிப்புகளும் நீக்கப்பட்டன. |

இவை ஆவணப்படுத்தல் மற்றும் மாதிரி மீளுருவாக்கம் தொடர்பான கண்டறிதல்கள். இந்தப் பதிவு
தனிப்பட்ட பாதிப்புத் தகவல்களை வெளியிடவில்லை; முழுமையான
பாதுகாப்பு மதிப்பீடு செய்ததாகவும் கூறவில்லை.

## ஆதாரங்களும் பதிப்புச் சரிபார்ப்புகளும்

அந்த [சமீபத்திய விவரக்குறிப்பு URL](https://modelcontextprotocol.io/specification/latest)
இந்த மதிப்பாய்வின்போது திசைதிருப்பப்பட்டது `2026-07-28.md` என்பதற்கு. அந்த
[பதிப்பிடப்பட்ட மாற்றப் பதிவு](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
நிலையற்ற கோரிக்கைகள், கண்டறிதல், முடிவு மெட்டாடேட்டா, தற்காலிகச் சேமிப்பு புலங்கள் மற்றும் சோதனைகளில் பயன்படுத்திய
பிழைக் குறியீட்டு மாற்றங்களை வரையறுக்கிறது.

அதிகாரப்பூர்வ Python SDK குறிச்சொல் `v2.3.0` GitHub-இன் Git குறிப்பு API வழியாகத் தீர்மானிக்கப்பட்டது
இந்த commit-க்கு `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
நிறுவப்பட்ட தொகுப்பு தெரிவித்த பதிப்பு `2.3.0`. பதிவு, prompt,
கண்டறிதல் மற்றும் பயன்பாட்டு மூல இணைப்புகள் [மாதிரி README-இல் உள்ளன](samples/python/README.md).
துறைசார் fixture-களும் சூத்திரமும் கற்பித்தலுக்காக உருவாக்கப்பட்ட அசல் குறியீடாகும்.

வெளிப்புறத் திறன் விவரிப்புகள் பின்வரும் வெளியீட்டாளர் ஆதாரங்களுடன் ஒப்பிட்டுச் சரிபார்க்கப்பட்டன:

| வெளியீட்டாளர் களஞ்சியம் | மதிப்பாய்வு செய்யப்பட்ட திருத்தம் | மூலம் |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [கோப்பகம்](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) மற்றும் [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [நீக்கல் அறிவிப்பு](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL மற்றும் Microsoft 365 Agents Toolkit பற்றிய விவரிப்புகள்
அவற்றின் செயலாக்கங்களை ஆய்வு செய்ததன் அடிப்படையில் அல்ல; Microsoft கோப்பகத்துக்குச் சொந்தமானவையாகக் குறிப்பிடப்பட்டுள்ளன.
பத்து வெளிப்புற ஒருங்கிணைப்புகளில் ஏதேனும் ஒன்றை இயக்கியதாகக் கூறப்படவில்லை.

## உள்ளூர் சரிபார்ப்புகளை மீண்டும் உருவாக்குதல்

PowerShell-இல் களஞ்சியத்தின் மூலக் கோப்பகத்திலிருந்து:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

பதிவுசெய்யப்பட்ட இயக்கத்தில், மெய்நிகர் சூழல் களஞ்சியத்தில் சேர்க்கப்படாமல், அமர்வு கலைப்பொருள்
சேமிப்பகத்தில் வைக்கப்பட்டது. கட்டளைகள் அந்தச் சூழலின் முழுமையான Python இயங்கக்கூடிய கோப்பைப் பயன்படுத்தின; மேலுள்ள சார்புப் பாதிப்பதிப்பு
அதற்கு இணையான பங்களிப்பாளர் பணிச்செயல்முறையாகும்.
மேலுள்ள ஒப்பீட்டு பாதிப்பதிப்பு பங்களிப்பாளர் பணிச்செயல்முறைக்குச் சமமானது.

| சோதனை | கவனிக்கப்பட்ட முடிவு |
| --- | --- |
| இயக்கநேரம் | Windows x64, CPython `3.13.17` |
| சார்புகளைப் புதிதாக மீட்டமைத்தல் | வெளியேற்றக் குறியீடு 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | வெளியேற்றக் குறியீடு 0; `No broken requirements found.` |
| Python தொகுத்தல் | வெளியேற்றக் குறியீடு 0 |
| Pytest | வெளியேற்றக் குறியீடு 0; `9 passed` |
| ஆவணப்படுத்தப்பட்ட கிளையண்ட் | வெளியேற்றக் குறியீடு 0; கீழே காணப்பட்ட புலங்கள் |
| Markdown lint | வெளியேற்றக் குறியீடு 0; CLI `0.24.2`, engine `0.42.2` |

கிளையண்டில் காணப்பட்ட புலங்கள் (முழு வெளியீடு அல்ல; ஒரு பகுதி):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

அந்த [ஒருங்கிணைப்புச் சோதனைகள்](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) பின்வருவனவற்றை நிறுவுகின்றன:

- தற்காலிகச் சேமிப்பு முடக்கப்பட்ட நிலையில் சேவையகத்திலிருந்து உண்மையான கண்டறிதல்; அதைத் தொடர்ந்து வகைசார்
  திறன் சரிபார்ப்புகள், கருவிகள், வளங்கள் மற்றும் prompts.
- இரு ஆதரவுத் தலைப்புகளும் மனித மதிப்பாய்வுக் குறியீடுகளும், நிலையான சுகாதார fixture-உம்,
  மற்றும் `"12.00"` எதிர்பார்க்கப்பட்ட இழப்பு முடிவும்.
- பூஜ்ஜிய/முழு இழப்பு வரம்புகள், அதிகபட்ச
  வெளிப்பாடு மற்றும் அரைச் சென்டில் half-up முழுமைப்படுத்தல் உள்ளிட்ட ஐந்து நிதி வரம்புச் சூழல்கள்.
- அறியப்படாதவற்றுக்கான வெளிப்படையான பிழைகள்/விடுபட்ட fixture வாதங்கள் மற்றும் பதினான்கு தவறான
  நிதி மதிப்புகள்; அவற்றில் முடிவிலா, எதிர்மறை, வரம்புக்கு வெளியான,
  அதிக துல்லியம், தவறான வகை, அறிவியல் குறியீடு மற்றும் இறுதி புதிய வரி உள்ளீடுகளும் அடங்கும்.
- விடுபட்ட வளத்திற்கான JSON-RPC `-32602`.
- முழுமையாக ஆவணப்படுத்தப்பட்ட கிளையண்ட் தனிச் செயல்முறையாக.
- மூல stdio கண்டறிதலும் பட்டியலிடுதலும் **தொடக்கப்படுத்தல் இன்றி**, தேவையான முடிவு
  மற்றும் தற்காலிகச் சேமிப்புப் புலங்கள், சேவையக அடையாள மெட்டாடேட்டா, ஆதரிக்கப்படாத பதிப்பு `-32022`.

மூலக் கோரிக்கைகள் உயர்நிலை கிளையண்டின் serialization-இலிருந்து தனித்தவை.
இது முழுமையான நெறிமுறை இணக்கச் சோதனை அல்ல.

## சுயாதீன Inspector CLI சரிபார்ப்பு

2026-12-03 அன்று, அதிகாரப்பூர்வ Inspector CLI பதிப்பைத் தெரிவித்தது `2.17.0` மேலும்
புதிய சேவையகத்தின் கருவிகளை வெற்றிகரமாகப் பட்டியலிட்டு அழைத்தது **நவீன** முறையில்.
படிக்க மட்டுமே கூடிய மூலக் குறியீட்டுச் செக்அவுட் சரிபார்க்கப்பட்ட இடம்
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js தெரிவித்தது `v26.14.0`. இது அந்த **மூலத்திலிருந்து கட்டமைக்கப்பட்ட CLI-க்கான ஆதாரம்**,
வெளியிடப்பட்ட npm தொகுப்பு, உலாவி UI அல்லது Inspector மரத்தின் தணிக்கைக்கானதல்ல.

இரண்டு செயலாக்கங்களும் பூஜ்ஜியத்துடன் வெளியேறின. `tools/list` மூன்று கருவிகளைத் திருப்பி அளித்தது:
`lookup_support_article`, `get_training_case`, மற்றும் `estimate_demo_expected_loss`.
அழைத்தபோது `estimate_demo_expected_loss` திருப்பி அளித்தது `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, மற்றும் `formula_version="demo-el-v1"`.

கீழுள்ள கட்டளைகள் மேலே உள்ள அதே Python சூழலைப் பயன்படுத்துகின்றன. அமைக்கவும் `$node` என
Node இயங்கக்கூடிய கோப்பை, `$inspector` மூலக் கட்டமைப்பின்
`clients\cli\build\index.js`என, மற்றும் `$artifacts` ஏற்கனவே உள்ள தனிப்பட்ட தற்காலிக
கோப்பகத்தை, அதில் `inspector-client.json` உடன் `{}`. கட்டமைப்பும் நிலையும்
வேறொரு பயனரின் Inspector கட்டமைப்பில் அல்ல; அந்தத் தற்காலிகக் கோப்பகத்திலேயே இருக்கும்.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` தசம உள்ளீடுகளை string-களாகப் பாதுகாக்கிறது;
விசை/மதிப்பு மாற்றத்தைச் சார்ந்திருக்காது. ஒவ்வொரு கட்டளையும் தனக்கென ஒரு stdio சேவையகச் செயல்முறையைத் தொடங்குகிறது.
பதிவுசெய்யப்பட்ட இயக்கத்தில் முழுமையான முடிவு JSON கோப்புகளும் அதற்குரிய
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, மற்றும்
`module07-inspector-loss.stderr.log` அமர்வு கலைப்பொருள் சேமிப்பகத்தில் சேமிக்கப்பட்டன. பகுக்கப்பட்ட
முடிவுகளில் சரியாக மூன்று கருவிகளும் வெற்றிகரமான, செயற்கையான
எதிர்பார்க்கப்பட்ட இழப்பு முடிவும் உள்ளனவா எனச் சரிபார்க்கப்பட்டது `"12.00"`.

இது உள்ளூர் சேவையகத்துக்கு மட்டுமே குறுக்கு-கிளையண்ட் ஆதாரத்தைச் சேர்க்கிறது. இது
வெளிப்புற ஒருங்கிணைப்புகள், HTTP, UI பணிச்செயல்முறைகள் அல்லது முழுமையான நெறிமுறை இணக்கத்தைச் சரிபார்க்கவில்லை.

## வரம்புகளும் தொடர்ச்சியான சரிபார்ப்பும்

**சரிபார்க்கப்படாதவை:** HTTP போக்குவரத்தும் தலைப்புகளும், தொலைநிலை OAuth/அங்கீகாரமும், மேக
பயன்படுத்தலும், உலாவிப் பணிச்செயல்முறைகளும், EHR/தரவுத்தள ஒருங்கிணைப்புகளும், வழங்குநர் அழைப்புகளும்,
மருத்துவச் செயல்திறனும், இடர் மாதிரியின் செல்லுபடித்தன்மையும், இணக்கமும், வெளிப்புறச் சேவையகப்
திருத்தங்களும், Windows அல்லாத இயக்கமும், CPython தவிர்ந்த பிற இயக்கநேரப் பதிப்புகளும்
`3.13.17`ஆகியவை. உள்ளூர் fixture சோதனைகளுக்கு இவற்றில் எதுவும் தேவையில்லை; எதுவும் சோதிக்கப்படவும் இல்லை.

சார்புகள் நேரடி பதிப்பு-குறிப்புகளாக உள்ளன; முழுமையான இடைநிலைப் பூட்டுக் கோப்பு அல்ல.
எதிர்காலத் தொகுப்புக் கிடைப்புக்கும் எதிர்காலச் சுத்தமான மீட்டமைப்புகளுக்கும் புதிய ஆதாரம் தேவை.
இந்தச் சோதனைகளில் தேர்ச்சி பெறுவது எதிர்காலப் புதுமையையோ பாதுகாப்பையோ நிறுவாது.

சரிபார்ப்பு ஒப்பந்தத்தில் அடங்குபவை `requirements-test.txt`, மேலுள்ள pytest
கட்டளை மற்றும் ஆவணப்படுத்தப்பட்ட கிளையண்ட் கட்டளை. இது
ஒருங்கிணைக்கும் மூல CI பொறுப்பாளரிடம் வழங்கப்பட்டது; இந்தத் தொகுதி-மட்டும் மாற்றம் மூலப் பணிச்செயல்முறைகளைத் திருத்தவில்லை
அல்லது அவை இயக்கப்பட்டதாகக் கூறவில்லை.

சாதாரண தானியக்க மறுமொழிபெயர்ப்பு தேவைப்படும் ஆங்கில மாற்றங்கள்:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, மற்றும்
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
இதன் கீழுள்ள கோப்புகள் `translations/` அல்லது `translated_images/` மாற்றப்படவில்லை.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->