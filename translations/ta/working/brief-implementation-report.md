# உற்பத்தி-நிலை இடைவெளி அறிக்கை: செயலாக்க அறிக்கை

இந்தப் பாடம் இலக்காகக் கொண்டது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**அறிக்கை தேதி:** 2026-12-05.
**சுருக்கம்:** "ஆரம்பநிலையாளர்களுக்கான MCP: தற்போதைய பாடநெறி உற்பத்திக்குத் தேவையானவற்றில் எங்கு குறைகிறது",
இதன்படி தணிக்கை செய்யப்பட்டது `063e064` நிலையான திருத்தம் 2026-07-28-க்கு எதிராக.
**கிளை அடிப்படை:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**வரம்பு:** தொகுதிகள் 00–12, மூல ஆவணங்கள் மற்றும் CI-இல் உள்ள ஆங்கில மூலங்கள். இதன் கீழ் உள்ள எந்தக் கோப்பும்
`translations/` அல்லது `translated_images/` திருத்தப்படவில்லை.

> [!NOTE]
> இந்த அறிக்கை, முரண்படும் இடங்களில்
> [2026-07-28 இடமாற்றப் பட்டியலில் உள்ள](mcp-2026-07-28-migration.md) திறந்த இடைவெளி தொடர்பான கூற்றுகளை
> மிஞ்சுகிறது. அந்தப் பட்டியல் தேதியிட்ட தணிக்கை வரலாறாக மாற்றமின்றி வைக்கப்பட்டுள்ளது.

## முடிவுகளை எப்படிப் படிப்பது

**காணாமல் இருந்த client/server நுழைவாயில் இப்போது செயல்படுத்தப்பட்டுள்ளது.** திட்ட மறுஒப்பீடு
டிசம்பர் 5 அன்று நடந்த ஆய்வில், அசல் நுழைவாயில் server-களை மட்டுமே சோதித்தது என்று கண்டறியப்பட்டது. தொடர்ந்து செய்யப்பட்ட மாற்றம்
தேவையான 32 upstream client சூழல்களையும் ஒரு எதிர்மறை client-ஐயும் சேர்க்கிறது; அவற்றின்
சான்றுகள் தக்கவைக்கப்பட்டுள்ளன. கற்பித்தல்/சோதனைப் பொருள்
அளவுகோல்களின்படி கீழுள்ள 36 அணி வரிசைகளும் OK; இது உற்பத்தித் தயார்நிலைக்கான சான்றிதழ் அல்ல. ஐந்து வழமையான
server தோல்விகள் சரிசெய்யப்பட்டன; **29 இன்னும் வெளிப்படையாக
பாடத்தின் வரம்பில் செயல்படுத்தப்படாதவை என அடிப்படை நிலையில் வைக்கப்பட்டுள்ளன**.

- **சோதிக்கப்பட்டது** என்பது, கீழுள்ள சூழலில் சரிபார்ப்புப் பதிவகத்தில் உள்ள ஒரு சோதனை அந்த நடத்தையைச் சோதித்து வெற்றியடைந்தது
  என்பதைக் குறிக்கும்.
- **கற்பிக்கப்பட்டது** என்பது, ஒரு பாடம் விதியை விளக்குகிறது; ஆனால் பாடநெறி எடுத்துக்காட்டில் அதற்கான
  செயல்படுத்தக்கூடிய மேற்பரப்பு இல்லை என்பதைக் குறிக்கும். காரணம் குறிப்பிடப்பட்டுள்ளது.
- **சரிபார்க்கப்படவில்லை** என்பது, காரணத்துடன் இயக்கப்படாத சோதனையைக் குறிக்கும்.
- இடைவெளி அணியில் உள்ள OK நிலை என்பது, சுருக்கம் பரிந்துரைத்த செயல்
  நிறைவேற்றப்பட்டு அதன் சோதனைப் பொருள் அல்லது சோதனை வெற்றியடைந்தது என்பதைக் குறிக்கும். பாடநெறியில் உள்ள ஒவ்வொரு
  செயலாக்கத்திற்கும் இது சான்றளிக்காது.

## சூழல்

