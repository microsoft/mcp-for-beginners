# Python मा बहु-राउन्ड-ट्रिप इनपुट

यो पाठ लक्षित छ [MCP विनिर्देशन 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

फिर्ता गर्न सिक्नुहोस् `input_required`, अवस्था सुरक्षित राख्नुहोस्, प्रयोगकर्ताको निर्णय लिनुहोस्, र
ठ्याक्कै अवस्थाको प्रतिध्वनिसहित पुनः प्रयास गर्नुहोस्। पाठको
[पहिचान र पुनःप्लेब्याकका सीमाहरू](../../README.md#protect-continuation-state).

## पूर्वापेक्षा र सेटअप

Python 3.13.17 प्रयोग गर्नुहोस्। यो डाइरेक्टरीमा:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS मा/Linux मा, सक्रिय गर्नुहोस् `source .venv/bin/activate` यसको सट्टा।
संस्करणहरू MCP SDK 2.3.0, Uvicorn 0.54.0, र httpx2 2.17.0 मा निश्चित छन्।
SDK को न्यूनतम समर्थित संस्करण 2.0.0 हो; यो नमुनाले नयाँ repository लक्ष्य प्रयोग गर्छ।

## चलाउनुहोस्

```powershell
python -W error client.py
```

अपेक्षा गर्नुहोस् `input_required: original request has ended`. टाइप गर्नुहोस् `brief` जब
प्रविष्ट गर्न भनिन्छ, त्यसपछि अपेक्षा गर्नुहोस् `complete: brief note about MCP`। यससँग दोहोर्याउनुहोस् `decline`
वा `cancel`; कुनै नोट नदेखिनु अपेक्षित छ। क्लाइन्टले कहिल्यै स्वचालित रूपमा सहमति दिँदैन।

HTTP का लागि, यो सर्भर चलिरहने दिनुहोस्:

```powershell
python -W error server.py --http
```

उही वातावरण भएको अर्को टर्मिनलमा:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

अन्तरक्रिया उस्तै हुन्छ। Ctrl+C थिचेर सर्भर रोक्नुहोस्।

## URL-मोड प्रयोगशाला चलाउनुहोस्

`url_server.py` उपलब्ध गराउँछ `demo_forecast`, जसले
आफ्नै loopback पृष्ठमा बनावटी API कुञ्जी सङ्कलन गर्छ। `url_client.py` ठ्याक्कै URL देखाउँछ, खोल्नुअघि सोध्छ
ब्राउजर खोल्छ, URL आफैँले कहिल्यै ल्याउँदैन, र नतिजाका लागि मूल कल पुनः प्रयास गर्छ
। पहिले
[पाठको चरण-दर-चरण व्याख्या](../../README.md#ask-in-the-browser-without-exposing-credentials)
पढ्नुहोस्।

```powershell
python -W error url_client.py
```

टाइप गर्नुहोस् `open`, पृष्ठमा यस रूपमा साइन इन गर्नुहोस् `local-process`, अनि यस्तो कुञ्जी प्रविष्ट गर्नुहोस्
`demo-key-12345`, त्यसपछि टर्मिनलमा Enter थिच्नुहोस्। अपेक्षा गर्नुहोस्
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
टाइप गर्नुहोस् `decline` हेर्न यसको सट्टा
`error: decline: the demo service isn't connected, so no forecast was fetched`.
थप्नुहोस् `--no-browser` ब्राउजर खोल्नुको सट्टा URL प्रिन्ट गर्न।

HTTP का लागि, `python -W error url_server.py --http` चलिरहन दिनुहोस्, त्यसपछि चलाउनुहोस्:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

पृष्ठमा यस रूपमा साइन इन गर्नुहोस् `local-alice`, यो क्लाइन्टले पठाउने पहिचान।

दुवै क्लाइन्टले नचिनेको `resultType` लाई पूर्ण भएको ठान्नुको सट्टा अस्वीकार गर्छन्
; हेर्नुहोस्
[कारबाही गर्नुअघि resultType जाँच गर्नुहोस्](../../README.md#check-resulttype-before-you-act).

## प्रमाणित गर्नुहोस्

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

पाँचवटा प्रोटोकल परीक्षण सफल हुने अपेक्षा गर्नुहोस्, `Ran 27 tests` सहित `OK` URL-मोडका लागि
र `resultType` परीक्षणहरू, अनि `preview_note` उपकरण। परीक्षणहरूले आफ्नै सर्भरहरू सुरु र बन्द गर्छन्
र सुरु हुनुअघि प्रत्येक HTTP सर्भरले जवाफ दिने प्रतीक्षा गर्छन्।
Inspector ले खोजीको जाँच गर्छ; SDK क्लाइन्ट परीक्षणहरूले पूरा राउन्ड-ट्रिपको परीक्षण गर्छन्।
हेर्नुहोस् [API स्रोतहरू र प्रमाण](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->