# .NETతో బహుళ రౌండ్ల ఇన్‌పుట్

ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

నేర్చుకోండి `InputRequiredException`, సమయ పరిమితి గల రక్షిత స్థితి, మరియు SDK
నిజమైన వినియోగదారు నిర్ణయాన్ని అడిగే elicitation హ్యాండ్లర్. చదవండి
[గుర్తింపు మరియు రీప్లే సరిహద్దులు](../../README.md#protect-continuation-state).

## ముందస్తు అవసరాలు మరియు సెటప్

ప్రామాణిక లైబ్రరీ టెస్ట్ రన్నర్ కోసం .NET SDK 10.0.404 మరియు Python 3.13.17 ఉపయోగించండి.
ఈ డైరెక్టరీలో:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` మరియు `ModelContextProtocol.AspNetCore` వీటిని
2.4.1కు పిన్ చేసి, లక్ష్యంగా చేసుకునేది `net10.0`. SDK మద్దతు కనీస వెర్షన్ 2.0.0; ఈ ఉదాహరణలో ఉపయోగించేది
కొత్త రిపాజిటరీ లక్ష్యం. కంపైలేషన్‌లో హెచ్చరికలను లోపాలుగా పరిగణిస్తారు.

## నడపండి

```powershell
dotnet run --no-build -- --client
```

ఆశించండి `input_required: original request has ended`. టైప్ చేయండి `brief` అని అడిగినప్పుడు
ఆపై ఆశించండి `complete: brief note about MCP`తో మళ్లీ ప్రయత్నించండి `decline`
లేదా `cancel`; ఎలాంటి గమనిక ఉండదని ఆశించండి. హ్యాండ్లర్ తిరిగి ఇచ్చిన తర్వాత మాత్రమే SDK స్థితిని ప్రతిధ్వనించి మళ్లీ ప్రయత్నిస్తుంది
వినియోగదారు నిర్ణయాన్ని.

HTTP కోసం, ఈ సర్వర్‌ను నడుస్తూనే ఉంచండి:

```powershell
dotnet run --no-build -- --http
```

మరొక టెర్మినల్‌లో:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

పరస్పర చర్య అదే విధంగా ఉంటుంది. Ctrl+Cతో సర్వర్‌ను ఆపండి.

## ధృవీకరించండి

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

ఐదు పరీక్షలు విజయవంతమవుతాయని, అలాగే `preview_note` టూల్ ఉంటుందని ఆశించండి. పరీక్షలు వాటి స్వంత సర్వర్‌లను ప్రారంభించి ఆపుతాయి.
వాటి స్వంత సర్వర్‌లు. Inspector డిస్కవరీని తనిఖీ చేస్తుంది; SDK క్లయింట్ పరీక్షలు పూర్తి రౌండ్ ట్రిప్‌ను పరీక్షిస్తాయి. చూడండి
చూడండి [API సోర్స్‌లు మరియు ఆధారాలు](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->