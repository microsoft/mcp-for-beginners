# Mga tala ng sanggunian para sa Go at Ruby

> Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mga tala ng sanggunian ito, hindi isang track. Walang
solusyon para sa Go o Ruby ang kurso, kaya walang susubukan dito laban sa nakabahaging transcript. Sumasagot ang bawat
tala sa isang tanong na karaniwang itinatanong ng pangkat na nagsasagawa ng migration, at may link ito sa
release na nagbibigay ng sagot.

> [!NOTE]
> **HINDI BERIPIKADO:** Hindi na-install o pinatakbo ang Go o Ruby para sa lab na ito. Ang bawat
> pahayag sa ibaba ay sinipi o isinalaysay mula sa may tag na source at sa mga tala ng release
> na nakaugnay dito.

## Go 1.9.0: tahimik na bumababa ang negosasyon ng stateful HTTP

Release na nakatuon sa mga pag-aayos at pagpapalakas ng seguridad ang Go SDK 1.9.0. Sinasabi ng mga
[tala ng release](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
na “wala itong idinadagdag na bagong bersyon ng protocol: `2026-07-28` nananatiling pinakabagong bersyon ang
ikinokonsulta ng SDK.” Dumating ang suporta para sa 2026-07-28 sa
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
at tinutukoy ng release na iyon ang setting na dapat suriin:

> Tumatanggap ang streamable HTTP transport ng mga kahilingan sa bersyon ng protocol
> `2026-07-28` lamang kapag `StreamableHTTPOptions.Stateless = true`Kung gusto mong
> ilantad ang bagong protocol sa HTTP, itakda ang `Stateless = true`; kung gusto mong
> panatilihin ang mga stateful session, bababa ang negosasyon ng mga client mo sa `2025-11-25`.

Ang field ay `Stateless bool` sa `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 sa v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Iniuugnay ito ng komento nito sa MCP na walang session
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). Sa
stateless mode, `POST`, at `GET` at `DELETE` makikita sa
`405 Method Not Allowed` (L157, L414-423).

**Bakit ito mahalaga para sa lab na ito.** Hindi mabibigo ang isang modernong client sa isang stateful Go server. Sumasagot ito, at napupunta ang client sa 2025-11-25. May komento pa nga ang Python SDK 2.3.0
para sa kasong ito: isang server na sumasagot
ngunit `server/discover` hindi nag-aanunsyo ng modernong bersyon
“ganito ito ginagawa ng stateful streamable na default ng go-sdk” (ang nakakakuha ng
fallback) L104-111 `initialize` . Iyan ang (`mcp/client/_probe.py` tahimik na pagbaba ng bersyon na nahuhuli ng guard ng lab na ito. Kung)ililipat mo ang isang Go HTTP server, itakda ang
at suriin ang isang trace, hindi lang `require_modern()` ang build.
Ruby 1.13.0: isang bus ng subscription para sa higit sa isang proseso `Stateless = true` Ruby SDK
ay nagdaragdag ng napapalitang bus ng subscription

## PR

. Ang
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
problemang nilulutas nito ay may kinalaman sa pag-scale: nananatili ang isang
([stream sa #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))prosesong tumanggap dito, kaya hindi ito naaabot ng pagbabagong inilathala ng ibang worker o
replica. Tinatawag ito ng PR na “natitirang bahagi ng state sa magkakaibang proseso sa modernong lifecycle.” `subscriptions/listen` Ipasa ang bus sa Streamable HTTP transport gamit ang
keyword
L262 sa v1.13.0
Dapat itong tumugon sa

- at `subscription_bus:`
  , kung hindi ay magtataas ng error ang transport
  ([`streamable_http_transport.rb` L380-382](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Ang default `publish` ay nasa iisang proseso `subscribe`L30-50
  `ArgumentError` (Inilalarawan ng).
- gabay sa mga subscription `MCP::Server::SubscriptionBus` ang isang bus na gumagamit ng Redis. Walang broker adapter na kasama sa SDK.
  ([`subscription_bus.rb` Ihambing ito sa Python](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Ang [aralin tungkol sa mga subscription](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  ay gumagamit ng Python na

**at binabanggit na kailangan ng mga replica sa likod ng load balancer ang.** isang
[na pinapatakbo ng isang nakabahaging serbisyo ng publish-subscribe. Sinasabi ng Ruby PR na inililipat nito ang parehong punto ng integrasyon gaya ng sa Python na](../../19-subscriptions/README.md) at sa TypeScript na
`InMemorySubscriptionBus` . Iisa ang tanong sa disenyo sa tatlo: aling
proseso ang nagpapanatili ng stream, at paano ito naaabot ng pagbabagong ginawa sa ibang lugar? `SubscriptionBus` Hindi garantiya ng mga feature ang mga tier
Sa `SubscriptionBus` listahan ng SDK
`ServerEventBus`, parehong Tier 1 ang Go at Ruby. Sinasabi ng
pahina tungkol sa mga tier ng SDK

## na “hindi kinakailangan para sa anumang tier” ang mga extension ng protocol gaya ng Tasks. Suriin ang

mga tala ng bawat release para sa feature na kailangan mo. [Bumalik sa](https://modelcontextprotocol.io/docs/sdk)pangkalahatang-ideya ng aralin.
TIER [Mga antas](https://modelcontextprotocol.io/community/sdk-tiers)
Mga tier ng SDK
Mga detalye ng SDK

Go at Ruby [Pangkalahatang-ideya ng aralin](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->