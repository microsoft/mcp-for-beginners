# Go మరియు Ruby సూచన గమనికలు

> ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఇవి సూచన గమనికలు, పాఠ్యక్రమం కాదు. ఈ కోర్సులో Go లేదా Ruby
పరిష్కారం లేదు, కాబట్టి షేర్ చేసిన ట్రాన్స్‌క్రిప్ట్‌తో పరీక్షించడానికి ఇక్కడ ఏమీ లేదు. ప్రతి
గమనిక, మైగ్రేషన్ బృందం సాధారణంగా అడిగే ఒక ప్రశ్నకు సమాధానమిస్తుంది; దానికి సమాధానం ఇచ్చే
రిలీజ్‌కు లింక్‌ను కూడా ఇస్తుంది.

> [!NOTE]
> **ధృవీకరించబడలేదు:** ఈ ల్యాబ్ కోసం Go లేదా Ruby ఏదీ ఇన్‌స్టాల్ చేయలేదు లేదా అమలు చేయలేదు. కింద ఉన్న ప్రతి
> వాక్యం లింక్ చేసిన ట్యాగ్ చేసిన సోర్స్ లేదా రిలీజ్
> గమనికల నుంచి యథాతథంగా తీసుకున్నది లేదా భావానువాదం చేసినది.

## Go 1.9.0: stateful HTTP నిశ్శబ్దంగా పాత వెర్షన్‌కు తగ్గుతుంది

