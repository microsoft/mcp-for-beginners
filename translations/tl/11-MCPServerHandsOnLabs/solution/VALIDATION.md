# Katibayan ng validation

Tinatarget ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Petsa ng validation: **2026-12-03 UTC**. Kapaligiran: Windows x64, nakahiwalay
**CPython 3.13.17** virtual environment, opisyal na **mcp 2.3.0**.

## Ulitin ang mga pagsusuri

Mula sa `11-MCPServerHandsOnLabs/solution`, gamitin ang:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Ginawa ang virtual environment gamit ang piniling CPython 3.13.17
interpreter. Matagumpay na na-install ang mga dependency gamit ang karaniwang pip at
pag-verify ng certificate matapos mabigo ang TLS handshake ng uv sa pag-download ng package.
Walang ginamit na global package o flag para i-bypass ang TLS.

## Naobserbahang ebidensya

| Pagsusuri | Resulta at hangganan |
| --- | --- |
| Pagpapanumbalik ng dependency | PUMASA sa bagong nakahiwalay na environment gamit ang mga naka-pin na requirement |
| Default na pytest suite | PUMASA: **39 pumasa, 1 nilaktawan**, na may mga babalang itinuturing na error (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); wala nang natitirang babala tungkol sa SDK deprecation |
| Pagkakapare-pareho ng dependency | PUMASA: `python -m pip check` walang iniulat na sirang requirement |
| Pag-compile ng Python | PUMASA: na-compile ang runtime source at mga test |
| Lint ng Markdown | PUMASA: markdownlint-cli2 0.24.2, 17 Markdown file, walang isyu; mahahabang linya ng table/ng code ay hindi saklaw ng naka-scope na configuration ng module |
| Mga halimbawa sa PowerShell | PUMASA: na-parse ang lahat ng PowerShell fence gamit ang native PowerShell parser; hindi isinagawa ang mga external na command dahil lamang na-parse ang mga ito |
| Pag-route ng tool ng opisyal na SDK | PUMASA para sa lahat ng limang tool, dalawang search mode, validation, mga tinanggihang store, pagkansela at mga kaso ng error sa dependency; pinapatunayan ng tahasang wire discovery na/tinatanggap nito ang tugon ng server at inaangkin ang napiling bersyon |
| Stdio JSON-RPC | PUMASA: discovery, mga kinakailangang uri ng resulta, error ng hindi sinusuportahang bersyon `-32022`, error ng nawawalang resource `-32602`, MRTR, pag-log ng operator sa stderr, at walang protocol log notification kahit na `logLevel` ang ibinigay |
| Hangganan ng database | PUMASA gamit ang ini-inject na pool: konteksto ng tenant na lokal sa transaksyon, mga naka-bind na SQL value, rollback/pag-release kapag may mga error at pagkansela |
| Hangganan ng provider | PUMASA gamit ang totoong HTTP client at ini-inject na transport: deployment, scope, katawan ng request, validation ng vector at mga failure na may inalis na sensitibong detalye |
| Mga halimbawa ng dokumento | Mga sipi ng Python source at SQL/sintaks ng configuration/isinama ang mga pagsusuri sa hugis sa default na pytest suite; hindi ito pagsasagawa ng external na serbisyo |
| Inspector 2.17.0 | PUMASA: modern `tools/list` at `tools/call` para sa lahat ng limang tool laban sa totoong stdio app/router na may mga external dependency na para lamang sa test |

Binuo ang Inspector mula sa opisyal na source ng release 2.17.0 sa
`2069a1a4d8c777360621f4c90c04017012bd5fae`, gamit ang Node.js **26.14.0**.
Ito ay **ebidensya ng interoperability ng source build**, hindi pahayag na na-install ang
na-publish na npm artifact. Ginamit sa CLI invocation ang Python
interpreter ng app at
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, at
`--connect-timeout 15000`. Pagkatapos, tinawag ang bawat tool gamit ang `--method tools/call`,
nito `--tool-name`, at tahasang `--tool-args-json`.

