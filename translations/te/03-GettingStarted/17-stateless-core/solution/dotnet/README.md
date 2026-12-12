# .NETతో స్థితిరహిత కోర్

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

నిజమైన డిస్కవరీ, ప్రతి అభ్యర్థనకు మెటాడేటా, స్పష్టమైన హ్యాండిల్స్, మరియు రెప్లికాల మధ్య
అధికారీకరణ. అమలు చేయడానికి ముందు [పాఠం మరియు స్థానిక గుర్తింపుకే పరిమితమైన హెచ్చరికను](../../README.md)
HTTP మోడ్‌ను ప్రారంభించండి.

## అవసరాలు మరియు సెటప్

ప్రామాణిక లైబ్రరీ టెస్ట్ రన్నర్ కోసం .NET SDK 10.0.404 మరియు Python 3.13.17 ఉపయోగించండి.
ఈ డైరెక్టరీలో:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` మరియు `ModelContextProtocol.AspNetCore` వీటిని ఈ వెర్షన్‌కు పిన్ చేశారు:
2.4.1, లక్ష్యంగా చేసుకుని `net10.0`. SDK మద్దతు కనీస వెర్షన్ 2.0.0; ఈ నమూనా దీనికంటే కొత్త రిపాజిటరీ లక్ష్యాన్ని ఉపయోగిస్తుంది.
కంపైలేషన్‌లో హెచ్చరికలను లోపాలుగా పరిగణిస్తారు.

## అమలు చేయండి

```powershell
dotnet run --no-build -- --client
```

ఆశించాల్సినవి `Discovered 2026-07-28`, రెండు టూల్ పేర్లు, మరియు ... కలిగిన ఫలితం `guide`.
క్లయెంట్ రివిజన్‌ను పిన్ చేసి, పాత విధానానికి తిరిగి వెళ్లకుండా నిజమైన డిస్కవరీని నిర్వహిస్తుంది.

HTTP కోసం, ఈ సర్వర్‌ను రన్‌లో ఉంచండి:

```powershell
dotnet run --no-build -- --http
```

మరో టెర్మినల్‌లో:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

... కలిగిన JSON ఫలితాన్ని ఆశించండి `guide`. సృష్టి మరియు
కొనసాగింపు వేర్వేరు రెప్లికాలను ఉపయోగిస్తాయని పరీక్షలు ధృవీకరిస్తాయి. Ctrl+Cతో సర్వర్‌ను ఆపండి.

## ధృవీకరించండి

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

ఐదు పరీక్షలు విజయవంతమయ్యాయని, రెండు టూల్స్ జాబితా అయ్యాయని ఆశించండి. పరీక్షలు వాటి
సొంత సర్వర్లను ప్రారంభించి ఆపుతాయి. API మూలం మరియు ఆధారాల పరిమితుల గురించి [పాఠంలో ఉంది](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->