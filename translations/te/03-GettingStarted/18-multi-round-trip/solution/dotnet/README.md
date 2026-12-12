# .NETతో బహుళ రౌండ్-ట్రిప్ ఇన్‌పుట్

ఈ పాఠం [MCP స్పెసిఫికేషన్ 2026-07-28ను లక్ష్యంగా చేసుకుంటుంది](https://modelcontextprotocol.io/specification/2026-07-28).

నేర్చుకోండి `InputRequiredException`, సమయ పరిమితి గల రక్షిత స్థితి, మరియు ఒక SDK
నిజమైన వినియోగదారు నిర్ణయాన్ని అడిగే elicitation హ్యాండ్లర్. గుర్తింపు మరియు రీప్లే సరిహద్దుల గురించి చదవండి
[గుర్తింపు మరియు రీప్లే సరిహద్దులు](../../README.md#protect-continuation-state).

## ముందస్తు అవసరాలు మరియు సెటప్

.NET SDK 10.0.404 మరియు Python 3.13.17లను ప్రామాణిక లైబ్రరీ టెస్ట్ రన్నర్ కోసం ఉపయోగించండి.
ఈ డైరెక్టరీలో:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` మరియు `ModelContextProtocol.AspNetCore` వీటిని ఈ వెర్షన్‌కు పిన్ చేశారు
2.4.1 వెర్షన్‌కు, లక్ష్యంగా చేసుకుని `net10.0`. SDK మద్దతు కనీస వెర్షన్ 2.0.0; ఈ నమూనా ఉపయోగించేది
రిపాజిటరీలోని మరింత కొత్త లక్ష్యాన్ని. కంపైలేషన్‌లో హెచ్చరికలను లోపాలుగా పరిగణిస్తారు.

## నడపండి

```powershell
dotnet run --no-build -- --client
```

ఆశించండి `input_required: original request has ended`. టైప్ చేయండి `brief` అని
ప్రాంప్ట్ చేసినప్పుడు, ఆపై ఆశించండి `complete: brief note about MCP`దీనితో మళ్లీ ప్రయత్నించండి `decline`
లేదా `cancel`; ఎలాంటి గమనిక రాదని ఆశించండి. SDK స్థితిని తిరిగి చూపించి, హ్యాండ్లర్
వినియోగదారు నిర్ణయాన్ని తిరిగి ఇచ్చిన తర్వాత మాత్రమే మళ్లీ ప్రయత్నిస్తుంది.

HTTP కోసం, ఈ సర్వర్‌ను నడుస్తూనే ఉంచండి:

```powershell
dotnet run --no-build -- --http
```

మరో టెర్మినల్‌లో:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

పరస్పర చర్య ఇదే విధంగా ఉంటుంది. Ctrl+Cతో సర్వర్‌ను ఆపండి.

## ధృవీకరించండి

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

ఐదు పరీక్షలు ఉత్తీర్ణమవుతాయని, అలాగే `preview_note` సాధనాన్ని ఆశించండి. పరీక్షలు వాటి స్వంత సర్వర్‌లను ప్రారంభించి ఆపుతాయి.
Inspector డిస్కవరీని తనిఖీ చేస్తుంది; SDK క్లయింట్ పరీక్షలు పూర్తి రౌండ్-ట్రిప్‌ను పరీక్షిస్తాయి. చూడండి
పూర్తి రౌండ్-ట్రిప్. చూడండి [API మూలాలు మరియు ఆధారాలు](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->