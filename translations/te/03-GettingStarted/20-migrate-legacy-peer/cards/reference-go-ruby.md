# Go మరియు Ruby సూచన గమనికలు

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఇవి సూచన గమనికలు, ట్రాక్ కాదు. కోర్సులో Go లేదా Ruby
పరిష్కారం లేదు, కాబట్టి ఉమ్మడి ట్రాన్స్‌క్రిప్ట్‌తో పరీక్షించడానికి ఇక్కడ ఏమీ లేదు. ప్రతి
గమనిక వలస బృందం సాధారణంగా అడిగే ఒక ప్రశ్నకు సమాధానం ఇస్తుంది, దానికి సమాధానమిచ్చే
విడుదలకు లింక్‌తో.

> [!NOTE]
> **ధృవీకరించబడలేదు:** ఈ ల్యాబ్ కోసం Go లేదా Ruby ఇన్‌స్టాల్ చేయబడలేదు లేదా నడపబడలేదు. దిగువన ఉన్న ప్రతి
> ప్రకటన లింక్ చేసిన ట్యాగ్ చేసిన సోర్స్ మరియు విడుదల గమనికల నుంచి
> ఉటంకించబడింది లేదా భావానువాదం చేయబడింది.

## Go 1.9.0: స్థితిసంబంధ HTTP నిశ్శబ్దంగా దిగువ సంస్కరణకు ఒప్పందం కుదుర్చుకుంటుంది

