# Lab 3: Bumuo at mag-debug ng server ng panahon

Mag-publish ng naka-type na weather tool, resource, at prompt gamit ang MCP SDK **2.3.0**,
pagkatapos ay siyasatin ang asal ng mga ito sa stdio at Streamable HTTP.
Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Antas:** Intermediate. **Tagal:** 45–90 minuto, hindi kasama ang paghahanda, pag-download,
at paglalaan ng cloud resources.

## Mga layunin sa pagkatuto

- Magtakda ng mga limitasyon sa input at mga nakaayos na output ng tool.
- Ihiwalay ang mga error sa pagpapatakbo ng tool sa mga error sa protocol ng JSON-RPC.
- Maglantad ng resource at prompt kasabay ng tool.
- Mag-debug ng server na gumagamit ng kasalukuyang protocol nang walang legacy handshake.
- Kumonekta sa isang katugmang desktop host nang hindi ipinapalagay na may mga nabuong Toolkit file.

## Mga kinakailangan

Kumpletuhin ang [Lab 2](../lab2/README.md). Gamitin ang CPython **3.13.17**, opsyonal na
debugpy **1.8.22**, at opsyonal na Inspector **2.18.0** na may Node.js **26.14.0 LTS**.
Nasa/lahat ng utos sa pag-install at pagpapatakbo sa [README ng sample ng panahon](code/weather_mcp/README.md).

## Suriin ang server

Ang isang MCP **tool** ay nagpapatakbo ng operasyon, ang isang **resource** ay nagbibigay ng datos na tinutukoy ng
isang URI, at ang isang **prompt** ay isang reusable na template ng mensahe. Inilalarawan ng schema ang
mga field at limitasyong maaaring siyasatin ng client bago tumawag ng tool.

Buksan ang [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` ang high-level na klase ng server sa SDK 2.x; pumapalit ito sa 1.x na
`FastMCP` pangalan. `get_weather` Tumatanggap ang function ng may limitasyon at hindi bakanteng
lokasyon at nagbabalik ng Pydantic `Weather` na modelo. Awtomatikong ginagawa ng SDK ang mga schema ng input
at output at binubuo ang `structuredContent`.

Nagbabalik ang tool ng deterministikong datos para sa pagtuturo sa halip na random na pagtataya ng panahon.
Sinasabi ng field nito na `source` hindi live na lagay ng panahon ang resulta. Nagdudulot ng mga error ang mga walang laman o puro whitespace na
lokasyon; hindi ibinabalik ang error bilang matagumpay na string.

Inilalarawan ng `weather://guide` resource ang limitasyong ito. Hinihiling ng prompt sa modelo na sabihin ito. Ilista at tawagin ang lahat ng tatlong uri ng capability `weather_report`
gamit ang Inspector; huwag ipagkamali ang template ng prompt sa isang tagubiling awtomatikong magpatakbo ng
tool.
Patakbuhin at kumonekta

## Patakbuhin at kumonekta

Sundin ang [pag-setup ng sample](code/weather_mcp/README.md#install-and-run).
Sinusuportahan ng entry point ang `stdio`, `http`, at ang `streamable-http` alias.
Nakikinig ang HTTP sa `http://127.0.0.1:3001/mcp`, na may tahasang pagsusuri sa Host/at Origin,
mga tugong JSON, at mga stateless na kahilingan.

Sa isang Toolkit Agent Builder na gumagamit ng kasalukuyang protocol, idagdag ang endpoint na ito bilang custom na
Streamable HTTP MCP server at pumili ng available na deployment ng modelo. Itanong:
`What does the Seattle weather fixture say, and is it a live forecast?`
Tiyaking isinisiwalat ng sagot na synthetic ang datos.

Kung wala kang aprubadong deployment, laktawan ang Agent Builder at gamitin ang
Inspector o ang mga automated na test sa ibaba. Walang ibinibigay na
awtomatikong profile sa paglulunsad ng Agent Builder ang sample.

## Mag-debug at mag-verify

Gamitin ang [pag-setup ng Inspector source at mga utos sa CLI](../inspector/README.md).
Tuklasin ang server, ilista ang mga tool/at resource/at prompt, tawagin ang `get_weather`, basahin ang
`weather://guide`, at kunin ang `weather_report` gamit ang argumentong location.
Siyasatin ang nakaayos na nilalaman ng tool at ang mga available na pahiwatig ng cache. Maaaring hindi isama ng CLI ng Inspector ang
wire envelope ng `resultType: "complete"`.
Para sa Seattle, asahan ang `temperature_c` 21, `condition` `Sunny`, at isang `source`
na tumutukoy sa resulta bilang fixture para sa pagtuturo. Hindi ito isang
pagtataya ng panahon para sa alinmang lungsod.

Sinisiguro ng [mga tagubilin sa pag-debug ng sample](code/weather_mcp/README.md#debug-and-test)
na sa loopback lang pinapatakbo ang debugpy. Magtakda ng breakpoint sa `get_weather`, ikabit ang
VS Code, at tawagin ito mula sa iyong client. Hindi patunay ng koneksiyon ng isang visual host ang pagsisimula ng proseso ng debugger.
Patakbuhin ang sumusunod mula sa validation environment sa root ng module:

Mga totoong SDK route ang mga ito, hindi mga tawag lamang sa Python function. Saklaw ng mga test ang

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

kasalukuyang metadata at mga routing header, resource
at prompt, mga di-wastong input,/error dahil nawawala ang resource
, at magkakahiwalay na kahilingan sa HTTP nang walang `-32602`initialization o session ID.
Suriin at mag-troubleshoot

## Bakit ilantad ang parehong tool at resource? Nagbabalik ang tool ng nakaayos na

obserbasyon para sa isang lokasyon; ipinapaliwanag ng resource kung paano ito bibigyang-kahulugan. Ang
prompt ay isang template at hindi nito mismo tinatawag ang tool. Ang blangkong lokasyon ay
isang error, hindi isang pagtataya ng panahon.
Kung ginagamit na ang HTTP port o hindi makakonekta ang Inspector, ihinto ang ibang listener

at tingnan ang URL at transport sa
pag-troubleshoot ng sample
[Nasubukan mo na ang lahat ng tatlong uri ng capability at ang mga limitasyon ng mga ito. Bumalik sa](code/weather_mcp/README.md#troubleshooting).

nakaraang aralin: Lab 2
[, o magpatuloy sa](../lab2/README.md)Lab 4: I-automate ang workflow ng development
[Lab 4: I-automate ang workflow ng development](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->