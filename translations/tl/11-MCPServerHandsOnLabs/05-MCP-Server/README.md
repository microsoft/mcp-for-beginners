# Pagpapatupad ng MCP server

Itinatakda ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang CPython **3.13.17**, **mcp 2.3.0**, at opsyonal na Inspector **2.18.0**.
Ang [shared source](../../../../11-MCPServerHandsOnLabs/solution/server.py) ay gumagamit ng
high-level `MCPServer` class ng opisyal na SDK.
Maglaan ng 45–90 minuto, bukod sa oras ng pagse-set up. Kumpletuhin ang [lab 04](../04-Database/README.md)
at i-configure ang limitadong database login upang mapatakbo ang aktuwal na client. Ang
mga offline na protocol test ay nangangailangan lamang ng [lokal na setup](../solution/README.md#run-without-external-services).

## Mga layunin sa pagkatuto

- Bumuo ng organisadong MCP server gamit ang kasalukuyang opisyal na SDK.
- Isama ang connection pooling at tahasang paghawak ng error.
- Gumawa ng mga tool para sa pagsisiyasat ng schema at pagpapatakbo ng query.
- Itakda ang saklaw ng konteksto ng RLS sa iisang operasyon.
- Magdagdag ng mga pagsusuri sa kalusugan at observability.
- Subukan ito nang lokal at kumonekta sa katugmang host ng VS Code.

## Unawain ang mga composition root

Ang [server factory](../../../../11-MCPServerHandsOnLabs/solution/server.py) ay tumatanggap ng `Repository`, isang
`Embedder`, at isang pinagkakatiwalaang `Principal`. Inirerehistro nito ang limang tool sa nakapirming pagkakasunod-sunod.
Ang production `main` ang bumubuo sa mga dependency na iyon sa loob ng SDK lifespan;
nag-i-inject ang mga test ng mga panlabas na hangganan ngunit ginagamit pa rin ang tunay na SDK router.

Narito ang dalawang pangunahing import na kinopya mula sa nasubukang source:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` ay nakasaklaw sa bawat request. Nagbibigay ito ng kasalukuyang protocol metadata at mga
input response ng MRTR. Hindi ito dapat pag-imbakan ng napiling user na/store para sa mga susunod na
tawag, at hindi na ginagamit mula noong
2026-07-28 ang mga helper nito para sa protocol log notification; mag-log na lang sa pamamagitan ng Python `logging` module papuntang stderr.

`dependencies` sa [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) ay nagbubukas at nagsasara ng asyncpg
pool, Entra credential, at HTTP client. Tinatanggihan sa startup ang mga superuser at
`BYPASSRLS` runtime role. Sundin ang [lab 04](../04-Database/README.md) upang matiyak na
hindi rin may-ari ang role at mayroon lamang itong mga nilalayong grant.

## Tuklasin bago tumawag sa mga tool

Patakbuhin ang [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), hindi ang lumang pagkakasunod-sunod ng initialization.
Gumagamit ito ng `Client(..., mode="2026-07-28")` at tahasang ipinapadala ang
`client.session.send_discover("2026-07-28")` bago ang `client.call_tool`.
Pinapatunayan nito ang response gamit ang `types.DiscoverResult.model_validate`, ginagamit ang
resultang iyon, at sinusuri kung `client.session.protocol_version` ay `2026-07-28`.
Sa SDK 2.3.0, paunang nilo-load ng fixed mode ang synthetic discovery: maaaring ibalik ng pagtawag sa
`client.session.discover()` lamang ang cache na iyon nang hindi kumokonekta sa
server. Sa tahasang pagpapadala ng request, natitiyak ang aktuwal na suporta ng server.

Binubuo ng SDK ang nakareserbang metadata para sa bawat request at isine-serialize ang mga Python
snake_case field bilang mga pangalan ng protocol. Naglalaman ang matagumpay na wire response ng
`resultType: "complete"`; naglalaman naman ang mga MRTR response ng `resultType: "input_required"`.
Nabibigo ang mga hindi sinusuportahang bersyon sa `-32022`, gaya ng ipinakita ng wire test.

Huwag magdagdag ng mga opsyon sa pagsisimula ng koneksyon/session. Para sa bawat request ang mga argumentong store at petsa
ay dapat ibigay. Sadyang gumagamit ang app ng stdio para sa lokal na pagsasanay;
nangangailangan naman ng hiwalay na
[hangganan ng authorization](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Patakbuhin ang application

Kumpletuhin muna ang [setup](../solution/README.md) at maglaan ng database.
Mula sa `solution`, kung naibigay ang mga pinagkakatiwalaang value ng environment:

```powershell
.\.venv\Scripts\python.exe client.py
```

Ilulunsad nito ang server bilang child process, tutuklasin ito, at hihilingin ang
ulat para sa Seattle na may `[2026-01-01, 2027-01-01)`. Gamit ang synthetic seed data,
naglalaman ang ulat ng Rain jacket, dalawang unit, at kita na `"160.00"`. Dahil sa mga error,
mabibigo ang client sa halip na maglabas ng walang-lamang resultang mukhang "matagumpay".

Upang mailunsad ng ibang host ang proseso, i-configure ito na patakbuhin ang `server.py`
gamit ang parehong virtual environment. Huwag mag-print nang manu-mano ng mga banner o diagnostic
data sa stdout; ang stdio transport ang namamahala sa stdout. Gumagamit ng stderr ang pag-log.

## Suriin ang kalusugan at mga pagkabigo

`health(store_id)` nagbibigay ng pahintulot para sa store at sinusuri ang database gamit ang parehong
landas na saklaw ng transaction gaya ng mga data tool. Hindi ito pampublikong endpoint ng
administrasyon na walang authentication. `schema(store_id)` ibinabalik ang metadata ng mga table/at column
na nakikita ng limitadong role, hindi ang nilalaman ng mga tala ng customer.

Patakbuhin ang mga offline na protocol test bago kumonekta sa mga panlabas na serbisyo:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Isinasagawa ng mga test ang bawat tool sa pamamagitan ng opisyal na SDK routing at hiwalay na sinusuri ang raw
stdio protocol. Hindi nito pinatutunayan na handa nang gamitin ang live database.

## Magsanay

Sundan ang `sales_summary` decorator, schema, validation ng argumento, pagsusuri ng principal
at repository call, at ang serialized na resulta. Mula sa `solution`, patakbuhin ang
kasalukuyang test para sa di-wastong request:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Suriin ang kaso ng saklaw ng petsa at tiyaking pinatutunayan ng test na walang tinawag na dependency.
Ihambing ang error ng tool sa protocol error para sa hindi sinusuportahang revision.

Suriin ang iyong pagkaunawa: error ng tool ang di-wastong saklaw ng petsa; tinatanggihan naman ang hindi sinusuportahang
bersyon ng protocol sa hangganan ng protocol sa pamamagitan ng `-32022`.

## Mga natutuhan mo

Ang SDK ang nagbibigay ng mga mekanismo ng protocol; ang application code naman ang nagbibigay ng mga operasyong may limitadong saklaw
at authorization. [Nakaraan: disenyo ng database](../04-Database/README.md) |
[Susunod: pagbuo ng tool](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->