| கருவி | பயன்படுத்திய பதிப்பு | களஞ்சிய இலக்கு |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (கட்டமைப்பு இயந்திரத்தில் கிடைக்கவில்லை; துல்லியமான patch-இல் சரிபார்க்கப்படவில்லை) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstream இணக்கத்தன்மை | `@modelcontextprotocol/conformance@0.2.0-alpha.12` இல் `c37eec8` | பார்க்கவும் [இணக்கத்தன்மை pin](#open-decisions-and-defaults) |

அனைத்து உள்ளூர் இயக்கங்களும் Windows 11-இல் செய்யப்பட்டன. தொகுப்புகளை மீட்டெடுக்க உள் mirror பயன்படுத்தப்பட்டது; ஆகவே
பொது npm அல்லது PyPI மீட்டெடுப்பு சரிபார்க்கப்படவில்லை.

மேலே உள்ள உள்ளூர் சூழல், இதிலிருந்து வேறுபட்டது
[கவனிக்கப்பட்ட GitHub Actions இயக்கங்கள்](#observed-github-actions). அந்த
[தேதியிட்ட தொலைநிலைப் பதிவுகள்](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
சான்றுகள் அல்லது கருவி அழைப்புகள் இன்றி அதே Python client-ஐப் பயன்படுத்தின.

## பிரிவு 10 மீளுருவாக்கம்

| கட்டளை | முடிவு |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 சோதனைகள் OK; localhost/127.0.0.1 Origin ஏற்றுக்கொள்ளப்படுவதும் வெளிப்புற Origin நிராகரிக்கப்படுவதும் உட்பட |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 சோதனைகள் OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 வெற்றிபெற்றன |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 வெற்றிபெற்றன |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 வெற்றிபெற்றன |

தொலைநிலைப் பார்வை மாற்றங்களுக்குப் பிறகு, ஐந்து கட்டளைகளும் டிசம்பர் 5 அன்று மீண்டும் இயக்கப்பட்டன.
loopback-Origin மாற்றத்திற்குப் பிறகு, 3.17 protocol சோதனைகளும் upstream
server இயக்கங்கள் இரண்டும் மீண்டும் இயக்கப்பட்டன: பாட server-இல் 29 அறியப்பட்ட, 0 எதிர்பாராத, 0 காலாவதியான
அடிப்படைச் சோதனைகள் உள்ளன; குறிப்புச் சோதனைப் பொருள் தேவையான 37 சூழல்களிலும்
அடிப்படை இல்லாமல் வெற்றியடைந்தது. விரிவாக்கப்பட்ட இடமாற்றத் தொகுப்பு தனியாக **25 சோதனைகளிலும்,
21 துணைச் சோதனைகளிலும்**; வெற்றியடைந்தது; அதன் ஐந்து பார்வைச் சோதனைகளும் loopback அல்லது உறையவைக்கப்பட்ட frames-ஐ மட்டுமே பயன்படுத்துகின்றன.

3.18 HTTP தயார்நிலை ஆய்வு, குளிர்ந்த முதல் இயக்கத்தில் இனி நேரம் முடிவதில்லை. இந்தத் திருத்தம்
இதில் உள்ளது [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
எந்த assertion-உம் தளர்த்தப்படவில்லை.

### எடுத்துக்காட்டு CI மற்றும் மொழித் தொகுப்புகள்

எடுத்துக்காட்டு இயக்கி [`samples_ci.py`](../../../.github/scripts/samples_ci.py)ஆகும்; இதை இயக்குவது
ஆகும் [`samples.json`](../../../.github/samples.json). அதன் சொந்த unit சோதனைகள் வெற்றியடைந்தன (55 OK;
தொலைநிலைப் பதிவு மாறும்போது offline இடமாற்றத் தொகுப்பைத் தேர்ந்தெடுப்பதும் உட்பட).
இவை ஒவ்வொரு தொகுப்பிற்கான முடிவுகள்; பாடநெறி முழுவதற்குமான வெற்றி விகிதம் அல்ல.

| சூழலமைப்பு | முடிவு | இயக்கப்படவில்லை; காரணம் |
| --- | --- | --- |
| npm (TypeScript) | வெற்றி | எதுவுமில்லை |
| pip (Python) | வெற்றி | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` சரிபார்க்கப்படவில்லை (AI Toolkit host தேவை). தொகுதி 05-இன் தொகுப்பு கட்டளை வெற்றியடைகிறது (33 வெற்றியடைந்தன), ஆனால் mirror பின்தங்கியிருப்பதால் அதன் CI நிறுவல் சரிபார்க்கப்படவில்லை `openai==3.61.0`, upstream Dependabot pin ஒன்று |
| NuGet (.NET) | வெற்றி | எதுவுமில்லை |
| Maven (Java) | வெற்றி | எதுவுமில்லை |
| Cargo (Rust) | வெற்றி | `03-llm-client` மற்றும் `06-http-streaming` HTTP server-க்கு C compiler தேவை `ring`/`aws-lc-sys`; இந்தக் கணினியில் சரிபார்க்கப்படவில்லை |
| Upstream இணக்கத்தன்மை | தொடர்ந்து செய்யப்பட்ட உள்ளூர் இயக்கங்கள்: தேவையான 32 client சூழல்களும் வெற்றியடைந்தன (402 சோதனைகள்); தேவையான 37 சோதனைப் பொருள்-server சூழல்களும் வெற்றியடைந்தன; எதிர்மறைக் கட்டுப்பாடுகள் இரண்டும் எதிர்பார்த்தபடியே தோல்வியடைந்தன; வழமையான server-இல் 29 அறியப்பட்ட, 0 எதிர்பாராத, 0 காலாவதியான தோல்விகள் உள்ளன | முந்தைய GitHub Actions இயக்கம் `def2bac38` server-களை மட்டுமே உள்ளடக்கியது; மேலும் 34 வழமையான தோல்விகளைக் கொண்டிருந்தது; இது தொடர்ந்து செய்யப்பட்ட மாற்றத்திற்குச் சான்றளிக்காது |

வெறும் `pytest` இல் உள்ள `05-AdvancedTopics` ஆய்வகக் கோப்புறைகளைச் சேகரிக்கப் பயன்படுத்தப்பட்டது
மீள்மீண்டும் தேடியபோது, அங்கு `client.py` மற்றும் `server.py` பெயர்கள் ஒன்றுடன் ஒன்று மோதின.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) இப்போது அதன் வரம்பை அதற்கு மட்டும் கட்டுப்படுத்துகிறது
தொகுதி தொகுப்புக்கு; இது CI கட்டளையுடன் பொருந்துகிறது. ஆய்வகங்கள் தங்களுக்கெனத் தனி
`unittest` கட்டளைகளைக் கொண்டுள்ளன.

### கவனிக்கப்பட்ட GitHub Actions

அந்த [இணக்கத்தன்மை இயக்கம்](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
வெற்றிகரமாக முடிந்தது **2026-12-05 அன்று 01:58:02 UTC-க்கு** இதற்காக
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. அதன் பதிவுகள் காட்டுவது:

- வழமையான server: அடிப்படையில் வைக்கப்பட்ட 34 அறியப்பட்ட தோல்விகள்; எதிர்பாராதவை 0; காலாவதியானவை 0.
- சோதனைப் பொருள் server: தேவையான எந்தச் சரிபார்ப்பும் தோல்வியடையவில்லை.
- எதிர்மறை சோதனைப் பொருள்: எதிர்பார்க்கப்பட்ட மூன்று பதிப்புச் சரிபார்ப்புகளிலும் மட்டும் exit 1.

அதே திருத்தத்திற்கான [எடுத்துக்காட்டு CI இயக்கம்](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
வெற்றிகரமாக முடிந்தது **2026-12-05 அன்று 02:08:12 UTC-க்கு**:
அனைத்து **58 பணிகளும்** வெற்றியடைந்தன (தேர்வு மற்றும் 57 எடுத்துக்காட்டுப் பணிகள்). இதில்
TypeScript auth சோதனைகள், wire இயக்கிகள், Python/.NET ஒப்பந்தங்கள் மற்றும் Java/Rust தொகுப்புகள் அடங்கும்.
workflow இயங்கியது `ubuntu-24.04`; புதிய offline தொலைநிலைப் பார்வைச் சோதனைகள் உட்பட, பாடம் 3.20-இன் ஐந்து மொழிப் பணிகளும்
வெற்றியடைந்தன. இவை workflow-பணி
முடிவுகள்; பாடநெறி முழுவதற்குமான சோதனை-வழக்கு வெற்றி விகிதம் அல்ல.

இந்த இயக்கங்கள் முந்தைய சான்றுகளை மிஞ்சுகின்றன `da9ffd081`, அறிக்கையின்
முன்னைய Linux சரிபார்ப்பு நிலுவையில் உள்ளது என்ற குறிப்பும் இதில் அடங்கும். இவை குறிப்பிடப்பட்ட திருத்தத்திற்கே சான்றளிக்கின்றன;
வரிசையில் காத்திருக்கும் பணியோ முந்தைய திருத்தத்தின் வெற்றியோ புதிய commit-க்கு சான்றல்ல.

### இணக்கத்தன்மை தொடர்ச்சி ஆய்வு, டிசம்பர் 5

புதிய [client நுழைவாயிலில்](../.github/conformance/README.md#sdk-client-and-negative-client)
தோல்வி அடிப்படை எதுவும் இல்லை. தேவையான 32 சூழல்களும் வெற்றியடைந்தன; இதில்
issuer-எதிர்மறைச் சூழல்கள், scope step-up, metadata, header mirroring மற்றும் MRTR ஆகியவை அடங்கும்.
கூடுதலாக உள்ள ஏழு தகவல் தரும் சூழல்கள், இந்த இயக்கியால் ஆதரிக்கப்படாதவை எனத் தெளிவாகக் குறிப்பிடப்பட்டுள்ளன; அவற்றின் upstream தோல்விகள் தனியாகத் தக்கவைக்கப்பட்டுள்ளன.
இந்த இயக்கியால் ஆதரிக்கப்படாதவை; அவற்றின் upstream தோல்விகள் தனியாகத் தக்கவைக்கப்பட்டுள்ளன.

metadata இல்லாத client, இதில்தான் தோல்வியடைகிறது
`request-metadata:sep-2575-client-populates-meta`. ஏழு இயக்கிச் சோதனைகள் காணாமல் போன முடிவுகள், எதிர்பாராத வெற்றிகள் மற்றும் தவறான தோல்விகளைச் சோதிக்கின்றன.
இரண்டு உண்மையான gateway சோதனைகள் சரிசெய்யப்பட்ட subscription stream மற்றும் identity metadata-ஐச் சோதிக்கின்றன. §10-இன் ஐந்து
கட்டளைகளும் மாற்றங்களுக்குப் பிறகும் பதிவுசெய்யப்பட்ட வெற்றி எண்ணிக்கைகளைத் தக்கவைத்துள்ளன.
கட்டளைகளும் மாற்றங்களுக்குப் பிறகும் பதிவுசெய்யப்பட்ட வெற்றி எண்ணிக்கைகளைத் தக்கவைத்துள்ளன.

buffer செய்யப்பட்ட listen பதில்களைச் சரிசெய்து, replica பதிப்பு metadata-ஐச் சேர்த்து,
3.17 HTTP மொழிப் பதிப்புகளில் loopback-மட்டும் உள்ள Origin-களை அனுமதித்ததால், வழமையான அடிப்படை 34-இலிருந்து 29 ஆகக் குறைந்தது.
3.17 HTTP மொழிப் பதிப்புகளில் loopback-மட்டும் உள்ள Origin-களை அனுமதித்ததால், வழமையான அடிப்படை 34-இலிருந்து 29 ஆகக் குறைந்தது.
மீதமுள்ள ஒவ்வொரு பதிவும் இவ்வாறு குறிக்கப்பட்டுள்ளது `not implemented in lesson scope`; அந்த
இரண்டு-கருவிக் கூடை எடுத்துக்காட்டு, upstream சோதனைப் பொருளின் அந்தத் திறன்களை வழங்கவில்லை.
தனியாக, முழுக் குறிப்புச் சோதனைப் பொருளும் அடிப்படை இல்லாமல் தேவையான 37 server சூழல்களிலும் வெற்றியடைகிறது.
அந்தச் சோதனைப் பொருள் முடிவு, பாட எடுத்துக்காட்டுக்குச் சான்றளிக்காது.

pin செய்யப்பட்ட `json-schema-ref-no-deref` client mock-க்கு வெளிப்படையாகத்
தேர்ந்தெடுக்கப்பட்ட பழைய lifecycle தேவை. அதன் வெற்றி, பாதுகாப்பான `$ref` கையாளுதலையே நிரூபிக்கிறது; ஜூலை wire ஆதரவை அல்ல.
மற்ற wire சான்றுகளுடன் அந்த விதிவிலக்கையும் இயக்கி பதிவு செய்கிறது.

## புதுப்பிக்கப்பட்ட இடைவெளி அணி

ஒவ்வொரு வரிசையும் அந்தப் பகுதியைப் பற்றிய சுருக்கத்தின் சொற்களைத் தக்கவைக்கிறது. சுருக்கத்தில் உள்ள வரி எண்கள்
தணிக்கை செய்யப்பட்ட commit-ஐக் குறிக்கின்றன.

| விவரக்குறிப்புப் பகுதி | முன்பு | இப்போது | சான்று | மீதமுள்ளவை அல்லது தடைகள் |
| --- | --- | --- | --- | --- |
| நவீன கோரிக்கை உறை மற்றும் பதிப்புப் பிழைகள் | OK | OK | குறிப்புகளுடன் கூடிய உறை [முதல் server-இல்](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) சரிபார்ப்புகள் `-32022` உடன் `supported`/`requested` | எதுவுமில்லை |
| client முதலில் கண்டறிய வேண்டுமா? | தவறு | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) இப்போது "இந்த client முதலில் கண்டறிகிறது" என்று கூறி, செல்லுபடியாகும் இரண்டு முதல் கோரிக்கைகளைக் காட்டுகிறது; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) அனுப்புகிறது `tools/list` ஐந்து மொழிகளிலும் முதல் நவீன கோரிக்கையாக | எதுவுமில்லை |
| அடையாளப் புலங்கள் மற்றும் அங்கீகாரம் | முரண்பாடு | OK | [Security](../02-Security/README.md) மற்றும் [Core Concepts](../01-CoreConcepts/README.md) ஒத்துப்போகின்றன: identity என்பது SHOULD; மேலும் எடுத்துக்காட்டுக்கான நடைமுறையாகும். [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | எதுவுமில்லை |
| Stdio இணக்கத்தன்மை மற்றும் fallback | மேலோட்டமானது | OK | உறையவைக்கப்பட்ட peers [பாடம் 3.20-இல்](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 சோதனைகள்; தொலைநிலைப் பார்வை பாதுகாப்புகளும் உட்பட) மேலும் TypeScript, C#, Rust மற்றும் Java பதிப்புகள். அனுமதிப் பிழைகள் fallback-இலிருந்து தனியாக வைக்கப்பட்டுள்ளன | தொலைநிலைப் பார்வைகள், hosted July ஆதரவுக்குச் சான்றளிக்காது |
| session-கள் இல்லை; server வழங்கும் handle-கள் | OK | OK | இதிலுள்ள "Claim ticket" சொற்றொடர் [3.17](../03-GettingStarted/17-stateless-core/README.md); அழைப்பாளர் A-வின் handle, அழைப்பாளர் B-க்கு மறுக்கப்படுகிறது [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | எதுவுமில்லை |
| தேவையான HTTP header-கள் மற்றும் காலாவதியான GET | OK | OK | எதிர்மறை header சூழல்கள் மீண்டும் பயன்படுத்தப்பட்டுள்ளன [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), இதில் `test_tools_list_without_mcp_name_passes` | எதுவுமில்லை |
| தனிப்பயன் அளவுரு mirroring மற்றும் gateway கொள்கை | மேலோட்டமானது | OK | [Gateway ஆய்வகம்](../05-AdvancedTopics/mcp-gateway-policy/README.md): ரகசியமற்றவற்றைக் குறிப்புகளுடன் `region`, செல்லுபடியாகும்/செல்லாத annotations, body பொருந்தாமை; Python (44 சோதனைகள்) மற்றும் [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | விருப்பத்தேர்வான APIM கொள்கை, நேரடி gateway-இல் பயன்படுத்தப்படவில்லை (சரிபார்க்கப்படவில்லை; கட்டண வளங்கள் இல்லை) |
| SSE பதில் கைவிடப்படுதல், மீள்முயற்சிகள் | மேலோட்டமானது | OK | Gateway-இல் கைவிடப்பட்ட பதில் சோதனைகள் (புதிய request ID, எழுதும் செயலை மீண்டும் செய்யாது); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [நிகழ்நேரத் தடங்கள்](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | நிகழ்நேரத் தடங்கள் நினைவகத்திலுள்ள போக்குவரத்துகளைப் பயன்படுத்துகின்றன |
| Subscriptions மற்றும் request notifications | மேலோட்டமானது | OK | [பாடம் 3.19](../03-GettingStarted/19-subscriptions/README.md): ack, filter, subscription ID, sever மற்றும் மீண்டும் listen செய்தல்; `test_graceful_close_then_relisten_and_refetch`; [wire recorder](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python மட்டும் |
| Cache புலங்கள் மற்றும் நிலையான tools வரிசை | OK | OK | 3.17 சரிபார்ப்புகள்; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | எதுவுமில்லை |
| தனிப்பட்ட cache, pagination, prompt-cache பொருளாதாரம் | மேலோட்டமானது | OK | [Caching ஆய்வகம்](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: cold/warm/காலாவதியான எண்ணிக்கைகள், வேறுபட்ட cursor-கள், அழைப்பாளர் மாற்றம், ஒரு `listChanged` invalidation; MRTR ஒருபோதும் cache செய்யப்படாது; prompt-prefix நிலைத்தன்மை தனியாக அளவிடப்படுகிறது); [TypeScript பதிப்பு](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Prompt-prefix நிலைத்தன்மை, provider cache hit-களாக அல்ல; bytes-ஆக அளவிடப்படுகிறது |
| வள மற்றும் ஒதுக்கப்பட்ட பிழைகள் | சரி | சரி | இதிலுள்ள பிழைகளுக்கான விரைவு குறிப்பு [2026-07-28 வழிகாட்டி](../01-CoreConcepts/mcp-2026-07-28.md) உள்ளடக்குவது `-32021`, பழைய சேவையகம் `-32002` மற்றும் ஒதுக்கப்பட்ட வரம்பு | எதுவுமில்லை |
| நீக்கப்பட்ட முறைகளும் காலாவதியான Logging-உம் | சரி | சரி | குறிப்புக் கார்டில் பதிவு நிலை குறிப்பு; `ping` மற்றும் `logging/setLevel` திரும்பும் `404` உடன் `-32601` இல் [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | எதுவுமில்லை |
| MCP தாவலில் தடமறிதல் பரவல் | மேலோட்டமானது | சரி | W3C `traceparent`/`tracestate`/`baggage` நுழைவாயில் சோதனைகளில் உறுதிப்படுத்தல்கள்; இரண்டு செயல்முறைகளுக்கு இடையிலான தொடர்புடைய தடங்கள் [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ஏற்றுமதி பின்தள அமைப்பு எதுவும் இயக்கப்படவில்லை |
| MRTR மற்றும் `resultType` | சரி | சரி | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) தெரியாத மதிப்பை நிராகரித்து, “இல்லாதது என்பது முழுமையானது” என்பதை முந்தைய சகாக்களுக்கு மட்டும் பொருந்துமாறு வரையறுக்கிறது | எதுவுமில்லை |
| URL-பயன்முறை கோரல் | மேலோட்டமானது | சரி | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): துல்லியமான இலக்கு, ஒப்புதல், முன்கூட்டியே பெறுதல் இல்லை, ஃப்ரேம்களில் ரகசியம் இல்லை, முடிவுக்கான மறுமுயற்சி, இல்லை `elicitation/complete`; Java இணைநிலை [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | உலாவி எதுவும் தொடங்கப்படாது; இலக்கு லூப்பேக் சோதனைச் சாதனம் |
| Roots/இணக்கத்தன்மைக் கருத்துகளாக Sampling | சரி | சரி | [3.14](../03-GettingStarted/14-sampling/README.md) அதன் URL மற்றும் திருப்பிவிடலைப் பேணுகிறது; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) வெளிப்படையான வாதங்களை முன்னிறுத்துகிறது; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) “ஒரு மாதிரியை நேரடியாக அழைக்கவும்” என்பது | எதுவுமில்லை |
| பொதுவான நீட்டிப்பு பேச்சுவார்த்தை | மேலோட்டமானது | சரி | நீட்டிப்புடன் மற்றும் இல்லாமல் ஒரே கோரிக்கை [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) இல் [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA ஆதரிக்காதபோது செயல்படும் மாற்று | எதுவுமில்லை |
| நீட்டிப்பு வெளியீட்டுக் கொள்கை | காலாவதியானது | சரி | Experimental, Beta மற்றும் Stable; மேலும் தொகுப்பு, கம்பி நெறிமுறை, ஹோஸ்ட் ஆதரவு ஆகியவை [2026-07-28 வழிகாட்டியில்](../01-CoreConcepts/mcp-2026-07-28.md) | எதுவுமில்லை |
| ஒத்திசைவற்ற Tasks | மேலோட்டமானது | சரி | [Tasks ஆய்வகம்](../05-AdvancedTopics/mcp-tasks/README.md): விருப்பத்தேர்வு, உடனடி மற்றும் task இடையிலான வேறுபாடு, மறுதொடக்கம், சீரற்ற இடைவெளியுடன் வாக்கெடுப்பு, `tasks/update`, இறுதி முடிவு, ரத்துசெய்யும் நோக்கம், தவறான அழைப்பாளர்; Python (21 சோதனைகள்) மற்றும் C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks விவரக்குறிப்பு இங்கு நிலைநிறுத்தப்பட்டுள்ளது `ext-tasks@cc9aaac`; TypeScript அல்லது Rust Tasks ஆய்வகம் இல்லை |
| MCP Apps | சரி | சரி | இதிலுள்ள UI இல்லாத ஹோஸ்ட் ஒப்பீடு [3.15](../03-GettingStarted/15-mcp-apps/README.md) | எதுவுமில்லை |
| நிறுவனத்தால் நிர்வகிக்கப்படும் அங்கீகாரமும் M2M நீட்டிப்பும் | இல்லை | சரி | [நிறுவன விருப்பப் பயிற்சி](../05-AdvancedTopics/mcp-enterprise-auth/README.md): ஏழு HTTP உரையாடல் பதிவுகள், Python (33 சோதனைகள்) மற்றும் TypeScript (13); மூன்று தனித்துவமான பயனர் குழுக்கள், தவறான பயனர் குழு நிராகரிப்பு, ஆதரவு இல்லாதபோது மாற்று செயல்பாடு | உள்ளூர் வழங்குநர்கள் மட்டும்: உண்மையான Entra மற்றும் Okta, SAML உறுதிப்படுத்தல்கள் மற்றும் சோதனைச் சாதனத்தின் `server/discover` சரிபார்க்கப்படவில்லை |
| Skills, Server Cards, Events | இல்லை | சரி | [ஒப்பீட்டுப் பக்கம்](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) நிலையும் தேதியும் சேர்த்து; இதில் ஒரு வரையறுக்கப்பட்ட விருப்பப் பயிற்சி [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 சோதனைகள்); கார்டு மற்றும் skill சோதனைகள் [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills ஹோஸ்ட் பக்கத்தில் மட்டும் சோதிக்கப்படுகின்றன |
| OAuth, வள மெட்டாடேட்டா, CIMD/DCR | சரி | சரி | பதிவுசெய்யும் வரிசை இதில் குறிப்பிடப்பட்டுள்ளது [பாதுகாப்பு](../02-Security/README.md); DCR மாற்றுச் செயல்பாட்டுச் சோதனை வைக்கப்பட்டுள்ளது | எதுவுமில்லை |
| RFC 9207 கலப்பு-அடையாளச் சோதனைகள் | சரி | சரி | பாடம் இணைப்பது `flow.test.ts` நிகழ்வையும் மூன்று வழங்குநர்களின் பெயர்களையும் | எதுவுமில்லை |
| Scopes மற்றும் படிநிலை உயர்வு | மேலோட்டமானது | சரி | Scopes-இன் ஒன்றியம், வரையறுக்கப்பட்ட மறுமுயற்சிகள், மறுப்பு ஏற்கெனவே உள்ள அணுகலைப் பேணுகிறது: நுழைவாயில் படிநிலை உயர்வுச் சோதனைகள் | PKCE உலாவி ஓட்டம் இல்லை (சரிபார்க்கப்படவில்லை) |
| புதுப்பிப்பு டோக்கன்களும் பாதை அடிப்படையிலான வழங்குநர் கண்டறிதலும் | மேலோட்டமானது | சரி | நிறுவனச் சோதனைகளில் பாதையுள்ள வழங்குநர் கண்டறிதல் வரிசையும் மறுக்கப்பட்ட புதுப்பிப்பு டோக்கனும்; இவை எதுவும் அணுகலை விரிவாக்குவதில்லை | எதுவுமில்லை |
| டோக்கன் கடத்தல், deputy, SSRF, கைப்பிடி திருட்டு | சரி | சரி | நவீன முனைப்புள்ளிகளுக்கான “நிலை-கைப்பிடி அபகரிப்பு” [பாதுகாப்பு](../02-Security/README.md) | எதுவுமில்லை |
| கருவி விஷமாக்கல், உட்செலுத்தப்பட்ட கருவி வெளியீடு, விநியோகச் சங்கிலி | மேலோட்டமானது | சரி | ஆஃப்லைன் தடுப்பு [கண்டறிதல்-மற்றும்-நம்புதல்](../06-CommunityContributions/discover-vs-trust/README.md): மாற்றப்பட்ட விளக்கத்திற்கு புதிய ஒப்புதல் தேவை; வெளியீடு தரவாகவே இருக்கும்; கருவி வடிவமைப்புச் சோதனைகள் | எதுவுமில்லை |
| பதிவேடு/கண்டறிதல்/வெளியீடு | மேலோட்டமானது | சரி | உள்ளூர் `server.json` நிலைநிறுத்தப்பட்ட schema-வுடன் சரிபார்க்கப்பட்டது; தொகுப்பு அடையாளமும் பெயர்வெளியும் ஒத்திசைக்கப்பட்டன; பொதுச் சமர்ப்பிப்பு இல்லை | எதுவுமில்லை |
| Inspector, ஒப்பந்தங்கள் மற்றும் பின்னடைவு | மேலோட்டமானது | சரி | [`conformance.yml`](../../../.github/workflows/conformance.yml) இப்போது SDK கிளையன்ட் தரப்பில் 32 கட்டாயச் சூழல்களும் சோதனைச் சேவையகத் தரப்பில் 37 கட்டாயச் சூழல்களும், தக்கவைக்கப்பட்ட wire பதிவுகளும், இரு பாத்திரங்களுக்குமான துல்லியமான தோல்வி எதிர்மறைக் கட்டுப்பாடுகளும் அடங்கும்; [தொடர் முடிவுகள்](#conformance-follow-up-december-5) | அதிகாரப்பூர்வ சேவையகத்தில் 29 சோதனைகள் இவ்வாறு குறிக்கப்பட்டுள்ளன `not implemented in lesson scope`; சோதனைச் சாதனத்தின் வெற்றிகரமான முடிவு அதற்குச் சான்றளிக்காது. ஒரு மேல்நிலை கிளையன்ட் mock வெளிப்படையாகப் பழையது; ஏழு தகவல் சார்ந்த சூழல்களை இந்த இயக்கி ஆதரிக்காது. Inspector 2.17.0 சரிபார்க்கப்படவில்லை |
| அளவாக்கம், serverless மற்றும் செலவு/தாமதம் | மேலோட்டமானது | சரி | [இரு பிரதிகளைக் கொண்ட ஆய்வகம்](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): தனித்தனி செயல்முறைகள், பகிரப்பட்ட சேமிப்பகம், மறுசுழற்சி செய்யப்பட்ட பிரதி, தாமதம் மற்றும் தொடர்புடைய தடங்கள் (7 சோதனைகள்) | ACA வெளியீடு விருப்பத் தேர்வுப் பயிற்சி; இயக்கப்படவில்லை (சரிபார்க்கப்படவில்லை; கட்டணமானது) |
| கருவி வடிவமைப்பும் கட்டமைக்கப்பட்ட முடிவுகளும் | மேலோட்டமானது | சரி | [கருவி வடிவமைப்பு](../08-BestPractices/tool-design/README.md) (37 சோதனைகள்): வரிசை மற்றும் ஒற்றை மதிப்பு வெளியீடுகள், schema தோல்வி, வரையறுக்கப்பட்ட சேர்க்கை, உள்ளூர் பயன்பாடு மட்டும் `$ref` | மாதிரியின் கருவித் தேர்வுக்கு நேரடி மாதிரி அல்ல, நிர்ணயிக்கப்பட்ட stub பயன்படுத்தப்படுகிறது |
| காலியான பக்கமாக்கல் சுட்டி | சரி | சரி | காலியான மற்றும் விடுபட்ட சுட்டிகள் தனித்தனியாகச் சோதிக்கப்பட்டுள்ளன [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | எதுவுமில்லை |
| நிரலாக்க மொழிகளுக்கு இடையிலான இடம்பெயர்வு | முரண்பாடானது | சரி | ஒன்று [பகிரப்பட்ட wire உரையாடல் பதிவு](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [அட்டைகள்](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ஒவ்வொரு மொழிக்கும்; [திறன் அட்டவணை](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) உடன் [தேதியிட்ட Learn பதிவுகள்](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) மற்றும் ஆதரிக்கப்படாத நவீன ஆய்வுக்கான எதிர்பார்க்கப்பட்ட முடிவு | Go மற்றும் Ruby ஆகியவை குறிப்புக் குறிப்புகள் மட்டுமே; Foundry ஹோஸ்ட் செய்யப்பட்ட திருத்தங்கள் இன்னும் சரிபார்க்கப்படவில்லை |
| பங்களிப்பாளர் வழிகாட்டலும் சான்றுகளின் புதுப்பித்த நிலையும் | காலாவதியானது | சரி | [AGENTS.md](../AGENTS.md) 00–12-ஐயும், C-இன்# 2.4.1 வரிசையையும், வெளிப்படையான மாற்றீட்டு விதியையும் பயன்படுத்துகிறது | எதுவுமில்லை |

## நெறிமுறை சார்ந்த சரிபார்ப்புப் பட்டியலின் உள்ளடக்கம்

| சரிபார்ப்புப் பட்டியல் உருப்படி | பாடம் | சோதனை | முடிவு |
| --- | --- | --- | --- |
| M1 அமர்வுகள் இல்லை; கைப்பிடிகள் அங்கீகாரம் அல்ல | [3.17](../03-GettingStarted/17-stateless-core/README.md), [பாதுகாப்பு](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (அழைப்பாளர் B, அழைப்பாளர் A-வின் கைப்பிடி அணுகலை மறுக்கிறது); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | சோதிக்கப்பட்டது |
| M2 initialize இல்லை; ஒவ்வொரு கோரிக்கைக்கும் `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [முதல் சேவையகம்](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | சோதிக்கப்பட்டது |
| M3 `server/discover`; stdio ஆய்வுச் சோதனை விதிகள் | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) மற்றும் துறைமுகங்கள் | சோதிக்கப்பட்டது |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | சோதிக்கப்பட்டது (Python) |
| M5 இல்லை `ping`/`logging/setLevel`; ஒவ்வொரு கோரிக்கைக்கும் `logLevel` | [2026-07-28 வழிகாட்டி](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | சோதிக்கப்பட்டது |
| M6 Tasks விருப்பத்தேர்வு; பெறுதல்/புதுப்பித்தல்/ரத்துசெய்தல் | [Tasks ஆய்வகம்](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | சோதிக்கப்பட்டது |
| M7 MRTR `input_required`, புதிய ID, மறைநிலை வரையறுக்கப்பட்ட நிலை | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | சோதிக்கப்பட்டது |
| M8 `resultType`; தெரியாதது நிராகரிக்கப்படும்; இல்லாதது பழைய சகாக்களுக்கு மட்டும் | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | சோதிக்கப்பட்டது |
| M9 SSE மீண்டும் தொடர்தல் இல்லை; புதிய ID; பயன்பாட்டு-நிலை மீள்நிகழ்வு பாதுகாப்பு | [நுழைவாயில் ஆய்வகம்](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | சோதிக்கப்பட்டது |
| m1 நீட்டிப்பு பேச்சுவார்த்தை | [Tasks ஆய்வகம்](../05-AdvancedTopics/mcp-tasks/README.md), [Beta விருப்பப் பயிற்சி](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | சோதிக்கப்பட்டது |
| m2 W3C தடமறிதல் விசைகள் `_meta` | [நுழைவாயில் ஆய்வகம்](../05-AdvancedTopics/mcp-gateway-policy/README.md), [இரு பிரதிகள்](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | சோதிக்கப்பட்டது |
| m3 நிர்ணயிக்கப்பட்ட `tools/list` வரிசை | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | சோதிக்கப்பட்டது |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; நற்சான்றுகள் அல்ல | [நுழைவாயில் ஆய்வகம்](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | சோதிக்கப்பட்டது |
| m5 `ttlMs`/`cacheScope`; தனிப்பட்ட தற்காலிகச் சேமிப்புகள்; TTL என்பது வாக்கெடுப்பு அல்ல | [தற்காலிகச் சேமிப்பு ஆய்வகம்](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | சோதிக்கப்பட்டது |
| m6 விடுபட்ட வளம் `-32602`; பழையதை ஏற்றுக்கொள் `-32002` | [2026-07-28 வழிகாட்டி](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` சோதிக்கப்பட்டது; ஏற்றுக்கொள்வது `-32002` கற்பிக்கப்படுகிறது (பழைய வள சேவையகச் சோதனைச் சாதனம் இல்லை) |
| m7 RFC 9207 `iss` | [பாதுகாப்பு](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; நிறுவனச் சோதனைகள் | சோதிக்கப்பட்டது |
| m8 DCR `application_type` | [பாதுகாப்பு](../02-Security/README.md), [நிறுவன உரையாடல் பதிவு 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR சோதனை; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | சோதிக்கப்பட்டது |
| m9 வழங்குநரைக் கொண்டு குறியிடப்பட்ட நற்சான்றுகள் | [பாதுகாப்பு](../02-Security/README.md) | `flow.test.ts`; நிறுவன Python மற்றும் TypeScript சோதனைகள் | சோதிக்கப்பட்டது |
| m10 JSON Schema 2020-12; எந்த JSON மதிப்பும்; நெட்வொர்க் இல்லை `$ref`; வரம்பிட்ட சேர்க்கை | [கருவி வடிவமைப்பு](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 வெளியீட்டுத் திட்டச் சோதனைகள் | சோதிக்கப்பட்டது |
| m11 இல்லை `elicitation/complete`; உணர்திறன் உள்ளீட்டுக்கான URL முறை | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | சோதிக்கப்பட்டது |
| m12 பிழை ஒதுக்கீடு | [2026-07-28 வழிகாட்டி](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` நுழைவாயில், `-32021` பணிகள், `-32022` 3.17 | சோதிக்கப்பட்டது; "ஒருபோதும் வெளியிடாதே `-32002` அல்லது `-32042`" என்று கற்பிக்கப்படுகிறது |
| D1 வேர்கள், மாதிரி எடுத்தல், நெறிமுறைப் பதிவேடு | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | மாற்றீடுகள் சோதிக்கப்பட்டன: இதில் வெளிப்படையான கையாளி மறுப்பு `test_advanced.py`; ஒவ்வொரு கோரிக்கைக்கும் `logLevel` இல் [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | மாற்றீடுகள் சோதிக்கப்பட்டன; 2027-07-28 தகுதித் தேதி கற்பிக்கப்படுகிறது, அகற்றப்படும் என்ற வாக்குறுதி அல்ல |
| D2 பழைய HTTP+SSE | [2026-07-28 வழிகாட்டி](../01-CoreConcepts/mcp-2026-07-28.md) | மரபுவழி வெற்று `404` இல் `05-AdvancedTopics/tests/conftest.py` | சோதிக்கப்பட்டது |
| D3 மாதிரி எடுத்தல் `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | எதுவுமில்லை | கற்பிக்கப்படுவது: தற்போதைய மாதிரி எதுவும் Sampling-ஐ அனுப்புவதில்லை |
| D4 DCR இணக்கத்தன்மைக்கு மட்டும் | [பாதுகாப்பு](../02-Security/README.md) | DCR மாற்று வழிச் சோதனை தக்கவைக்கப்பட்டது | சோதிக்கப்பட்டது |
| PR 2710 எண் வரம்புகள் | [2026-07-28 வழிகாட்டி](../01-CoreConcepts/mcp-2026-07-28.md) | எதுவுமில்லை | கற்பிக்கப்படுவது: இயக்கநேர வெளிப்பரப்பு இல்லாத ஸ்கீமா உருவாக்கி திருத்தம் |
| SEP-2596 வாழ்க்கைச் சுழற்சி, SEP-1850 செயல்முறை | [2026-07-28 வழிகாட்டி](../01-CoreConcepts/mcp-2026-07-28.md) | எதுவுமில்லை | RPC-களாக அல்ல, செயல்முறையாகக் கற்பிக்கப்படுகிறது |
| SEP-2207 புதுப்பிப்பு டோக்கன்கள் | [நிறுவனத் தேர்வுப் பாடம்](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | புதுப்பிப்பு டோக்கன் சோதனை நிராகரிக்கப்பட்டது | சோதிக்கப்பட்டது |
| SEP-2350 வரம்புச் சேர்த்தல் | [நுழைவாயில் ஆய்வகம்](../05-AdvancedTopics/mcp-gateway-policy/README.md) | அனுமதி உயர்த்தல் சோதனைகள் | சோதிக்கப்பட்டது |
| SEP-2351 AS மெட்டாடேட்டா வரிசை | [நிறுவனத் தேர்வுப் பாடம்](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | பாதையுடன் கூடிய வழங்குநர் சோதனை | சோதிக்கப்பட்டது |
| PR 2463 பட்டியல் = அங்கீகரிக்கப்பட்ட தொகுப்பு; காலியாக இருக்கலாம் | [2026-07-28 வழிகாட்டி](../01-CoreConcepts/mcp-2026-07-28.md), [தற்காலிகச் சேமிப்பு ஆய்வகம்](../04-PracticalImplementation/caching/README.md) | அழைப்பாளர் மாற்றம் `test_caching.py` | கற்பிக்கப்படுகிறது; ஒவ்வொரு அழைப்பாளருக்குமான பட்டியல்கள் சோதிக்கப்படுகின்றன; காலியான அங்கீகரிக்கப்பட்ட பட்டியல் சோதிக்கப்படுவதில்லை |
| பக்கமாக்கல்: காலியான கர்சர், ஒரு வரம்பு, சீரற்ற/பின்வாங்கல் | [பக்கமாக்கல்](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | சோதிக்கப்பட்டது |
| ரத்துசெய்தல் மற்றும் HTTP கட்டமைப்பு | [நெறிமுறை அம்சங்கள்](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` காலியானது) | சோதிக்கப்பட்டது |
| SSE இணைப்புத் தொடர்வுகள், `X-Accel-Buffering: no` | [நெறிமுறை அம்சங்கள்](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | சோதிக்கப்பட்டது |
| stdio ஆயுட்காலம், பணிநிறுத்தம், கோரிக்கை-ID தனித்தன்மை | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [நிகழ்நேரம்](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin-மூடல் சோதனைகள்; கோரிக்கை-ID சோதனை [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | சோதிக்கப்பட்டது |
| படிவங்களில் ரகசியங்கள் இல்லை; Roots அமல்படுத்துவதில்லை; completions 100 என வரையறுக்கப்பட்டுள்ளன | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | சட்டகத்திலுள்ள ரகசியச் சோதனைகள் `test_url_mode.py` | படிவங்கள் சோதிக்கப்பட்டன; 100 வரம்பு கற்பிக்கப்படுகிறது (பாடத்தின் எந்த மாதிரியும் completion-ஐச் செயல்படுத்துவதில்லை) |
| SEP-2484 என்பது SEP நுழைவாயில் | [Conformance README](../.github/conformance/README.md) | எதுவுமில்லை | கற்பிக்கப்படுகிறது |
| நீட்டிப்பு: Apps (நிலையானது) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ஏற்கெனவே உள்ள Apps host திட்டம் | UI இல்லாத host-உடனான ஒப்பீட்டுடன் கற்பிக்கப்படுகிறது |
| நீட்டிப்பு: EMA, Client Credentials (நிலையானது) | [நிறுவனத் தேர்வுப் பாடம்](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | சோதிக்கப்பட்டது (உள்ளூர் வழங்குநர்கள்) |
| நீட்டிப்பு: Tasks (பீட்டா) | [Tasks ஆய்வகம்](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` என்பது பணி ID; ரத்துசெய்தல் நிறைவு அல்ல | சோதிக்கப்பட்டது |
| நீட்டிப்பு: Skills, Server Cards, Events (பீட்டா) | [ஒப்பீட்டுப் பக்கம்](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | சோதிக்கப்பட்டது (தேர்வுப் பாடம்) |
| நீட்டிப்பு: சோதனைநிலை | [ஒப்பீட்டுப் பக்கம்](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | எதுவுமில்லை | கற்பிக்கப்படுவது: திருத்தப் பதிப்புகளைப் பின் செய்; தேர்வுப் பாடங்கள் மட்டும் |

## மாற்றங்களின் சுருக்கம்

| சுருக்கப் பிரிவு | உருப்படி | என்ன மாறியது | கோப்புகள் | சோதனைகள் | முடிவு |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | இடைவெளி 1: தனிப்பட்ட தற்காலிகச் சேமிப்பு | இரண்டு முதன்மைக் கணக்குகள் கொண்ட cache client; ஒன்று `listChanged` செல்லாததாக்கல்; MRTR ஒருபோதும் cache செய்யப்படாது | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | தேர்ச்சி |
| §1, §6.2 | இடைவெளி 2: கேட்டு மீட்டெடுத்தல் | பதிவு செய்யப்பட்ட இரண்டு stream-கள், மீண்டும் கேட்பது, செயல்பாட்டு விசை ஆகியவற்றுடன் பாடம் 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | தேர்ச்சி |
| §1, §6.3 | இடைவெளி 3: நீடித்த Tasks | Python மற்றும் C மொழிகளில் Tasks ஆய்வகம்# (2.4.1 Tasks தொகுப்பு) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | தேர்ச்சி |
| §1, §6.5 | இடைவெளி 4: நுழைவாயில் | `x-mcp-header` பிரதிபலிப்பு, அங்கீகரிக்கப்பட்ட கொள்கை, அனுமதி உயர்த்தல் மற்றும் W3C தடமறிதல் | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | தேர்ச்சி |
| §1, §6.7 | இடைவெளி 5: இடம்பெயர்வு நுழைவாயில் | ஐந்து மொழிகளில் உறையவைக்கப்பட்ட இணை முனைகளுடன் பாடம் 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | தேர்ச்சி |
| §2 | SDK இடம்பெயர்வு அட்டைகள் | TypeScript, Python, C#, Rust மற்றும் Java அட்டைகள்; Go/Ruby குறிப்பு; அடுக்கு மற்றும் கருவிக் குறிப்புகள் | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | பாடம் 3.20 தொகுப்புகள் | தேர்ச்சி |
| §2, §4 | C# 2.4.1 | பின்னடைவு சோதனைகளுக்குப் பிறகு pin-கள் 2.4.0 இலிருந்து மாற்றப்பட்டன; Tasks தொகுப்பு சேர்க்கப்பட்டது | `.csproj` modules 03–05-இல் உள்ள கோப்புகள் | NuGet தொகுப்புகள் | தேர்ச்சி |
| §3 | இடைவெளி அட்டவணை வரிசைகள் | எஞ்சிய குறிப்புகளுடன் இப்போது அனைத்து 36 வரிசைகளும் OK | பார்க்கவும் [இடைவெளி அட்டவணை](#updated-gap-matrix) | பட்டியலிட்டபடி | தேர்ச்சி |
| §4 | 3.18 தயார்நிலை ஆய்வு | ஆய்வு உண்மையான பதிலுக்காகக் காத்திருக்கிறது; எந்த உறுதிப்படுத்தலும் தளர்த்தப்படவில்லை | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 இயக்கம் | தேர்ச்சி |
| §4 | Java மற்றும் Rust ஒத்திசைவு | மையம் மட்டும் கொண்ட Java 3.17/3.18 fixture-களும் Java 3.20 பழைய-இணை முனை port-உம்; Discover தேர்வுடன் Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven மற்றும் Cargo தொகுப்புகள் | தேர்ச்சி |
| §4 | Hosted தொடர்பான எச்சரிக்கைகள் | Hosted endpoint-இன் revision உறுதிப்படுத்தப்படவில்லை என Foundry பக்கங்கள் தெரிவிக்கின்றன | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | எதுவுமில்லை (உரை) | முடிந்தது |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | பழைய வழிசெலுத்தல் பெயர்கள் நீக்கப்பட்டன; URL-கள் வைக்கப்பட்டன; வாழ்க்கைச் சுழற்சி வாக்கியங்கள் மறுஎழுதப்பட்டன | பாடத்தின் README கோப்புகள் | எதுவுமில்லை (உரை) | முடிந்தது |
| §5 | நிகழ்நேரமும் துணைச் செயல்முறைகளும் | "பிறகு மீண்டும் கேள்", "மாறும்போது தெரிவி", "எப்படி நடக்கிறது என்று தெரிவி" ஆகியவை அருகருகே; ஒவ்வொன்றுக்கும் ஒரு தோல்வித் தடம் | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | தேர்ச்சி |
| §6.4 | URL-முறை ஒப்புதல் | படிவம் எதிர் URL முறை, துல்லியமான இலக்கு, ஒப்புதல், முன்கூட்டியே பெறாமை, முடிவுக்கான மறுமுயற்சி | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | தேர்ச்சி |
| §6.6 | Discover என்பது நம்பிக்கை அல்ல | Registry, Server Cards, `server/discover` மற்றும் `tools/list` ஒப்பிடப்பட்டன; உள்ளூர் `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | தேர்ச்சி |
| §6.8 | நிறுவனத் தேர்வுப் பாடம் | பயனர் ஒப்படைப்பு, M2M, EMA ID-JAG, மூன்று பார்வையாளர்கள், மாற்று வழி | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | தேர்ச்சி |
| §6.9 | இரண்டு பிரதிகள் | தனி செயல்முறைகள், பகிரப்பட்ட சேமிப்பு, மறுசுழற்சி செய்யப்பட்ட பிரதி, தாமதம் மற்றும் தடங்கள் | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | தேர்ச்சி; ACA சரிபார்க்கப்படவில்லை |
| §3 | கருவி வடிவமைப்பு | கட்டமைக்கப்பட்ட முடிவுகளும் ஸ்கீமா பாதுகாப்பும் | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | தேர்ச்சி |
| §3 | பீட்டா நீட்டிப்புகள் | நிலை-குறிக்கப்பட்ட ஒப்பீடும் ஒரு Events தேர்வுப் பாடமும் | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | தேர்ச்சி |
| §3, §7 | Conformance நுழைவாயில் | pin செய்யப்பட்ட client மற்றும் server தொகுப்புகள்; எதிர்மறைக் கட்டுப்பாடுகள்; streaming/அடையாளம்/canonical server-இல் origin திருத்தம் | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [நுழைவாயில்](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 client காட்சிகள், 37 fixture-server காட்சிகள், இரு எதிர்மறைக் கட்டுப்பாடுகள் மற்றும் நுழைவாயில் பின்னடைவு சோதனைகள் | Fixture சுத்தமாகத் தேர்ச்சி பெறுகிறது; பாட மாதிரியில் தெளிவாக வரையறுக்கப்பட்ட 29 அடிப்படைச் சோதனைகள் தக்கவைக்கப்பட்டுள்ளன |
| §7 பின்னர் | தேதியிட்ட தொலைநிலைப் பார்வைகள் | ஜூலை மாதத்தில் மறுக்கப்பட்ட discovery ஆய்வையும், சுயமாகத் தேர்ந்தெடுக்கப்பட்ட பழைய இணைப்பு 2025-06-18-ஐ பேச்சுவார்த்தை செய்ததையும் பதிவு செய்தது; சான்றுகளோ கருவி அழைப்புகளோ இல்லை | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | ஐந்து `RemoteObservationTests` 25 சோதனைகள் கொண்ட இடம்பெயர்வு தொகுப்பில்; உள்ளூர் இணை முனைகளும் தக்கவைக்கப்பட்ட சட்டகங்களும் மட்டுமே | தேர்ச்சி; ஜூலை மாதத் தொலைநிலை ஆதரவு இருப்பதாகக் கூறவில்லை |
| §8 | கவரேஜ் | ஒவ்வொரு சரிபார்ப்புப் பட்டியல் உருப்படியும் வரைபடமிடப்பட்டது | பார்க்கவும் [கவரேஜ்](#coverage-of-the-normative-checklist) | பட்டியலிட்டபடி | முடிந்தது |
| §0.7 | பங்களிப்பாளர் வழிகாட்டுதல் | 00–12 வரம்பு, தேதியிட்ட SDK அட்டவணை, மாற்றீட்டு விதி | [AGENTS.md](../AGENTS.md), [மாற்றப் பதிவு](../changelog.md) | எதுவுமில்லை (உரை) | முடிந்தது |
| §10 | தொகுப்பு திருத்தம் | வெற்று `pytest` module 05-இல், அந்த module-இன் தொகுப்பை மட்டுமே இயக்குகிறது | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 தேர்ச்சி | தேர்ச்சி |

## முடிந்தது என்பதற்கான வழித்தட வரையறைகள்

| கட்டம் | முடிந்தது என்பதற்கான வரையறை | நிலை |
| --- | --- | --- |
| இப்போது | கற்றோர் பாதையில் பொதுவான handshake அல்லது முதல் அழைப்பு குறித்த கூற்று இல்லை | நிறைவேற்றப்பட்டது: Inspector மற்றும் client பாடங்கள் மறுஎழுதப்பட்டன; பகிரப்பட்ட transcript அனுப்புவது `tools/list` முதலில் |
| இப்போது | முதன்மைக் கணக்குகளுக்கிடையே விசைகள் பகிரப்பட்டால் cache சோதனை தோல்வியடைகிறது | நிறைவேற்றப்பட்டது: `test_caching.py` பிரிவாக்கம் மற்றும் அழைப்பாளர்-மாற்றச் சோதனைகள் |
| இப்போது | CI துல்லியமான upstream பதிப்பு, revision மற்றும் காட்சியைக் குறிப்பிடுகிறது; எதிர்மறை fixture வேலை தோல்வியடையச் செய்கிறது | நிறைவேற்றப்பட்டது: `conformance.yml` பதிப்பு, revision மற்றும் தேவைகளின் தொகுப்பைப் pin செய்கிறது; `broken_server.py` தோல்வியடைகிறது `sep-2575`. [GitHub Actions சான்று](#observed-github-actions) குறிப்பிடப்பட்ட revision-இல் |
| இப்போது | .NET திருத்தம் மதிப்பாய்வு செய்யப்பட்டது | நிறைவு: 2.4.1 மதிப்பாய்வு செய்யப்பட்டு pin-கள் புதுப்பிக்கப்பட்டன |
| அடுத்து | இரண்டு தனித்தனி ஓட்டங்கள் பதிவு செய்யப்பட்டன | நிறைவு: 3.19 wire recorder |
| அடுத்து | client மறுதொடக்கம் ஆனாலும் பணி தொடர்கிறது; opt-in இல்லையெனில் Tasks பயன்படுத்தப்படாது | நிறைவு: `test_tasks.py` |
| அடுத்து | தலைப்பு/உள்ளடக்க ஒற்றுமையும் அடையாளமும் சரிபார்க்கப்பட்டன | நிறைவு: gateway சோதனைகள் |
| அடுத்து | எந்தச் சோதனைக்கும் production credentials தேவையில்லை | நிறைவு: உள்ளூர் issuers, loopback peers மற்றும் உறையவைக்கப்பட்ட தரவு மட்டுமே |
| பின்னர் | ஒவ்வொரு cell-க்கும் ஆதாரம் அல்லது UNVERIFIED காரணத்துடன் திறன் அட்டவணை | நிறைவு: [திறன் அட்டவணை](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| பின்னர் | தேதியிட்ட தொலைநிலை அவதானிப்புகள் | பொது Learn endpoint-க்கு நிறைவு: [UTC தேதியிட்ட frames மற்றும் மறுஉருவாக்கம்](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) எதிர்பார்த்தபடி ஆதரிக்கப்படாத July probe-ஐ 2025-06-18 catalog-இலிருந்து தனியாகப் பிரிக்கவும். Foundry மற்றும் ஊடாடும் hosts இன்னும் UNVERIFIED |
| பின்னர் | வெளியீட்டுக்குப் பிறகு Beta extensions மற்றும் March 2027 இலக்கை மீண்டும் சரிபார்க்கவும் | brief கோரியபடி, tag செய்யப்பட்ட stable revision கிடைக்கும் வரை ஒத்திவைக்கப்பட்டது |

### செயலாக்க ஏற்பு ஒருங்கிணைப்பு

Now கட்டத்துக்கான server smoke gate என்பது §3 பரிந்துரையின் முழுமையான அம்சமாக இருக்கவில்லை. இந்த
தொடர்பணி, சூழ்நிலைக்கேற்ற SDK client, தேவையான 32 client
சூழல்களும், தனி client CI பணியும், சேமிக்கப்பட்ட முடிவுகளும் ஆகியவற்றை வழங்குகிறது. இந்த
[இணக்க வரம்புகள்](../.github/conformance/README.md#read-the-results-with-care)
முழு fixture கவரேஜையும் canonical basket server-ஐயும் இன்னும் தனித்தனியாகக் காட்டுகின்றன; மேலும்
ஆதரிக்கப்படாத தகவல் சார்ந்த சூழல்களையும் கட்டாயத் தோல்விகளையும் வேறுபடுத்துகின்றன.

முன்பு திறந்திருந்த செயலாக்கப் பதிவுகள், அவற்றின் commit-கள்
மற்றும் இயக்கச் சான்றுகளுடன் ஒப்பிட்டு ஒருங்கிணைக்கப்பட்டன. பயனரின் கோரிக்கையின்படி மொழிபெயர்ப்பு கண்காணிப்பு விலக்கப்பட்டுள்ளது,
ஏனெனில் மொழிபெயர்ப்புகள் தானாக உருவாக்கப்படுகின்றன.

## திறந்த முடிவுகளும் இயல்புநிலைகளும்

பராமரிப்பாளர்கள் இந்த இயல்புநிலைகளை உறுதிப்படுத்த வேண்டும்.

1. **கட்டாய இயங்குதன்மை வாயில்:** Python மற்றும் TypeScript. canonical
   இணக்க இலக்கு lesson 3.17 Python server ஆகும்.
2. **உத்தரவாதமளிக்கப்படும் விரிவாக்கங்கள்:** Apps (நிலையானவை) மற்றும் Tasks (Beta). மற்ற அனைத்தும்
   விருப்பத் தேர்வாகும்.
3. **கட்டண cloud deployment:** விருப்பத் தேர்வு; மதிப்பிடப்படும் விளைவு அல்ல.
4. **ஒவ்வொரு cell-க்கும் உத்தரவாதம் இல்லை:** Java-வின் extension வரம்புகள், இரண்டு hosted
   எச்சரிக்கைகள் மற்றும் விடுபட்ட Go module ஆகியவை திறன் அட்டவணையில் குறிப்பிடப்பட்டுள்ளன.
5. **இணக்க pin:** brief-இல் v0.1.16 குறிப்பிடப்பட்டிருந்தது; அது July
   தேவைகளின் தொகுப்புக்கு முந்தையது. வாயில் pin செய்கிறது `0.2.0-alpha.12` இல் `c37eec8` உடன்
   `--requirements 2026-07-28`. July தொகுப்பை உள்ளடக்கிய முதல் நிலையான வெளியீட்டால் இதை மாற்றவும்.
   அதை உள்ளடக்கியதாக இருக்க வேண்டும்.

### பராமரிப்பாளர் குறிப்புகள்

- TypeScript, C# மற்றும் Rust `Auto` மீண்டும் செல்கின்றன `initialize` stdio-க்கு
  `-32010`பிறகு. இந்த ஆய்வகங்கள் அந்தத் தரமிறக்கத்தைத் தடுக்கின்றன; இந்தப் பாதுகாப்பு ஒரு பயிற்சி மட்டுமே,
  விவரக்குறுதி விதி அல்ல. இதுவரை upstream issue எதுவும் பதிவு செய்யப்படவில்லை.
- சில lockfiles-இல் உள்ளக npm proxy `resolved` URL-களில் தோன்றுகிறது.
- Aspire மற்றும் Foundry எடுத்துக்காட்டுகள் இன்னும் பழைய MCP packages-ஐ மறைமுகமாகப் பெறுகின்றன.
- `openai==3.61.0` (upstream Dependabot pin ஒன்று) build இயந்திரத்தின்
  mirror-இல் இல்லை; module 05-இன் CI நிறுவலை உள்ளூரில் மீண்டும் இயக்க முடியவில்லை.
- markdownlint (இயல்புநிலை விதிகள்) அடிப்படை
  commit-ஐ ஒப்பிடுகையில், வரி நீளத்தைத் தவிர புதிய விதி மீறல்கள் எதையும் காட்டவில்லை; (MD013 என்பது ஏற்கெனவே இருந்த அடிப்படை விதி) மேலும் MD034 ஒன்று
  `08-BestPractices/tool-design/README.md`இல். அந்தத் தனித்த மின்னஞ்சல் முகவரி வேண்டுமென்றே அப்படியே வைக்கப்பட்டுள்ளது:
  `test_lesson_readme_lists_every_fixture_request` README
  ஒவ்வொரு fixture கோரிக்கையையும் அப்படியே கொண்டிருப்பதைச் சரிபார்க்கிறது.

## UNVERIFIED உருப்படிகள்

| உருப்படி | காரணம் |
| --- | --- |
| Python 3.13.17-இல் உள்ளூர் Windows இயக்கங்கள் | உள்ளூரில் 3.13.14 மட்டுமே கிடைத்தது; கவனிக்கப்பட்ட Linux workflow, 3.13.17-க்கு அமைக்கப்பட்டுள்ளது |
| பொது npm மற்றும் PyPI மீட்டெடுப்புகள் | மீட்டெடுப்புகள் உள்ளக mirror-ஐப் பயன்படுத்தின |
| Client வாயிலின் தகவல் சார்ந்த சூழல்கள் | செயல்படுத்தப்படாத ஏழு extension-களுக்குப் பிந்தைய/வெளியீட்டு நிகழ்வுகள் ஆதரிக்கப்படாதவையாகப் பாதுகாக்கப்பட்டுள்ளன; July-க்கான மதிப்பீட்டில் சேர்க்கப்படவில்லை. தேவையான சூழல்கள் சோதிக்கப்படுகின்றன |
| Inspector 2.17.0 | ஊடாடும் உலாவி அமர்வு தேவை |
| APIM policy | செயல்படுத்தப்படவில்லை; கட்டண gateway தேவைப்படும் |
| ACA இரண்டு-replica deployment | விருப்பமான கட்டணத் தேர்வு |
| உண்மையான Entra அல்லது Okta, SAML, PKCE browser flow | வடிவமைப்பின்படி உள்ளூர் issuers மட்டுமே |
| C compiler தேவைப்படும் உள்ளூர் Windows Rust எடுத்துக்காட்டுகள் | உள்ளூர் கணினியில் compiler இல்லை; குறிப்பிடப்பட்ட revision-இல் அவற்றின் sample CI பணிகள் Linux-இல் வெற்றிகரமாக இயங்கின |
| Module 10 AI Toolkit host ஒருங்கிணைப்பு | அதன் offline sample CI பணி வெற்றிகரமாக இயங்கியது; ஆனால் அது உண்மையான AI Toolkit host-ஐச் சோதிப்பதில்லை |
| Foundry hosted revision-களும் ஊடாடும்-host இயங்குதன்மையும் | தேதியிட்ட தொலைநிலை அவதானிப்பு, பொது Learn endpoint மற்றும் Python SDK client-ஐ மட்டுமே உள்ளடக்குகிறது; tenant endpoint, உண்மையான credential, Inspector அல்லது VS Code எதுவும் பயன்படுத்தப்படவில்லை |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` உண்மையான peer-இலிருந்து | தொகுப்பு SDK-ஐ நேரடியாகப் பயன்படுத்துகிறது; அந்தப் பிழைகளை எந்த உறையவைக்கப்பட்ட peer-உம் அனுப்புவதில்லை, எனவே அவற்றை stub transport கையாள்கிறது |
| இதற்கு அப்பாற்பட்ட Tasks விவரக்குறிப்பு `ext-tasks@cc9aaac` | Beta extension மாறக்கூடும் |
| TypeScript அல்லது Rust Tasks; Rust 3.18; Python அல்லாத subscriptions | brief-இல் தேவைப்படும் மொழிகளுக்கு வெளியே |

## மொழிபெயர்ப்புத் தொடர்ச் செயல்

பயனரின் கோரிக்கையின்படி விலக்கப்பட்டுள்ளது: மொழிபெயர்ப்புகள் தானாக உருவாக்கப்படுகின்றன.
மொழிபெயர்க்கப்பட்ட கோப்புகளோ மொழிபெயர்ப்பு உள்ளமைவோ மாற்றப்படவில்லை.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->