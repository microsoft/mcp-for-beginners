# Pagbuo ng tool

Nilalayon ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang CPython **3.13.17**, **mcp 2.3.0**, at opsyonal na Inspector **2.18.0**.
Nasa [canonical server](../../../../11-MCPServerHandsOnLabs/solution/server.py); huwag bumuo
ng pangalawang application mula sa mga bahagyang snippet.
Maglaan ng 45–90 minuto, hindi kasama ang setup. Kumpletuhin ang
[implementasyon ng server](../05-MCP-Server/README.md) at i-install ang
[mga kinakailangan sa pagsubok](../solution/README.md#run-without-external-services).

## Mga layunin sa pagkatuto

- Magdisenyo ng mga tool na may mga parameter na bineberipika.
- Magpatupad ng access sa database na lumalaban sa SQL injection.
- Magbigay ng kapaki-pakinabang na introspection ng schema.
- Bumuo ng pasadyang analytics ng benta.
- Ihayag nang malinaw ang mga error at magpatuloy nang hindi gumagawa-gawa ng data.
- Limitahan ang gawain ng tool at sukatin ang performance.

## Pumili ng makitid na kontrata

| Tool | Mga kinakailangang argumento para sa negosyo | Resulta |
| --- | --- | --- |
| `health` | `store_id` | Kahandaan ng database |
| `schema` | `store_id` | Nakikitang talahanayan ng retail/metadata ng column |
| `sales_summary` | `start`, `end`; `store_id` ibinigay o pinili sa pamamagitan ng MRTR | Mga pinagsama-samang kita ng nangungunang 50 produkto |
| `search_products` | `store_id`, `query`; opsyonal na nilimitahan `limit`, `mode` | Mga semantiko o hybrid na tugma ng produkto |
| `recommend_products` | `store_id`, positibo `product_id`; opsyonal na nilimitahan `limit` | Mga katulad na awtorisadong produkto, hindi kasama ang panimulang produkto |

Inilalarawan ng mga petsa ang isang half-open interval na hindi lalampas sa 366 araw. Ang `[start, end)` Paghahanap
teksto ay may habang 1–1000 character; ang mga limitasyon ng resulta ay 1–50. May limitadong anyo ang mga identifier ng tindahan, ngunit
limitado ang anyo nito, ngunit **ang allowlist ng principal**, at hindi ang anyong iyon ang nagbibigay ng access.

Tumutulong ang mga annotation ng tool na read-only sa mga host sa pagpapasya. Hindi nila ipinapatupad ang
mga pahintulot. Ang awtorisasyon, mga transaksyong read-only, mga pahintulot na SELECT lang, RLS,
at parameterization ang nagpapatupad nito.

## Palitan ang arbitraryong SQL ng mga pinangalanang query

Sinusuportahan ng app ang pagtuklas ng schema at pagsusuri ng kita sa pamamagitan ng mga tahasang
operasyon. Hindi makapagsusumite ng SQL ang modelo, makapipili ng tungkulin sa koneksyon
o direktang makapagtatakda ng konteksto ng RLS, o makapagbibigay ng mga arbitraryong identifier.

Suriin ang `SALES_SQL` at `SEARCH_SQL` sa [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Mga bound value ang mga ID ng tindahan, petsa, vector, teksto, at limitasyon. Ang blocklist ng keyword
o pagsusuri ng string na “SELECT-only” ay hindi SQL parser o hangganan ng seguridad.

Para magdagdag ng bagong ulat, tukuyin ang mga parameter nito para sa negosyo, magsulat ng nakapirming query,
limitahan ang mga pagsasama nito ayon sa tenant, at subukan ang awtorisasyon at SQL binding bago irehistro
ang tool. Kung kailangang mag-iba ang mga identifier, imapa ang isang maliit at tahasang enum sa mga nakapirming SQL
fragment; nagbi-bind ng mga value ang mga placeholder, hindi ng sintaks ng SQL.

## Sundin ang daloy ng MRTR

Tawagin ang `sales_summary` nang may mga petsa ngunit walang tindahan:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Isa itong object ng mga parameter ng tawag sa tool, hindi isang kumpletong raw JSON-RPC envelope.
Idinaragdag ng SDK ang metadata ng kasalukuyang kahilingan.

Ibinabalik ng server ang `input_required` na may `inputRequests.store` entry na ang
method ay `elicitation/create` at ang `params.requestedSchema` ay isang object
schema. Kinokolekta ng isang katugmang client ang pagpili, pagkatapos ay muling tatawag sa parehong tool
at mga argumento kasama ang `inputResponses`. Ibalik nang hindi binabago ang opaque na `requestState` kung isa ang ibinalik ng
SDK.

Ginagamit ng handler ang `ctx.input_responses` at `types.ElicitResult` sa Python,
hindi ang mga hula sa attribute na camelCase na gaya ng nasa wire. Sinusuri nito kung tinatanggap,/tinatanggihan/kinakansela,
bineberipika ang napiling value, at muling inaawtorisahan bago magsagawa ng query. Walang gawain sa database
sa yugto ng pagtatanong o pagkansela.

Hindi nangangailangan ng application continuation handle ang kasalukuyang daloy: nananatiling
tahasang nakasaad ang mga petsa, at hindi nagbibigay ng capability ang sagot tungkol sa tindahan. Huwag pagkatiwalaan ang mga inuulit o
hindi hinihinging input response bilang awtorisasyon. Kung magdaragdag ang susunod na ehersisyo ng gawaing nangangailangan ng
pag-apruba, iugnay ang estado ng pag-apruba/sa napatunayang caller at sa
eksaktong aksyon; hindi pag-apruba para sa mga side effect ang halimbawang ito ng pagpili ng tindahan.

## Magbalik ng mga katotohanan at kapaki-pakinabang na error

Gumagamit ang ulat ng `CallToolResult` na may nilalamang madaling maunawaan ng tao at
`structured_content`. Nagbabalik ang iba pang tool ng mga diksyunaryong binabalot ng SDK sa
mga kasalukuyang resulta. Error ang pagtanggi sa tindahan, di-wastong hanay, nawawalang embedding, o pagkabigo ng dependency—hindi matagumpay na walang-lamang fallback.
Ang

Paghahanap ay hindi tahimik na nagbabalik ng mga resulta ng keyword kapag pumalya ang embedding service.
Ihayag ang pagkabigo upang maipaliwanag ito ng host, muling subukan sa ilalim ng tahasang
limitadong patakaran, o pumili ng ibang tool. Huwag ilantad sa modelo ang mga tugon ng provider o
mga detalye ng koneksyon sa database.

## Magsanay

Mula sa `solution`, patakbuhin ang mga pagsubok para sa MRTR at validation:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Ihambing ang mga tawag na walang tindahan, kinanselang tindahan, at hindi awtorisadong tindahan sa
[source ng test](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Tiyaking
na ang pagpili sa Redmond ng principal na para lamang sa Seattle ay hindi umaabot sa
repository o provider.

Magdisenyo ng limitadong ulat ng imbentaryo gamit ang kasalukuyang column ng stock ng produkto.
Tukuyin ang kontrata ng awtorisasyon at output bago ito idagdag. Sukatin ang
query sa totoong data sa halip na ituring ang maiikling oras mula sa mga offline na pagsubok bilang mga resulta ng
load test.

Suriin ang iyong pagkaunawa: nagbibigay ng input ang paghiling ng tindahan sa pamamagitan ng MRTR,
hindi ng pahintulot. Dapat awtorisahin ng server ang napiling tindahan bago i-access
ang repository o provider.

## Mga natutuhan mo

Naglalantad ang mahuhusay na tool ng mga operasyon para sa negosyo, hindi ng hilaw na awtoridad.
[Nakaraan: implementasyon ng server](../05-MCP-Server/README.md) |
[Susunod: semantikong paghahanap](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->