Itinuturing ng SDK na deprecated ang helper nito para sa log notification (SEP-2577). Hindi na ito tinatawag ng
application: nagla-log ang report tool ng na-sanitize na bilang ng row
gamit ang `logging` module ng Python sa stderr. Bago ang pagbabagong ito, naglabas ang suite ng
apat na `MCPDeprecationWarning` mensahe mula sa pagtawag sa helper; ngayong
itinuturing na error ang mga babala, malinis na itong pumapasa. Tinitiyak ng stdio wire test
na walang `notifications/message` ipinapadala kahit may ibinigay na
`io.modelcontextprotocol/logLevel`, na lumalabas ang linya sa stderr, at walang
permanenteng pagbabago sa antas ng log.

### Muling validation ng pagbabago sa pag-log noong 2026-12-04

Muling pinatakbo ang suite noong 2026-12-04 UTC gamit ang CPython 3.13.17 at ang mga naka-pin na
`mcp 2.3.0`. `httpx2` naresolba sa **2.16.2** sa halip na sa naka-pin na
**2.17.0**: huminto sa 2.16.2 ang naaabot na package index at nabigo ang TLS handshake ng host ng PyPI file
mula sa makinang iyon. `mcp 2.3.0` kailangan lamang ng
`httpx2>=2.10.0`, ngunit HINDI NAPATUNAYAN dito ang eksaktong **2.17.0 pin** . Walang ginamit na
flag para i-bypass ang TLS o global install. Hindi **muling** pinatakbo ang Inspector para sa
pagbabagong ito sa pag-log; nauna rito ang ebidensya ng Inspector sa itaas.

## Regression sa discovery sa fixed mode

Paunang nilo-load ng SDK 2.3.0 ang sintetikong discovery para sa `Client(mode="2026-07-28")`;
`session.discover()` at maaari itong ibalik nang hindi nagpapadala ng request. Tumatawag na ngayon ang sample at
mga protocol test sa `send_discover("2026-07-28")`, nagva-validate sa hilaw na tugon
bilang `DiscoverResult`, inaangkin ito, at sinusuri ang `session.protocol_version`.

Bumagsak ang bagong regression para sa sample entry point laban sa orihinal na client:
wala itong naobserbahang discovery request. Pumapasa ito gamit ang inayos na client sa pamamagitan ng
totoong SDK routing. Nagbalik ang mga nakatutok na pagsusuri sa protocol, stdio at dokumento ng
**24 na pumasa** (noong panahong iyon, kasama ang apat na babala mula sa SDK log-helper na inalis na mula noon):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Muling pinatakbo ang buong suite at ito ang naging resulta sa itaas. Nananatiling hiwalay ang naunang ebidensya ng Inspector; hindi muling pinatakbo ang Inspector para sa pagwawastong ito sa Python client.
Hindi muling pinatakbo ang Inspector para sa pagwawastong ito sa Python client.

## Tahasan na hindi napatunayan

- **Live na PostgreSQL/pgvector/RLS:** walang naka-configure na test database na may seed data.
  `test_live_database.py` tahasang nilalaktawan nang walang `TEST_DATABASE_URL`.
  Hindi itinuturing na patunay ng RLS ang mga mock at SQL parser.
- **Foundry:** walang live na endpoint, deployment o Azure credential; hindi napatunayan ang totoong ingestion,
  awtorisasyon ng provider, kalidad ng similarity, latency at gawi sa quota.
- **VS Code:** walang interaksiyon sa desktop o eksaktong pagsusuri ng interoperability sa host build.
- **Mga container:** walang Docker build/na pinatakbo o validation ng platform ng/base image.
- **Cloud:** walang Azure deployment o pagsubok sa HTTP authorization-server/gateway,
  HA ng PostgreSQL/failover, pagtanggap ng Application Insights o pagsukat ng gastos sa cloud.
- **Load/backup:** walang benchmark sa sukat ng produksyon o live na pagsubok sa/pagpapanumbalik ng backup.

Mga pagsasanay ito sa panlabas na pagtanggap na may malinaw na mga kinakailangan, hindi mga dahilan
para panatilihin sa lumang protocol ang napapatakbong MCP app. Tinutukoy ng
[mapa ng source ng/aralin](../README.md) ang pagkakaiba ng implementasyon sa ginagabayang
gawain ng operator.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->