Go SDK 1.9.0 అనేది బగ్ పరిష్కారాలు మరియు పటిష్ఠత మెరుగుదలలతో కూడిన రిలీజ్. దాని
[రిలీజ్ గమనికలు](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
అది “కొత్త ప్రోటోకాల్ రివిజన్‌ను జోడించదు: `2026-07-28` ఇదే ఇప్పటికీ అత్యంత తాజా వెర్షన్
SDK దీని ద్వారా చర్చలు జరుపుతుంది” అని చెబుతున్నాయి. 2026-07-28కు మద్దతు
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
లో వచ్చింది; ఏ సెట్టింగ్‌ను తనిఖీ చేయాలో ఆ రిలీజ్ పేర్కొంటుంది:

> Streamable HTTP ట్రాన్స్‌పోర్ట్, ప్రోటోకాల్ వెర్షన్ వద్ద వచ్చే అభ్యర్థనలను అంగీకరిస్తుంది
> `2026-07-28` అప్పుడే, `StreamableHTTPOptions.Stateless = true`అయితే. HTTP ద్వారా కొత్త ప్రోటోకాల్‌ను అందుబాటులోకి తేవాలనుకుంటే
> ను సెట్ చేయండి; `Stateless = true`మీరు
> stateful సెషన్‌లను కొనసాగించాలనుకుంటే, మీ క్లయింట్లు పాత వెర్షన్‌కు తగ్గి చర్చలు జరుపుతాయి `2025-11-25`.

ఫీల్డ్ `Stateless bool` అనేది `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0లో L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
దాని వ్యాఖ్య, దీన్ని sessionless MCPతో అనుసంధానిస్తుంది
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)).
stateless మోడ్‌లో, హ్యాండ్లర్ కేవలం `POST`ను మాత్రమే అంగీకరిస్తుంది; `GET` మరియు `DELETE` లు పొందుతాయి
`405 Method Not Allowed` (L157, L414-423).

**ఈ ల్యాబ్‌కు దీని ప్రాముఖ్యత.** stateful Go సర్వర్ ఆధునిక
క్లయింట్‌తో విఫలం కాదు. అది సమాధానం ఇస్తుంది, అప్పుడు క్లయింట్ 2025-11-25 వెర్షన్‌లోకి వెళ్తుంది. Python SDK 2.3.0లో కూడా ఈ పరిస్థితికి సంబంధించిన వ్యాఖ్య ఉంది: సమాధానం ఇచ్చే సర్వర్
కానీ `server/discover` ఆధునిక వెర్షన్‌ను
ప్రకటించదు (“go-sdk యొక్క stateful streamable డిఫాల్ట్ ఇలా
చేస్తుంది”) అప్పుడు `initialize` fallback (`mcp/client/_probe.py` L104-111). ఇదే
ఈ ల్యాబ్‌లోని `require_modern()` నిశ్శబ్ద డౌన్‌గ్రేడ్‌ను గుర్తించే గార్డ్. మీరు
Go HTTP సర్వర్‌ను మైగ్రేట్ చేస్తుంటే, `Stateless = true` ను సెట్ చేసి, బిల్డ్ మాత్రమే కాకుండా ట్రేస్‌ను కూడా తనిఖీ చేయండి.
—

## Ruby 1.13.0: ఒకటి కంటే ఎక్కువ ప్రాసెస్‌ల కోసం సబ్‌స్క్రిప్షన్ బస్

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
ప్లగ్ చేయగల సబ్‌స్క్రిప్షన్ బస్‌ను జోడిస్తుంది
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). ఇది పరిష్కరించే
సమస్య స్కేలింగ్‌కు సంబంధించినది: ఒక `subscriptions/listen` స్ట్రీమ్‌ను దాన్ని అంగీకరించిన ప్రాసెస్‌లోనే ఉంచుతారు, కాబట్టి మరొక వర్కర్ లేదా
రెప్లికా ప్రచురించిన మార్పు దానికి చేరదు. PR దీన్ని “ఆధునిక లైఫ్‌సైకిల్‌లో మిగిలి ఉన్న ఏకైక
ప్రాసెస్‌ల మధ్య పంచుకునే స్థితి” అని పేర్కొంటుంది.
—

- Streamable HTTP ట్రాన్స్‌పోర్ట్‌కు బస్‌ను ఈ `subscription_bus:`
  కీవర్డ్‌తో
  ([`streamable_http_transport.rb` v1.13.0లో L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  ప్రతిస్పందించాలి `publish` మరియు `subscribe`వాటికి లేకపోతే ట్రాన్స్‌పోర్ట్
  `ArgumentError` (L380-382).
- డిఫాల్ట్ `MCP::Server::SubscriptionBus` ప్రాసెస్‌లోనే ఉంటుంది
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- ఈ [సబ్‌స్క్రిప్షన్‌ల గైడ్](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  Redis-ఆధారిత బస్‌ను ఎలా రూపొందించాలో వివరిస్తుంది. SDKతో పాటు ఏ బ్రోకర్ అడాప్టర్ కూడా రాదు.

**దీన్ని Python‌తో పోల్చండి.** ఈ
[సబ్‌స్క్రిప్షన్‌ల పాఠం](../../19-subscriptions/README.md) Python యొక్క
`InMemorySubscriptionBus` ను ఉపయోగిస్తుంది; లోడ్ బ్యాలెన్సర్ వెనుక ఉన్న రెప్లికాలకు
ఒక `SubscriptionBus` పంచుకున్న publish-subscribe సేవ ఆధారంగా పనిచేసే దాని అవసరమని పేర్కొంటుంది. Ruby PR
Python యొక్క `SubscriptionBus` మరియు TypeScript యొక్క
`ServerEventBus`లాగే ఇదే ఇంటర్‌ఫేస్‌ను తీసుకొచ్చిందని చెబుతుంది. ఈ మూడింటిలోనూ రూపకల్పన ప్రశ్న ఒక్కటే:
ఏ ప్రాసెస్ స్ట్రీమ్‌ను ఉంచుతుంది, మరెక్కడో చేసిన మార్పు దానికి ఎలా చేరుతుంది?

## టియర్‌లు ఫీచర్లకు హామీలు కావు

ఈ [SDK జాబితా](https://modelcontextprotocol.io/docs/sdk)లో Go మరియు Ruby
రెండూ Tier 1గా ఉన్నాయి. ఈ [SDK టియర్‌ల పేజీ](https://modelcontextprotocol.io/community/sdk-tiers)
Tasks వంటి ప్రోటోకాల్ ఎక్స్‌టెన్షన్‌లు “ఏ టియర్‌కూ తప్పనిసరి కావు” అని చెబుతుంది. మీకు అవసరమైన ఫీచర్ కోసం
ప్రతి రిలీజ్ గమనికలను తనిఖీ చేయండి.

తిరిగి వెళ్లండి: [పాఠం అవలోకనం](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->