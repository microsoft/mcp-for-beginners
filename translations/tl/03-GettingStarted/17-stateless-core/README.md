# Mga stateless na kahilingan at tahasang handle

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gumawa ng basket sa server A, pagkatapos ay magdagdag ng dokumento sa server B. Ang karaniwang
round-robin gateway ay nagpapalitan ng mga kahilingan nang walang sticky routing. Ang basket ay
data ng application, hindi protocol session.

## Mga layunin sa pagkatuto

- Tumuklas ng server sa pamamagitan ng STDIO at pumili ng sinusuportahang rebisyon ng protocol.
- Magpadala ng hiwalay na metadata ng kahilingan at katugmang mga HTTP routing header.
- Ipasa sa pagitan ng mga tawag ang handle na ginawa ng server at pahintulutan ang bawat paggamit.
- Palitan ang Roots ng argumentong dokumentong nasa allowlist.
- Obserbahan ang `resultType`, mga pribadong pahiwatig ng cache, at mga error sa bersyon sa wire.

## Mga paunang kailangan

Kumpletuhin ang [una mong server](../01-first-server/README.md) at
[una mong client](../02-client/README.md). Pumili ng isang lokal na implementasyon:

| Wika | Runtime | Naka-pin na SDK | Mga tagubilin |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusyon sa Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Mga modular na package 2.4.0; Node adapter 2.1.2 | [Solusyon sa TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` at integrasyon ng ASP.NET Core 2.4.1 | [Solusyon sa# C](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (modernong API) | [Solusyon sa Java](solution/java/README.md) |
| Rust | Rust 1.100.1, edition 2024 | `rmcp` 3.12.1 | [Solusyon sa Rust](solution/rust/README.md) |

Hindi kailangan ang mga cloud resource, model API, o pribadong kredensyal. Ang mga unang
matatag na release ng SDK na sumusuporta rito ay nakadokumento sa
[talahanayan ng minimum na bersyong sinusuportahan](../../working/mcp-2026-07-28-migration.md#sdk-support).
Itinatakda ng mga halimbawang ito ang mas bagong target ng repository sa halip na mag-downgrade sa mga minimum na
bersyong ito. Naipapasa ng lahat ng limang server ang parehong `test_protocol.py` at
`test_transcript.py` mga pagsusuri sa wire. Sumasaklaw lamang sa pangunahing
palitan ang mga port ng Java at Rust: pagtuklas, bawat kahilingan `_meta`, `-32022`, nakaayos na `tools/list`,
at ang handle ng basket. Nakalista sa kanilang mga README ang mga hindi nila sinasaklaw.

## Patakbuhin ang pagsasanay

Sundin ang mga command sa pag-setup sa napili mong folder ng solusyon. Patakbuhin muna ang client:
nagpapaandar ito ng totoong STDIO server at sinusuri ang pagtuklas, sa halip na ipagpalagay na pinatutunayan ng naka-pin na package ang pagiging tugma. Sa HTTP mode, paandarin ang server sa isang terminal
at patakbuhin ang client gamit ang
sa isa pang terminal. `--url http://127.0.0.1:8017/mcp` sa isa pang terminal.

Nagpapaandar ang HTTP program ng dalawang magkahiwalay na MCP listener at isang gateway sa iisang
proseso. Gumagamit ang dalawang listener ng iisang limitadong application store. Ipinapakita nito ang:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Gumagawa ang client ng basket at ipinapasa ang hindi mahuhulaang `basket_id` sa
`add_document` gamit ang `document: "guide"`. Kasama sa output ang `guide`; ipinapakita rin ng Python ang
ang `Created on A; continued on B` (maaaring baligtarin ang pagkakasunod-sunod).
Tinitiyak ng mga protocol test na napupunta ang paggawa at pagpapatuloy sa magkaibang
replica sa bawat wika.

Kasama sa bawat HTTP request ang `Mcp-Method`, `MCP-Protocol-Version`, at, para sa
`tools/call`, `Mcp-Name`. Pinananatili ng gateway ang mga header na ito; sinusuri ng SDK ang
mga ito laban sa JSON-RPC envelope. Naglalaman ang metadata ng bersyon ng protocol, mga kakayahan ng client,
at impormasyon ng client sa **bawat** tawag.

## Mahahalagang hangganan

> [!WARNING]
> Ang mga pampublikong string na `Bearer local-alice` at `Bearer local-bob` ay mga panturong
> identidad, hindi mga kredensyal para sa production. Maaaring magpanggap na alinman sa dalawang identidad ang sinumang lokal na user na nakaaalam sa mga ito. Nakabind sa loopback ang lahat ng listener, nililimitahan ang Host,
> at tumatanggap lamang ng mga
> header na Origin para sa `http` o `localhost` . Tinatanggihan ang mga walang laman, malformed, at iba pang Origin. Huwag ilantad o i-tunnel `127.0.0.1`.
> ang mga endpoint na ito.
> ang mga endpoint na ito.

Itinatakda ng hangganan ng proseso ng STDIO ang nakapirming identidad `local-process`.
Hindi `clientInfo` o ang argumento ng tool ang nagtatakda ng identidad. Ang hindi kilalang
HTTP teaching credential ay tinatanggihan bago ang SDK handler.

Pag-aari ng gumawa nito ang basket, nag-e-expire pagkalipas ng limang minuto, at naglalaman lamang ng mga susi ng dokumentong nasa allowlist. Hindi ito magagamit ng ibang identidad. Isipin ang
bilang tiket para kunin ang isang bagay, hindi susi sa basket ng iba: ipinapaalam nito
`basket_id` sa server kung aling basket ang tinutukoy mo, ngunit hindi nito pinatutunayan na may pahintulot kang gamitin iyon. Sinusuri ng
server ang identidad ng tumatawag laban sa may-ari ng basket sa bawat tawag.
hindi ito landas na bubuksan: isa itong hindi kilalang susi. Hindi lumilikha ng mga duplicate ang paulit-ulit na pagdaragdag. Hanggang 100 aktibong basket lang ang laman ng store at nawawala ito kapag nag-restart.
`../private.txt`
hindi ito landas na bubuksan: isa itong hindi kilalang susi. Hindi lumilikha ng mga duplicate ang paulit-ulit na pagdaragdag. Hanggang 100 aktibong basket lang ang laman ng store at nawawala ito kapag nag-restart.
hanggang 100 aktibong basket lang ang laman ng store at nawawala ito kapag nag-restart.

Hindi ito **isang** halimbawa ng distributed persistence: mangangailangan ang magkakahiwalay na proseso ng
nakabahaging database na may atomic na pahintulot at mga update. Hindi idempotent ang paggawa ng handle; huwag itong basta ulitin kapag hindi tiyak ang tugon.
Hindi idempotent ang paggawa ng handle; huwag itong basta ulitin kapag hindi tiyak ang tugon.

## Obserbahan ang pagiging tugma, caching, at mga pagkabigo

May taglay na `resultType: "complete"`ang mga normal na resulta. Ipinapakita ng mga resulta ng/list ng pagtuklas ang
mga pahiwatig ng SDK cache; pinananatili ng pagsasanay na ito sa `ttlMs: 0`,
`cacheScope: "private"`. Hindi ito nagpapatupad ng cache o nag-aangking may paghihiwalay ng cache hit
. Huwag magbahagi ng naka-cache na data na partikular sa tumatawag dahil lamang magkatugma ang pangalan ng method.
Huwag magbahagi ng naka-cache na data na partikular sa tumatawag dahil lamang magkatugma ang pangalan ng method.

Nagpapadala ang mga test ng hindi sinusuportahang rebisyon sa bagong STDIO process at inaasahan ang
`-32022`, pagkatapos ay nagpapakita ng wastong HTTP request kasunod ng pagtanggi sa bersyon.
Ipinapakita rin ng Python client nang direkta ang read-only na pagbawi na ito.
Dalawang bersyon lang ang pinapayagan ng auto-negotiation ng TypeScript: `2026-07-28`; itinatakda ng C ang# rebisyong iyon.
Walang tahimik na bumabalik sa legacy handshake.

Sinusuri rin ng parehong mga test ang matatag na pagkakasunod-sunod ng tool, nawawalang metadata (`-32602`),
at hindi magkatugmang pinangalanang header (`-32020`), pribadong pagmamay-ari, mga hindi pinapayagang susi ng dokumento
, paulit-ulit na pagdaragdag, at ang HTTP metadata ng mismong mga SDK client. Ipinapasa ng
transparent na test recorder ang mga kahilingan sa totoong mga SDK server; hindi ito
pumapalit sa isang mock MCP server. Direktang dumadaan sa gateway ang magkakahiwalay na chunked request
nang walang recorder. Kapag nagba-buffer ng request, inaalis ng TypeScript
gateway ang mga papasok nitong framing header upang `fetch` ma-frame ang susunod na hop.

## Inspector at pinagmulan ng source

Gamitin ang mga command para sa Inspector 2.18.0 sa README ng wika. Tahasang piliin ang modern mode
: legacy ang default ng Inspector. `tools/list` dapat magpakita ng
`create_basket` at `add_document`; `tools/call create_basket` ay nagbabalik ng handle.
Nagpapasimula ng bagong STDIO process ang command ng Inspector, kaya hindi nananatili ang handle sa pagitan ng magkakahiwalay na CLI invocation. Gamitin ang SDK client o mga test para sa daloy na iyon.
Gamitin ang SDK client o mga test para sa daloy na iyon.

Mga API source na pinagbabatayan:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` at
  `src/mcp/server/mcpserver/server.py`
  ([release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([source](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([source](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Tingnan ang [mga tuntunin sa bersyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
at ang [registry ng mga hindi na ginagamit na feature](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Nasa [ulat sa migration](../../working/mcp-2026-07-28-migration.md).

## ang mga naitalang run at limitasyon.

Ano ang susunod [Magpatuloy sa](../18-multi-round-trip/README.md),
, bumalik sa [landas ng pagkatuto ng module](../README.md#your-learning-path), o pag-aralan ang
[mga direct-provider client](../03-llm-client/README.md) para sa integrasyon ng modelo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->