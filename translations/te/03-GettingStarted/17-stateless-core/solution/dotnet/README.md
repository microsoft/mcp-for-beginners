# .NETతో స్టేట్‌లెస్ కోర్

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

నిజమైన అన్వేషణ, ప్రతి అభ్యర్థనకు సంబంధించిన మెటాడేటా, స్పష్టమైన హ్యాండిల్స్ మరియు ప్రతిరూపాల మధ్య
అధికారీకరణ. [పాఠం మరియు స్థానిక-మాత్రమే గుర్తింపు హెచ్చరిక](../../README.md)
ను HTTP మోడ్‌ను అమలు చేయడానికి ముందు చదవండి.

## ముందస్తు అవసరాలు మరియు సెటప్

ప్రామాణిక లైబ్రరీ టెస్ట్ రన్నర్ కోసం .NET SDK 10.0.404 మరియు Python 3.13.17 ఉపయోగించండి.
ఈ డైరెక్టరీలో:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` మరియు `ModelContextProtocol.AspNetCore` కు పిన్ చేయబడ్డాయి
2.4.1ను లక్ష్యంగా చేసుకుని, `net10.0`. SDK మద్దతు కనీస వెర్షన్ 2.0.0; ఈ నమూనా ఉపయోగించేది
రిపోజిటరీలోని మరింత కొత్త లక్ష్యాన్ని. సంకలనం హెచ్చరికలను లోపాలుగా పరిగణిస్తుంది.

## అమలు చేయండి

```powershell
dotnet run --no-build -- --client
```

ఇందులో `Discovered 2026-07-28`, రెండు టూల్ పేర్లు, అలాగే ఫలితంలో `guide`.
క్లయింట్ ఆ రివిజన్‌ను పిన్ చేసి, పాత పద్ధతికి తిరిగి వెళ్లకుండా నిజమైన అన్వేషణను నిర్వహిస్తుంది.

HTTP కోసం, ఈ సర్వర్‌ను నడుస్తూ ఉంచండి:

```powershell
dotnet run --no-build -- --http
```

మరొక టెర్మినల్‌లో:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

ఈ అంశాన్ని కలిగిన JSON ఫలితాన్ని ఆశించండి `guide`. సృష్టి మరియు
కొనసాగింపు వేర్వేరు ప్రతిరూపాలను ఉపయోగిస్తాయని పరీక్షలు నిర్ధారిస్తాయి. Ctrl+Cతో సర్వర్‌ను ఆపండి.

## ధృవీకరించండి

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

ఐదు పరీక్షలు విజయవంతమయ్యాయని, రెండు టూల్స్ జాబితా అయ్యాయని ఆశించండి. పరీక్షలు వాటి
సొంత సర్వర్‌లను ప్రారంభించి ఆపుతాయి. API మూలం మరియు ఆధారాల పరిమితుల గురించి [పాఠంలో](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->