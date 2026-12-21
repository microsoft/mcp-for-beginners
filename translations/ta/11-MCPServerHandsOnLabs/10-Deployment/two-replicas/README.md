# இரண்டு உண்மையான பிரதிகளில் ஒரே அழைப்பைச் செயல்படுத்துங்கள்

> இந்தப் பாடம் [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

இந்தத் தேர்வுப் பாடம் [ஆய்வகம் 10, வரிசைப்படுத்தல் உத்திகள்](../README.md)உடன் தொடங்குகிறது
இரண்டு MCP சேவையகங்களைத் தனித்தனி இயக்க முறைமைச் செயல்முறைகளாக இயக்கி, அவற்றின் முன் ஒரு சுற்று-முறைப் பதிலி
அமைத்து, இரண்டுக்கும் ஒரே சேமிப்பகத்தைப் பயன்படுத்துங்கள். பின்னர் அவற்றில் ஒன்றைத் திட்டமிட்டு செயலிழக்கச் செய்து,
உங்கள் அழைப்பாளர் அதைக் கவனிக்கவில்லை என்பதைச் சரிபாருங்கள்.

இரண்டு பணியாளர்களும் ஒரு அலமாரியும் உள்ள கோட்டு ஒப்படைப்பு நிலையைக் கற்பனை செய்யுங்கள். உங்கள் ரசீது எண்
ஒரு பணியாளரின் நினைவில் அல்ல, அலமாரியில்தான் இருப்பதால், எந்தப் பணியாளரும் உங்கள்
கோட்டைக் கொடுக்க முடியும். இருந்தாலும், ரசீது உங்களுடையதா என்பதைப் பணியாளர் சரிபார்ப்பார். ஒரு பணியாளர்
ஓய்வெடுக்கச் சென்றாலும், மற்றவர் அதே அலமாரியிலிருந்து தொடர்ந்து பணியாற்றுவார்.

உள்ளூர் பகுதிக்கு 45–60 நிமிடங்கள் ஒதுக்குங்கள். Azure பகுதி விருப்பத்திற்குரியது.

## நீங்கள் கற்றுக்கொள்வது

- 2026-07-28 சேவையகத்துக்கு அமர்வு ஒட்டுறவு ஏன் தேவையில்லை, அதற்குப் பதிலாக என்ன பயன்படுத்தப்படுகிறது.
- சேவையகம் வழங்கிய கைப்பிடி, அதை உருவாக்கிய அழைப்பாளருடன் எவ்வாறு பிணைக்கப்பட்டிருக்கும்,
  ஒவ்வொரு பிரதியிலும்.
- ஒரு பிரதி மாற்றத்தைச் செய்த பிறகு செயலிழக்கும்போது எவ்வாறு பாதுகாப்பாக மீண்டும் முயற்சிப்பது: புதிய JSON-RPC
  `id`, அதே பயன்பாட்டுச் செயல்பாட்டு விசை, மற்றும் நகல் பக்க விளைவு இல்லாமை.
- W3C `traceparent` இல் உள்ள `_meta` வெவ்வேறு பிரதிகளிலிருந்து வரும் ஸ்பான்களை எவ்வாறு இணைக்கிறது
  என்பது.
- செயலற்ற மற்றும் சூடான தாமதம், ஒரு பிரதிக்கான அழைப்புகள், சேமிப்பகச்
  செயல்பாடுகள் ஆகியவற்றை அளந்து, அந்த எண்ணிக்கைகளைச் செலவு *மதிப்பீடாக*.
- நீண்ட `subscriptions/listen` ஸ்ட்ரீமும் சர்வர்லெஸ் நேர வரம்புகளும் ஏன்
  வெவ்வேறு திசைகளில் இழுக்கின்றன.

## முன்நிபந்தனைகள்

- முடிக்கவும் [நிலையற்ற கோரிக்கைகள் மற்றும் வெளிப்படையான கைப்பிடிகள்](../../../03-GettingStarted/17-stateless-core/README.md).
  இந்த ஆய்வகம், செயல்முறைக்குள் இயங்கும் பிரதிகளை உண்மையான செயல்முறைகளுக்கு மாற்றுகிறது.
- படிக்கவும் [சந்தாக்கள் மற்றும் மாற்ற நிகழ்வுகள்](../../../03-GettingStarted/19-subscriptions/README.md)
  இந்த ஆய்வகத்தின் பிற்பகுதியில் உள்ள ஒப்பீட்டு அட்டவணைக்காக.
- CPython 3.13.17 (பாடத்திட்டத்தின் இலக்கு) மற்றும் `mcp==2.3.0`. பதிவுசெய்யப்பட்ட இயக்கங்கள்
  கீழே Windows-இல் CPython 3.13.14-ஐப் பயன்படுத்தின.
- உள்ளூர் பகுதிக்கு Docker, கிளவுட் கணக்கு, மாதிரி API அல்லது சான்றுகள் தேவையில்லை.

## சோதனை அமைப்பு எவ்வாறு ஒன்றிணைகிறது

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| கோப்பு | பங்கு |
| --- | --- |
| `server.py` | ஒரு பிரதி. JSON பதில்களுடன் கூடிய நிலையற்ற Streamable HTTP `MCPServer` கருவிகள் `create_basket`, `add_item`மற்றும் `view_basket`. bearer token-ஐ principal-உடன் இணைத்து, `x-replica` மற்றும் `x-replica-pid` பதில் தலைப்புகளைச் சேர்த்து, `/healthz`. |
| `balancer.py` | சிறிய சுற்று-முறை reverse proxy. இது அழைப்பாளரை ஒரு பிரதியுடன் ஒருபோதும் பிணைப்பதில்லை. இணைக்க முடியாவிட்டால், அடுத்த பிரதியை முயற்சிக்கும். கோரிக்கை அனுப்பப்பட்ட பிறகு ஒரு பிரதி செயலிழந்தால், அது `502` உடன் `x-upstream-error: after-send`திருப்பி அனுப்பும்; ஏனெனில் கருவி மாற்றத்தைச் செய்ததா என்பதை அதனால் அறிய முடியாது. |
| `fleet.py` | இரண்டு பிரதிகளையும் சுமைச் சமநிலையாக்கியையும் தற்காலிக loopback போர்ட்களில் தொடங்கி, `/healthz` காலக்கெடுவுடன் காத்திருந்து, ஒரு பிரதியைக் கொல்லும் அல்லது மறுதொடக்கம் செய்யும். |
| `client.py` | சூழ்நிலையை இயக்கி, ஒவ்வொரு கோரிக்கைக்கும் சேவை வழங்கிய பிரதியைப் பதிவுசெய்து, பாதுகாப்பாக மீண்டும் முயன்று, அளவீடுகளை அச்சிடும். |
| `cost_estimate.py` | அளந்த எண்ணிக்கைகளைப் பெயரிடப்பட்ட செலவு மதிப்பீடாக மாற்றும். |
| `test_two_replicas.py` | மாறாத நிபந்தனைகளை நிரூபிக்கும் ஏழு சோதனைகள். |
| `Dockerfile`, `../infra/` | விருப்பத்திற்குரிய Azure Container Apps வரிசைப்படுத்தல். பாடநெறி ஆசிரியர்கள் இதை இயக்கவில்லை. |

சுமைச் சமநிலையாக்கி, கிளையன்ட்-பக்க சுற்று-முறைக்குப் பதிலாகத் தனிச் செயல்முறையாக உள்ளது. ஒரு
கிளையன்ட்-பக்க சுழற்சி பிரதிகளைத் தானே தேர்ந்தெடுக்கலாம்; ஆனால் அப்போது உங்கள் கிளையன்ட் பிரதிகளைப்
பற்றி அறிந்திருக்கும். உண்மையான சுமைச் சமநிலையாக்கி மறைப்பது துல்லியமாக இதைத்தான். பதிலியுடன்,
Azure-இல் இருப்பதைப் போலவே, கிளையன்ட் ஒரே URL-ஐப் பார்க்கும்.

## இயக்கவும்

களஞ்சியத்தின் மூலக் கோப்பகத்திலிருந்து:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS அல்லது Linux-இல், பயன்படுத்தவும் `python3` என்றால் `python` உங்கள் path-இல் இல்லை.

### எதிர்பார்க்கப்படும் வெளியீடு

செயல்முறை ID-கள், போர்ட்கள், trace ID-கள், நேர அளவீடுகள் ஆகியவை ஒவ்வொரு இயக்கத்திலும் மாறுபடும். பிரதி
வரிசை இதிலிருந்து தொடங்கலாம் `B`. இது பதிவுசெய்யப்பட்ட இயக்கத்திலிருந்து எடுக்கப்பட்டது:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

ஒவ்வொரு `[A#9:502 -> B#10:200]` தடமும், பிரதியையும் JSON-RPC-யையும் `id`மற்றும்
ஒவ்வொரு முயற்சிக்குமான HTTP நிலைமையையும் பட்டியலிடுகிறது. கொல்லப்பட்ட செயல்முறைக்கான Windows வெளியேற்றக் குறியீடு
`1`ஆகும். வெளியேற்றக் குறியீடு `70` பிரதி மாற்றத்தைச் செய்த பிறகு அதைச் செயலிழக்கச் செய்யும் சோதனை ஹூக்கிலிருந்து
வருகிறது.

## அமர்வு ஒட்டுறவு ஏன் தேவையில்லை

விவரக்குறிப்பு MCP-ஐ நிலையற்ற நெறிமுறையாக அமைக்கிறது. இதில்
[நிலையற்ற தன்மை](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
சேவையகங்கள் **கூடாது** ஒரே இணைப்பை அல்லது
செயல்முறையை மீண்டும் பயன்படுத்துமாறு கிளையன்டிடம் கோரவும்; மேலும் கோரிக்கைகளைக் கடந்து நீடிக்கும் நிலையை **கட்டாயம்** ஒவ்வொரு கோரிக்கையிலும் கிளையன்ட் அனுப்பும் வெளிப்படையான
அடையாளங்காட்டியால் குறிப்பிட வேண்டும். Streamable HTTP
[போக்குவரத்து](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
நெறிமுறை-நிலை அமர்வுகளை நீக்கியதால், வழிமாற்ற வேண்டிய `Mcp-Session-Id` எதுவும் இல்லை.

எனவே உங்கள் குறியீட்டுக்கு இரண்டு பணிகள் உள்ளன:

1. **செயல்முறைக்கு வெளியே நிலையை வைத்திருங்கள்.** இரண்டு பிரதிகளும் ஒரே SQLite கோப்பைத் திறக்கும்.
   ஒவ்வொரு கருவி அழைப்பும் தனக்கென ஒரு குறுகிய பரிவர்த்தனையைத் திறக்கும்; எழுதும் செயல்கள்
   `BEGIN IMMEDIATE`பயன்படுத்துவதால், இரண்டு செயல்முறைகளும் அரைகுறையாக எழுதப்பட்ட தரவை ஒன்றோடொன்று கலக்காது.
2. **கைப்பிடியைப் பயன்படுத்தும் ஒவ்வொரு முறையும் அங்கீகரியுங்கள்.** `create_basket` ஒரு
   கணிக்க முடியாத `basket_id`ஐத் திருப்பி அனுப்பும்; கைப்பிடிக்குச் சொந்தமான principal-ஐ சேமிப்பகம் பதிவு செய்யும்
   அதனை. `view_basket` மற்றும் `add_item` கூடையையும் அதன் *உரிமையாளரையும்* தேடும். வேறொருவரின் கூடையைப் பயன்படுத்தும்போது bob-க்கு
   அதே `Basket unavailable` பதில் கிடைக்கும்; அந்தக் கூடை இல்லாதபோதும் அதே பதில்தான் கிடைக்கும்
   எனவே அந்தப் பிழை, கைப்பிடி
   உண்மையானதா என்பதை உறுதிப்படுத்தாது.

இரண்டு பணிகளும் குறியீட்டிலும் தரவிலும் இருப்பதால், Azure Container Apps-இல்
[அமர்வு ஒட்டுறவு](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
இயல்புநிலையிலேயே இருக்கும், `none`.

## ஒரு பிரதியை மறுதொடக்கம் செய்து நிலையையும் தக்கவையுங்கள்

`fleet.kill("A")` பிரதி A-வின் செயல்முறையை முடிக்கிறது. சுமைச் சமநிலையாக்கியின் இணைப்பு முயற்சி
தோல்வியடைவதால், அது கோரிக்கையை B-க்கு அனுப்புகிறது; B சேமிப்பகத்திலிருந்து கூடையைப் படிக்கிறது.
`fleet.restart("A")` புதிய செயல்முறை ID மற்றும் புதிய
போர்ட்டுடன் புதிய செயல்முறையைத் தொடங்குகிறது; சுமைச் சமநிலையாக்கிக்கு புதிய முகவரி தெரிவிக்கப்படுகிறது. மறுதொடக்கம் செய்யப்பட்ட A, உருவாக்கப்படுவதை ஒருபோதும் காணாத
கூடைக்குப் பின்னர் சேவை வழங்குகிறது. இதுவே கிடைமட்ட விரிவாக்கப் பண்பு: எந்தப் பிரதிக்கும்
எதுவும் சொந்தமில்லை.

## நகல் பக்க விளைவு இல்லாமல் மீண்டும் முயற்சிக்கவும்

ஆபத்தான தோல்வி என்பது, மாற்றத்தைச் செய்த பிறகு பதிலளிப்பதற்கு முன்பே செயலிழக்கும் ஒரு பிரதி.
சோதனை ஹூக், இதையே `cheese` அழைப்புக்காகச் செய்கிறது:

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

இரண்டு விதிகள் மீண்டும் முயற்சிப்பதைப் பாதுகாப்பாக்குகின்றன:

- **ஒவ்வொரு முயற்சிக்கும் `id` ஒரு புதிய JSON-RPC.** ஒவ்வொரு `id` பதிலும் அதன் கோரிக்கையுடன் மட்டுமே இணைக்கிறது. அனுப்புநர் இன்னும் பதிலுக்காகக் காத்திருக்கும் வேறு எந்தக் கோரிக்கையிலிருந்தும் இது வேறுபட்டிருக்க வேண்டும் என்று விவரக்குறிப்பு கோருகிறது; ஆனால் வேலை
  ஏற்கெனவே நடந்ததா என்பதைப் பற்றி அது எதுவும் கூறுவதில்லை. SDK ஒவ்வொரு முயற்சிக்கும் புதிய
  ஒன்றை ஒதுக்குகிறது; எனவே
  ஐப் பயன்படுத்தி நகல்களை அடையாளம் காணாதீர்கள். `id` ஒவ்வொரு முறையும் புதியதை
  பயன்படுத்துங்கள் `id` நகல்களைக் கண்டறிய.
- **அதே நோக்கத்துக்கான அதே செயல்பாட்டு விசை.** `add_item` மற்றும்
  `create_basket` ஒரு `operation_key`தேவைப்படுத்துங்கள். சேமிப்பகம் ஒவ்வொரு விசையையும் principal ஒன்றுக்கு, வாதங்களின் கைரேகை மற்றும் முடிவுடன் சேர்த்துச் சேமிக்கும்; மாற்றமும் அதே பரிவர்த்தனையில் செய்யப்படும்.
  அதே வாதங்களுடன் மீண்டும் வந்தால்,
  சேமித்த முடிவு
  உடன் திருப்பப்படும். `replayed: true`வேறுபட்ட *வாதங்களுடன் மீண்டும் வந்தால், அது* மறுக்கப்படும்
  உடன். `Operation key already used for a different request`.

`client.py` மீண்டும் முயற்சிகள் படிக்க மட்டும் அனுமதிக்கப்பட்ட கருவிகளையோ செயல்பாட்டு விசை கொண்ட அழைப்புகளையோ மட்டுமே கையாளும்.
விசைகளும் கூடைகளும் காலாவதியாகும்; இதனால் சேமிப்பகத்தின் அளவு கட்டுப்பாட்டில் இருக்கும்.

## பிரதிகளுக்கிடையே தடமறிதல்களைத் தொடர்புபடுத்துங்கள்

விவரக்குறிப்பு `traceparent`, `tracestate`ஐயும் `baggage` விசைகளையும் ஒதுக்குகிறது
இல் [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context-க்காக. `client.py` ஒரு செயல்பாடு முழுவதற்கும் ஒரு trace ID-யையும், ஒவ்வொரு முயற்சிக்கும் புதிய span ID-யையும் அனுப்புகிறது: `cheese`
சுமைச் சமநிலையாக்கி, அது அனுப்பிய trace ID-ஐப் பதிவுசெய்கிறது; ஒவ்வொரு பிரதியும் JSON பதிவுச்

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

சரத்தை எழுதுகிறது; அதில்
`tool_call` மற்றும் `trace_id`, `parent_span_id`, `jsonrpc_id`ஆகியவை உள்ளன. எதிர்பார்க்கப்படும் வெளியீட்டில், பிரதி A மாற்றத்தைச் செய்த
`operation_key`முயற்சியையும், பிரதி B மீள்செயலாக்கத்தையும், ஒரே trace
இன் கீழ் பதிவு செய்தன. அந்த ID-ஐத் தேடினால் இரண்டு ஸ்பான்களும் கிடைக்கும்.
`ba68082fee58d280957fa593d06a6a0d`தவறான
புறக்கணிக்கப்படும்; பிரதி புதிய trace-ஐத் தொடங்கும். `traceparent` இந்த ஆய்வகம் OpenTelemetry span-களை ஏற்றுமதி செய்வதற்குப் பதிலாகப் பதிவுச் சரங்களை எழுதுகிறது; எனவே

collector இல்லாமலேயே அவற்றைப் படிக்கலாம். புலப் பெயர்கள், ஓர்
ஏற்றுமதியாளர் அனுப்பும் பெயர்களுடன் ஒத்துப்போகின்றன.
தாமதம், அழைப்புகள், சேமிப்பகச் செயல்பாடுகளை அளவிடுங்கள்

## தாமத அட்டவணையில் ஒவ்வொரு பிரதி

செயல்முறைக்கும் ஒரு வரி உள்ளது *எனவே மறுதொடக்கம் செய்யப்பட்ட பிரதி*, புதிய வரியைப் பெறும்:
தொடக்க நேரம் (மி.வி.)

- **செயல்முறையை உருவாக்கியதிலிருந்து அது ஆரோக்கியமாகும் வரையிலான நேரம்.**: முதல் அழைப்புத் தாமதம் (மி.வி.) `/healthz`.
- **அந்தச் செயல்முறை சேவை வழங்கிய முதல் MCP கோரிக்கை.**: சூடான p50 (மி.வி.)
- **மீதமுள்ளவற்றின் இடைநிலை மதிப்பு.**: கோரிக்கைகள்
- **மற்றும்** சேமிப்பகச் செயல்பாடுகள் **கிளையன்டால் கணக்கிடப்படுகின்றன; ஒவ்வொரு பிரதியின்**: வழிமாற்றமும் பதிவுச் சரங்களும் அவற்றைக் கணக்கிடுகின்றன. சோதனைகள் இந்த
  மூன்றும் ஒத்துப்போகிறதா என்று சரிபார்க்கின்றன. `/stats` இவை ஒரே கணினியில் செய்யப்பட்ட loopback அளவீடுகள். மொழிபெயர்ப்பாளர் தொடக்கம் போன்ற இடங்களில் நேரம் எவ்வாறு செல்கிறது என்பதை இவை காட்டுகின்றன;
  ஆனால் இவை கிளவுட் தாமத அளவீடுகள் அல்ல. சோதனைகள் நேர வரம்புகளை அல்ல, மாறாத நிபந்தனைகளைச் சரிபார்க்கின்றன: இரண்டு பிரதிகளும் சேவை வழங்கின, நிலையும் நீடித்தது.

அளந்தவற்றிலிருந்து செலவை மதிப்பிடுங்கள்
என்பது
மதிப்பீடு

## பொறியியல் நடைமுறையாகக் குறிக்கப்பட்டுள்ளது. இது

`cost_estimate.py` பில், விலைப்பட்டியல் அல்லது நெறிமுறைத் தேவை அல்ல: **விலைகள் மாறுவதாலும் அவை பகுதி மற்றும் நாணயத்தைச் சார்ந்திருப்பதாலும், பாடநெறி விலைகளை வழங்கவில்லை. நகலெடுக்கவும்**, இலிருந்து
க்கு; இணைக்கப்பட்ட Azure விலைப் பக்கங்களிலிருந்து ஒவ்வொரு அலகின் விலைகளையும் நிரப்பி, இதை இயக்கவும்:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

இந்த மதிப்பீட்டில், இதற்குப் பொருந்தும் vCPU மற்றும் நினைவக அளவுகள் பயன்படுத்தப்படுகின்றன
. `prices.example.json` சந்தாவின் மாதாந்திர இலவச ஒதுக்கீட்டைக் கழிக்காது; ஏனெனில் அந்த ஒதுக்கீடு உங்கள் சந்தாவிலுள்ள எல்லாப் பயன்பாடுகளுக்கும் பொதுவானது. பயன்பாடு அதிகமாக இருக்கும்போது நேரியல் அளவீடு கணிப்பொறிச் செலவை மிகைப்படுத்தும்; `prices.json`செயலற்ற பிரதிகள் இயங்கிக்கொண்டிருக்கும்போது குறைத்துக் கணிக்கும். எனவே வரிசைப்படுத்தினால், அதை உண்மையான எண்களுடன் ஒப்பிடுங்கள்.
நீண்ட நேரம் திறந்திருக்கும் ஸ்ட்ரீம்களும் ஹோஸ்டிங் வரம்புகளும்

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

குறுகிய கருவி அழைப்புகள் கிட்டத்தட்ட எந்த ஹோஸ்டிலும் இயங்கும். ஒரு `infra/main.bicep`ஸ்ட்ரீம் வேறுபட்டது: பதில் திறந்தே இருக்கும் ஒரே கோரிக்கை அது.
கேள்வி
நெறிமுறை
Azure Container Apps `minReplicas` Azure Functions, HTTP trigger
ஒரு கோரிக்கை எவ்வளவு நேரம் நீடிக்கலாம்?

## நெறிமுறையில் அதிகபட்ச வரம்பு இல்லை. கிளையன்ட் ரத்துசெய்யும் வரை, சேவையகம் முடிக்கும் வரை அல்லது போக்குவரத்து இணைப்பு மூடப்படும் வரை ஸ்ட்ரீம் திறந்திருக்கும்.

Ingress `subscriptions/listen` கோரிக்கை நேரக்கெடு 240 வினாடிகள்
. கட்டணத்துடன் கூடிய பிரத்யேக பணிச்சுமைச் சுயவிவரத்தில் இயங்கும் Premium ingress, இதனுடன்

| 4–30 நிமிடச் செயலற்ற கோரிக்கை நேரக்கெடுவையும் | `subscriptions/listen` (சேர்க்கிறது (இயல்புநிலை 4 நிமிடங்கள்).) | HTTP trigger செயல்பாடு | 230 வினாடிகளுக்குள் |
| --- | --- | --- | --- |
| ஒவ்வொரு திட்டத்திலும் பதிலளிக்க வேண்டும். அதற்குப் பிறகு, செயல்பாடு தொடர்ந்து இயங்கினாலும் அழைப்பாளருக்கு | கிடைக்கும். | தனியான செயலாக்க வரம்பு [எதுவுமில்லை.](https://learn.microsoft.com/azure/container-apps/ingress-overview)Ingress-ஐத் தவிர, ஒவ்வொரு கோரிக்கைக்கும் வரம்பு இல்லை. அளவு குறையும் வரை பிரதிகள் இயங்கும். [செயல்பாட்டு நேரக்கெடு: Consumption-இல் இயல்புநிலை 5 நிமிடங்கள், அதிகபட்சம் 10. Flex Consumption, Premium, Dedicated ஆகியவற்றில் இயல்புநிலை 30 நிமிடங்கள்.](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (எதிர்பாராதவிதமாக ஸ்ட்ரீம் முடிந்தால் என்ன நடக்கும்?). | போக்குவரத்து [நிறைவு முடிவு இன்றி மூடப்படும்](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) . கிளையன்ட் மீண்டும் இணைந்து, `502` ஐ மீண்டும் அனுப்பி, தற்போதைய நிலையைப் பெற வேண்டும்; தவறவிட்ட அறிவிப்புகள் மீண்டும் அனுப்பப்படாது. |
| அதே நெறிமுறை விதிகள். அளவு குறைதலும் புதிய திருத்தப் பதிப்பும் திறந்த ஸ்ட்ரீம்களை முடிக்கக்கூடும். | அதே நெறிமுறை விதிகள்; ஆனால் இது மிக அதிகமாக நிகழும். | இந்த ஆய்வகத்துக்குப் பொருத்தம் | பயன்படுத்தப்படவில்லை. இந்த ஆய்வகத்தின் கருவிகள் குறுகிய அழைப்புகள். |
| குறுகிய அழைப்புகளுக்கு மிகவும் பொருத்தமானது. நீண்ட ஸ்ட்ரீம்களுக்கு மீண்டும் இணைந்து மீண்டும் பெறும் கிளையன்ட் தேவை. | குறுகிய அழைப்புகள் பொருந்தும். நீண்ட நேரம் கேட்கும் ஸ்ட்ரீம் HTTP வரம்புக்குப் பொருந்தாது. [ஹோஸ்டிங் வரம்புகள் தளத்தின் அம்சங்கள். அடிக்கடி மீண்டும் இணைவதை ஏற்றுக்கொள்வதா என்பது](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)பொறியியல் நடைமுறை; நெறிமுறைத் தேவை அல்ல. தொடர்ந்து நிகழ்வுகளை அனுப்பும் ஸ்ட்ரீமை 240-வினாடி `subscriptions/listen` Container Apps வரம்பு துண்டிக்கிறதா என்பது இங்கு சரிபார்க்கப்படவில்லை. | அதனை நம்புவதற்கு முன், உங்கள் சொந்த வரிசைப்படுத்தலில் சோதித்துப் பாருங்கள். | விருப்பத்திற்குரியது: குறைந்த செலவில் Azure Container Apps-இல் வரிசைப்படுத்துங்கள் |
| சரிபார்க்கப்படாத வரிசைப்படுத்தல் | பாடநெறி ஆசிரியர்கள் இதைத் தொகுத்து lint செய்தனர் | Bicep CLI 0.49.2-ஐப் பயன்படுத்தி; ஆனால் image-ஐ உருவாக்கவில்லை அல்லது | அதை இயக்கிப் பார்க்கவில்லை. |

பாடநெறி விலைகளை வழங்குவதில்லை; அவை மாறுவதுடன் பகுதி மற்றும் நாணயத்தைப் பொறுத்தும் அமையும். நகலெடுக்கவும்
இலிருந்து
க்கு, இணைக்கப்பட்ட Azure விலைப் பக்கங்களிலிருந்து அலகு விலைகளை நிரப்பி, இதை இயக்கவும்:
இந்த மதிப்பீட்டில், பொருந்தக்கூடிய vCPU மற்றும் நினைவக அளவுகள் பயன்படுத்தப்படுகின்றன

## நீண்ட நேரம் திறந்திருக்கும் ஸ்ட்ரீம்களும் ஹோஸ்டிங் வரம்புகளும்

> [!IMPORTANT]
> **சரிபார்க்கப்படாத வரிசைப்படுத்தல்.** பாடநெறி ஆசிரியர்கள் இதை Bicep CLI 0.49.2-ஐப் பயன்படுத்தித் தொகுத்து lint செய்தனர்; ஆனால் image-ஐ உருவாக்கவோ
> `infra/main.bicep` இயக்கிப் பார்க்கவோ இல்லை.
> அதை deploy செய்யுங்கள். இந்தப் படிகள் கட்டணம் விதிக்கப்படும் வளங்களை உருவாக்கும்: Basic
> கன்டெய்னர் பதிவகம், சேமிப்புக் கணக்கு, Log Analytics பணியிடம், மற்றும் ஒரு
> கன்டெய்னர் செயலி. பட்ஜெட் எச்சரிக்கைகளை அனுப்பும்; ஆனால் செலவினத்தை நிறுத்தாது. செலவுத்
> தரவு 8–24 மணிநேரம் தாமதமாக வரலாம். முடித்ததும் அனைத்தையும் நீக்கிவிடுங்கள்.

`infra/main.bicep` deployment-ஐச் சிறியதாக வைத்திருக்கிறது:

- `minReplicas: 0` இயல்பாக, எனவே செயலி [பூஜ்ஜியமாகக் குறைகிறது](https://learn.microsoft.com/azure/container-apps/scale-app)
  மேலும் செயலற்றிருக்கும்போது பயன்பாட்டுக் கட்டணம் எதுவும் இல்லை.
- `maxReplicas: 2`, template அனுமதிக்கும் அதிகபட்ச அளவு.
- அமர்வு ஒட்டுறவு `none`, ஒற்றைத் திருத்த முறை, மேலும் ஒவ்வொரு
  பிரதிக்கும் 0.25 vCPU மற்றும் 0.5 GiB.
- Log Analytics-இல் தினசரி உட்கொள்ளல் வரம்பும் 30 நாள் தக்கவைப்பும்.
- உண்மையான செலவில் 50% மற்றும் 90% அளவுகளிலும், கணிக்கப்பட்ட செலவில் 100% அளவிலும் எச்சரிக்கைகள் அனுப்பும் மாதாந்திர பட்ஜெட்.
  முன்னறிவிக்கப்பட்ட செலவு.
- நிர்வகிக்கப்பட்ட அடையாளத்தைப் பயன்படுத்திப் பெறப்படும் படிமம், மேலும் ரகசியமாக அனுப்பப்படும் சீரற்ற bearer token-கள். சேவையகம்
  பொது fixture token-களுடன் loopback அல்லாத முகவரியில் தொடங்க மறுக்கிறது.
  token-கள்.

> [!WARNING]
> template, SQLite கோப்பை Azure Files பகிர்விலிருந்து ஏற்றுகிறது. அதனால்
> இந்தப் பயிற்சியில் ஒரே ஒரு நகரும் பகுதி மட்டுமே உள்ளது; ஆனால் SQLite-ஐ பிணையக் கோப்பு முறைமையில் பயன்படுத்துவது
> குறைந்த ஒரேநேரச் செயல்பாட்டுக்கு மட்டுமே பாதுகாப்பானது;
> [SQLite-இன் சொந்த வழிகாட்டுதலின்படி](https://www.sqlite.org/useovernet.html). உண்மையான
> போக்குவரத்திற்கு, அதே store ஒப்பந்தத்தை நிர்வகிக்கப்பட்ட தரவுத்தளத்தில் வைக்கவும்.

PowerShell 7 மற்றும் Azure CLI மூலம் deploy செய்யுங்கள். `az acr build` படிமத்தை உருவாக்குகிறது
Azure-இல், எனவே Docker தேவையில்லை:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

இந்த script MCP URL-ஐ அச்சிட்டு, அமைக்கிறது `TWO_REPLICAS_TOKEN` மற்றும்
`TWO_REPLICAS_BOB_TOKEN` அவற்றை அச்சிடாமல் உங்கள் PowerShell அமர்வில்.

இரண்டு வெப்பமான பிரதிகளை அளவிட, அளவிடும் நேரத்தில் மட்டும் குறைந்தபட்ச எண்ணிக்கையை உயர்த்துங்கள்:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

குளிர் தொடக்கத்தை அளவிட, செயலி பூஜ்ஜியமாகக் குறையும் வரை காத்திருங்கள். அளவு குறைப்பு
குளிர்விப்பு காலத்திற்குப் பிறகே நிகழும்; ஆகவே இதைப் பயன்படுத்திச் சரிபார்க்கவும்
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
பின்னர் கிளையண்டை மீண்டும் இயக்குங்கள். அதன் முதல் கோரிக்கையில் பிரதி தொடங்குவதற்கான நேரமும் அடங்கும்.

பிரதிப் பெயர்கள் இந்தச் சூழல் `CONTAINER_APP_REPLICA_NAME` மாறியிலிருந்து பெறப்படுகின்றன.
சேமிப்பகச் செயல்பாடுகளும் trace தொடர்பாக்கமும் இதிலிருந்து பெறப்படுகின்றன
[Log Analytics-இல் உள்ள console பதிவுகள்](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Azure portal-இல் உண்மையான செலவை அளவிடுங்கள்: இதைத் திறக்கவும் **Cost Management** > **செலவு
பகுப்பாய்வு**, வரம்பை உங்கள் வளக் குழுவாக அமைத்து, இதன்படி குழுவாக்கவும் **மீட்டர்**, மற்றும் இதைப் பயன்படுத்தவும்
தினசரி துல்லிய அளவு. அதை உங்கள் `cost_estimate.py` வெளியீட்டுடன் ஒப்பிட்டு,
உங்கள் அனுமானங்களைச் சரிசெய்யுங்கள். தரவு வருவதற்கு ஒரு நாள் அவகாசம் கொடுங்கள்.

அனைத்தையும் நீக்கிவிடுங்கள்:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

இரண்டாவது கட்டளை, நீக்கம் முடிந்ததும் `false` என்பதை அச்சிடும்.

## சரிபார்த்தல்

சோதனைகளை இயக்கவும் `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

எதிர்பார்க்கப்படும் முடிவு: `7 passed`. ஒவ்வொரு சோதனையும் தனக்கென ஒரு ஜோடி பிரதிகளைத் தொடங்குவதால்,
தொகுப்பு முடிவதற்கு ஒன்று அல்லது இரண்டு நிமிடங்கள் ஆகும். இதைச் சேர்க்கவும் `-s` தாமத அட்டவணையைப் பார்க்க.

| அளவுகோல் | சோதனை |
| --- | --- |
| அழைப்புகள் இரண்டு செயல்முறைகளுக்கு மாறி மாறிச் செல்கின்றன; ஒரு பிரதியில் கிடைத்த handle, அமர்வு தலைப்பு இல்லாமலேயே மற்றொரு பிரதியில் செயல்படுகிறது | `test_calls_alternate_and_handle_works_on_both_replicas` |
| மற்றொரு அடையாளம் இரண்டு பிரதிகளிலும் மறுக்கப்படுகிறது; token இல்லாத கோரிக்கையும் மறுக்கப்படுகிறது `401` | `test_other_principal_is_denied_on_either_replica` |
| ஒரு handle உருவாக்கிய பிரதியைக் கொன்று, மற்றொன்றில் தொடர்ந்து செயல்படுங்கள்; அதை மறுதொடக்கம் செய்து, இரண்டிலும் அதே நிலையைப் படியுங்கள்; bob இன்னும் மறுக்கப்படுகிறார் | `test_recycling_a_replica_preserves_authorized_state` |
| commit-க்குப் பிறகு நிகழும் செயலிழப்பு, புதிய JSON-RPC-ஐப் பயன்படுத்தி மீண்டும் முயற்சிக்கப்படுகிறது `id` அதே செயல்பாட்டுக் குறியீட்டுடன், நகல் உருப்படி உருவாகாது; வேறு வாதங்களுக்காக அதே குறியீட்டை மீண்டும் பயன்படுத்துவது மறுக்கப்படுகிறது | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| ஒரு trace ID, balancer-ஐயும் இரண்டு பிரதிகளையும் இணைக்கிறது; தவறான `traceparent` புதிய trace-ஐத் தொடங்குகிறது | `test_traceparent_correlates_spans_across_replicas` |
| குளிர் மற்றும் வெப்பமான தாமதம், ஒவ்வொரு பிரதிக்குமான கோரிக்கைகள், மற்றும் store செயல்பாடுகள் அளவிடப்பட்டு, மூன்று வழிகளில் கணக்கிடப்பட்டு, பெயரிடப்பட்ட மதிப்பீட்டில் சேர்க்கப்படுகின்றன | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| loopback-க்கு அப்பால் பிணைக்கப்பட்ட பிரதி, பொது fixture token-களை மறுக்கிறது | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

உங்களை நீங்களே சோதித்துப் பாருங்கள்:

- கோரிக்கையை அனுப்பிய பிறகு balancer-ஆல் ஏன் இணைப்புப் பிழையின் போது failover செய்ய முடியாது, ஆனால் கோரிக்கை
  அனுப்பப்பட்ட பிறகு முடியாது?
- மீண்டும் முயற்சிக்கும்போது செயல்பாட்டுக் குறியீட்டை அப்படியே வைத்து, ஆனால்
  உருப்படியை மாற்றினால் என்ன தவறு நிகழும்?
- அட்டவணையிலுள்ள எந்த எண்கள் Azure-இல் மாறும், எவை
  அப்படியே இருக்கும்?

## மூலத் தகவல்

விவரக்குறிப்பு (2026-07-28):

- [நிலையற்ற தன்மை](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  மற்றும் [`_meta` trace சூழல்](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP போக்குவரத்து](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [சந்தாக்களும் ரத்துசெய்தலும்](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([வெளியீடு](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, மற்றும் `streamable_http_app()` உடன்
  `stateless_http=True` மற்றும் `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` கிளையண்டின் `_meta`கொண்டுசெல்லும்; இதில்
  `traceparent`: `src/mcp/server/mcpserver/context.py` மற்றும்
  `src/mcp/server/context.py`.
- புதிய JSON-RPC `id` ஒவ்வொரு கோரிக்கைக்கும்: `src/mcp/shared/jsonrpc_dispatcher.py`.
- ஒரு `502` balancer-இலிருந்து வெளிப்படுவது `MCPError` குறியீட்டுடன் `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure பற்றிய Microsoft Learn ஆவணங்கள்:

- [Ingress மேலோட்டம்](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [அமர்வு ஒட்டுறவு](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  மற்றும் [சூழலுக்கான ingress அமைப்புகள்](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [அளவிடும் விதிகளும் பிரதி வரம்புகளும்](https://learn.microsoft.com/azure/container-apps/scale-app),
  [நலநிலை ஆய்வுகள்](https://learn.microsoft.com/azure/container-apps/health-probes),
  மற்றும் [Azure Files சேமிப்பக ஏற்றங்கள்](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [கட்டணமும் இலவசக் கிரெடிட்டும்](https://learn.microsoft.com/azure/container-apps/billing)
  மற்றும் [உள்ளமைந்த சூழல் மாறிகள்](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions காலக்கெடுக்கள்](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  மற்றும் [HTTP trigger வரம்புகள்](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [பட்ஜெட்களை உருவாக்குதல்](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  மற்றும் [Log Analytics தினசரி வரம்பு](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- விலைகள்: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), மற்றும்
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

பாடநெறி ஆசிரியர்கள் தொகுத்து, lint செய்தனர் `infra/main.bicep` (Bicep CLI 0.49.2,
எச்சரிக்கைகள் ஏதுமில்லை) மேலும் பிழைகள் இன்றி parse செய்தனர். சரிபார்க்கப்படாதவை: `infra/deploy.ps1` ஒரு
template-இன் deployment, படிம உருவாக்கம், deployment script இயக்கம்,
Azure Files-இல் SQLite பூட்டுதல், பட்ஜெட் நீக்கம், KQL வினவல்கள், உண்மையான செலவு,
மற்றும் Container Apps அல்லது Functions நீண்ட `subscriptions/listen`
stream-ஐ எவ்வாறு கையாளுகின்றன என்பவை.

## அடுத்து என்ன

திரும்பிச் செல்லுங்கள் [lab 10, deployment உத்திகள்](../README.md)அல்லது இதைப் படியுங்கள்
[நிலையற்ற MCP செயலியை அளவிடுதல்](../../../05-AdvancedTopics/mcp-scaling/README.md)
உற்பத்திச் சூழலுக்கான வழிமுறைகளுக்கு.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->