Go SDK 1.9.0 అనేది బగ్ పరిష్కారాలు మరియు దృఢీకరణ విడుదల. దాని
[విడుదల గమనికలు](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
ఇలా చెబుతున్నాయి, “ఇది కొత్త ప్రోటోకాల్ సంచికను జోడించదు: `2026-07-28` అత్యంత కొత్త సంస్కరణగా మిగిలింది
SDK చర్చల ద్వారా ఒప్పందం చేసుకునేది”. 2026-07-28కు మద్దతు
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
లో వచ్చింది, ఆ విడుదల తనిఖీ చేయాల్సిన సెట్టింగ్ పేరును చెబుతుంది:

> స్ట్రీమబుల్ HTTP ట్రాన్స్‌పోర్ట్ ప్రోటోకాల్ సంస్కరణలోని అభ్యర్థనలను అంగీకరిస్తుంది
> `2026-07-28` ఉన్నప్పుడే `StreamableHTTPOptions.Stateless = true`. మీకు కావాలంటే
> HTTP ద్వారా కొత్త ప్రోటోకాల్‌ను అందుబాటులో ఉంచడానికి, సెట్ చేయండి `Stateless = true`; మీరు
> స్థితిసంబంధ సెషన్‌లను కొనసాగించాలనుకుంటే, మీ క్లయింట్లు దిగువ సంస్కరణకు చర్చలు జరిపి `2025-11-25`.

ఫీల్డ్ `Stateless bool` పై `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0లో L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
దాని వ్యాఖ్య దీన్ని సెషన్‌లేని MCPతో అనుసంధానిస్తుంది
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)).
స్థితిలేని మోడ్‌లో, హ్యాండ్లర్ కేవలం `POST`ను మాత్రమే అంగీకరిస్తుంది, మరియు `GET` మరియు `DELETE` పొందుతాయి
`405 Method Not Allowed` (L157, L414-423).

**ఈ ల్యాబ్‌కు దీని ప్రాముఖ్యత.** స్థితిసంబంధ Go సర్వర్ ఆధునిక
క్లయింట్‌ను విఫలం చేయదు. అది సమాధానం ఇస్తుంది, క్లయింట్ 2025-11-25 సంస్కరణకు చేరుతుంది. Python SDK 2.3.0లో ఈ సందర్భానికి ఒక వ్యాఖ్య కూడా
ఉంది: ఇలా సమాధానం ఇచ్చే సర్వర్ `server/discover` కానీ
ఆధునిక సంస్కరణను ప్రకటించదు (“go-sdk యొక్క స్థితిసంబంధ streamable డిఫాల్ట్
ఇలా చేస్తుంది”) తిరిగి వెళ్లే `initialize` ప్రత్యామ్నాయాన్ని (`mcp/client/_probe.py` L104-111)పొందుతుంది. అదే
ఈ ల్యాబ్‌లోని `require_modern()` రక్షణ పట్టుకునే నిశ్శబ్ద దిగువ సంస్కరణకు మార్పు. మీరు
Go HTTP సర్వర్‌ను వలస చేస్తే, సెట్ చేయండి `Stateless = true` మరియు ట్రేస్‌ను తనిఖీ చేయండి; కేవలం
బిల్డ్‌ను.

## Ruby 1.13.0: ఒకటి కంటే ఎక్కువ ప్రాసెస్‌ల కోసం subscription bus

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
ప్లగ్ చేయగల subscription bus‌ను జోడిస్తుంది
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)).
ఇది పరిష్కరించే సమస్య స్కేలింగ్‌కు సంబంధించినది: ఒక `subscriptions/listen` స్ట్రీమ్
దాన్ని అంగీకరించిన ప్రాసెస్‌లోనే ఉంటుంది, కాబట్టి మరొక వర్కర్ లేదా
రిప్లికా ప్రచురించిన మార్పు దానికి చేరదు. PR దీన్ని “ఆధునిక లైఫ్‌సైకిల్‌లో మిగిలి ఉన్న ఏకైక
ప్రాసెస్‌ల మధ్య స్థితి భాగం” అని పేర్కొంటుంది.

- Streamable HTTP ట్రాన్స్‌పోర్ట్‌కు bus‌ను ఈ `subscription_bus:`
  కీవర్డ్‌తో పంపండి
  ([`streamable_http_transport.rb` v1.13.0లో L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  దీనికి స్పందించాలి `publish` మరియు `subscribe`, లేకపోతే ట్రాన్స్‌పోర్ట్
  `ArgumentError` (L380-382).
- డిఫాల్ట్ `MCP::Server::SubscriptionBus` ప్రాసెస్‌లోనే ఉంటుంది
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- ఈ [సబ్‌స్క్రిప్షన్‌ల మార్గదర్శిని](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  Redis ఆధారిత bus‌ను ఉదాహరణగా చూపిస్తుంది. SDKతో broker adapter ఏదీ పంపిణీ చేయబడదు.

**Python‌తో పోల్చండి.** ఈ
[సబ్‌స్క్రిప్షన్‌ల పాఠం](../../19-subscriptions/README.md) Python యొక్క
`InMemorySubscriptionBus` ను ఉపయోగిస్తుంది మరియు లోడ్ బ్యాలెన్సర్ వెనుక ఉన్న రిప్లికాలకు
ఒక `SubscriptionBus` ఉమ్మడి publish-subscribe సేవతో ఆధారితమైనది అవసరమని పేర్కొంటుంది. Ruby PR
Python యొక్క `SubscriptionBus` మరియు TypeScript యొక్క
`ServerEventBus`తరహాలో అదే అనుసంధాన బిందువును పోర్ట్ చేస్తామని చెబుతుంది. ఈ మూడింటిలోనూ రూపకల్పన ప్రశ్న ఒకటే: ఏ
ప్రాసెస్ స్ట్రీమ్‌ను కలిగి ఉంటుంది, వేరే చోట చేసిన మార్పు దానికి ఎలా చేరుతుంది?

## టియర్‌లు ఫీచర్ హామీలు కావు

ఈ [SDK జాబితాలో](https://modelcontextprotocol.io/docs/sdk), Go మరియు Ruby
రెండూ Tier 1. ఈ [SDK టియర్‌ల పేజీ](https://modelcontextprotocol.io/community/sdk-tiers)
Tasks వంటి ప్రోటోకాల్ పొడిగింపులు “ఏ టియర్‌కూ తప్పనిసరి కావు” అని చెబుతుంది. మీకు అవసరమైన ఫీచర్ కోసం
ప్రతి విడుదల గమనికలను తనిఖీ చేయండి.

కు తిరిగి వెళ్లండి [పాఠం అవలోకనం](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->