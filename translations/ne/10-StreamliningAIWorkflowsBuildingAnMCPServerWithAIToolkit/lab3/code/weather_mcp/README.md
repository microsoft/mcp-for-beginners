# मौसम MCP सर्भर

टाइपयुक्त उपकरणहरू, स्रोतहरू र प्रम्प्टहरूबारे जान्नुहोस्।
यो पाठ्यांश लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython प्रयोग गर्नुहोस् **3.13.17**, MCP SDK **2.3.0**, वैकल्पिक debugpy **1.8.22**,
र वैकल्पिक Inspector **2.18.0**. मौसम डेटा एउटा निश्चित fixture हो,
प्रत्यक्ष पूर्वानुमान होइन; बाह्य मौसम खाताको आवश्यकता पर्दैन।

यो चलाउन मिल्ने सहायक सामग्री हो [Lab 3](../../README.md)उपकरणले कार्यान्वयन गर्छ
मौसम खोज, resource ले fixture को व्याख्या गर्छ, र prompt ले मोडेललाई
पुनः प्रयोग गर्न मिल्ने अनुरोध उपलब्ध गराउँछ।

## स्थापना र चलाउनुहोस्

PowerShell मा यो डाइरेक्टरीबाट:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

सर्भर चलिरहन दिनुहोस्। यसको endpoint हो `http://127.0.0.1:3001/mcp`.
यसको सट्टा stdio प्रयोग गर्न, चलाउनुहोस् `& $python .\src\__init__.py stdio` MCP
client मार्फत; stdout प्रोटोकल सन्देशहरूका लागि मात्र आरक्षित छ। काम सकिएपछि HTTP सर्भरलाई
Ctrl+C थिचेर रोक्नुहोस्।

uv का लागि, सेट गर्नुहोस् `UV_PROJECT_ENVIRONMENT` जस्तो छोटो, छुट्टै path मा
`$env:TEMP\mcp10-weather-uv`. कमिट गरिएको transitive resolution प्रयोग गर्न, चलाउनुहोस्
`uv sync --frozen --extra dev
--python 3.13.17`, त्यसपछि `uv run --frozen python src/__init__.py http`.
हेर्नुहोस् [module को setup र platform सम्बन्धी टिप्पणीहरू](../../../README.md#install-and-test-the-complete-module).

## सबै क्षमता अभ्यास गर्नुहोस्

पछ्याउनुहोस् [साझा Inspector setup](../../../inspector/README.md) बरु
पुरानो Inspector 2.0 dependency bundle स्थापना गर्ने। यो वैकल्पिक हो र
सर्भरको runtime dependencies को भाग होइन।

| सञ्चालन | इनपुट | अपेक्षित नतिजा |
| --- | --- | --- |
| `server/discover` | कुनै तर्क छैन | समावेश गर्छ `2026-07-28` र सर्भरको पहिचान |
| `tools/list` | कुनै तर्क छैन | `get_weather` इनपुट र आउटपुट स्किमासहित |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, र कृत्रिम-डेटा स्रोत |
| `resources/read` | `weather://guide` | fixture डेटाको व्याख्या गर्छ |
| `prompts/get` | `weather_report`, Seattle | कृत्रिम डेटासम्बन्धी सावधानी |

पढ्नुअघि resources र prompts सूचीबद्ध गर्नुहोस्। खाली स्थानहरूले
नतिजासहितको tool `isError: true`फिर्ता गर्छ; नभेटिएका resources का लागि JSON-RPC त्रुटि प्रयोग हुन्छ
`-32602`. SDK ले आवश्यक `resultType`, पहिचानसम्बन्धी मेटाडेटा, र
आफ्नै प्रोटोकल serialization नगरी cache संकेतहरू उपलब्ध गराउँछ।

Agent Builder का लागि, स्थानीय Streamable HTTP endpoint आफैँ थप्नुहोस् र
आफूलाई उपलब्ध deployment छान्नुहोस्। कुनै `.aitk` configuration वा स्वचालित
connection उपलब्ध गराइएको छैन। क्लाउडमा होस्ट गरिएको agent ले तपाईंको loopback सर्भरमा पहुँच गर्न सक्दैन।

## डिबग र परीक्षण

चलिरहेको listener रोक्नुहोस्, VS Code मा यो environment छान्नुहोस् र सुरु गर्नुहोस्:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Python Debugger लाई जोड्नुहोस् `127.0.0.1:5678`, breakpoint राख्नुहोस् `get_weather`,
र Inspector लाई छुट्टै जडान गर्नुहोस्। पहिलेबाट सेट गरिएको compound launch
profile छैन। स्वचालित प्रमाणीकरणका लागि, स्थापना गर्नुहोस्
[module-root test environment](../../../README.md#install-and-test-the-complete-module),
त्यसपछि module डाइरेक्टरीबाट चलाउनुहोस्:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

परीक्षणहरूले वास्तविक SDK मार्फत मौसम tool, resource र prompt जाँच्छन्।
दृश्य डिबग र Agent Builder जडानहरूका लागि अन्तरक्रियात्मक जाँच आवश्यक हुन्छ।

## HTTP सुरक्षित रूपमा कन्फिगर गर्नुहोस्

सेट गर्नुहोस् `PORT` सुरु गर्नुअघि अर्को port छान्न, र client URL अद्यावधिक गर्नुहोस्।
सर्भरले सम्बन्धित loopback Host मात्र स्वीकार गर्छ/Origin। यसमा
प्रमाणीकरण छैन: यसलाई tunnel मार्फत सार्वजनिक नगर्नुहोस् वा सार्वजनिक रूपमा bind नगर्नुहोस्।
उत्पादन परिवेशको authorization, TLS, isolation र प्रत्येक प्रयोगकर्ताका अनुमतिहरूबारे, हेर्नुहोस्
यो [deployment सीमा](../../../README.md#connect-and-deploy-safely).

## समस्या निवारण

- यदि port 3001 व्यस्त भएकाले listener सुरु हुन सक्दैन भने, अर्को
  सर्भर रोक्नुहोस् वा सेट गर्नुहोस् `PORT` र आफ्नो client URL अद्यावधिक गर्नुहोस्।
- यदि Inspector जडान हुन सक्दैन भने, सर्भर चलिरहेको छ कि छैन र तपाईंले
  loopback URL का लागि HTTP वा Python command का लागि stdio छानेको छ कि छैन जाँच्नुहोस्।
- यदि कुनै tool ले अवैध स्थान भएको बताउँछ भने, बढीमा
  120 अक्षरको खाली नभएको string दिनुहोस्। resource नभेटिनु प्रोटोकल त्रुटि हो, मौसम डेटा होइन।

फर्कनुहोस् [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->