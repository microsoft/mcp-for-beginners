# Patakaran ng gateway sa TypeScript

> Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ang port na ito ng [Python fixture](../python/README.md) ay gumagamit ng modular
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` at
`@modelcontextprotocol/server`). Mga test lamang ang laman nito, walang walkthrough
script. Basahin muna ang [pangkalahatang-ideya ng aralin](../../README.md) .

## Mga kinakailangan at pag-setup

Gamitin ang Node.js 26.14.0. Sa direktoryong ito:

```powershell
npm ci
```

`npm ci` ini-install ang mga eksaktong bersyon sa `package-lock.json`. Naka-pin sa 2.4.0 ang mga SDK package
at ginagamit din ng lab ang `jose` para lagdaan at beripikahin ang mga token ng lab
at `zod` para sa mga schema ng input ng tool.

## Beripikahin

```powershell
npm test
npm run build
```

Asahan ang 27 test na pumasa: ipinapakita ng buod ang `tests 27`, `pass 27`, at
`fail 0`. `npm run build`
sinusuri ang mga source at test sa strict mode at isinusulat ang `dist/`.

Offline ang mga test. Tanging ang gateway lang ang nakikinig sa loopback port, na pinipili ng
operating system. Tinatawag ng gateway ang MCP server at ang provider stub
habang tumatakbo ang proseso, kaya walang hiwalay na server o provider listener ang port na ito.

| Pangkat ng test | Pamantayan |
| --- | --- |
| “dapat tumugma ang mga routing header sa body” | `Mcp-Method`, `Mcp-Name`, at dapat tumugma sa body ang bersyon ng protocol; `tools/list` nang walang `Mcp-Name` pumapasa. |
| “Sinasalamin ng Mcp-Param-Region ang naka-annotate na argumentong region” | Sinasalamin ng SDK client ang `Region`; tinatanggihan ang mga di-wastong annotation at header/mga hindi pagtutugma sa body. |
| “nagmumula sa token ang awtorisasyon, hindi kailanman sa mga header” | Magkakahiwalay ang mga pagkabigo sa issuer, audience, at expiry (401) sa mga pagkabigo sa scope (403); sa token lamang nagmumula ang pagkakakilanlan. |
| “awtorisasyong may step-up” | Hamon, pahintulot, pagsasanib ng mga scope, isang muling pagsubok, pagtanggi, limitadong muling pagsubok, at RFC 9207 `iss`. |
| “tumatawid ang W3C trace context sa MCP hop” | Parehong trace ID, bagong span ID, pinananatili ang `tracestate`, at inaalis ang sensitibong baggage. |
| “muling sinusubukan ang na-drop na response nang walang pangalawang side effect” | Isang bagong request ID na may parehong operation key ang nagreresulta sa isang booking. |

Iniuugnay ng talahanayan ng aralin na [Beripikahin ang gawi](../../README.md#verify-the-behavior) ng
ang bawat pangalan ng test sa pamantayan nito.

## Mga file

| File | Nilalaman |
| --- | --- |
| `src/gateway.ts` | Ang policy gateway, `startStack()`, at ang fault na nagtatapon ng response. |
| `src/mcpParams.ts` | `x-mcp-header` pag-scan, `Mcp-Param-*` pag-encode, at validation ng header/body. |
| `src/server.ts` | `McpServer` na may `get_forecast` at `book_slot`, ang idempotent `BookingStore`, at `ProviderStub`. |
| `src/client.ts` | `HostClient`: pagsasalamin ng header, limitadong step-up, trace context, at ligtas na mga muling pagsubok. |
| `src/tokens.ts` | Ang issuer ng lab: mga HS256 token, hierarchy ng scope, pahintulot, at pagpapalitan ng code gamit ang `iss`. |
| `src/tracing.ts` | W3C `traceparent` pag-parse, pagsala ng baggage, at talaan ng span na nasa memorya. |
| `test/gateway.test.ts` | 27 `node:test` isinasagawa ang mga test sa pamamagitan ng `tsx`. |

## Mga pagkakaiba sa Python fixture

- Nagla-log ng warning ang TypeScript SDK 2.4.0 para sa di-wastong `x-mcp-header`
  annotation at nirerehistro pa rin nito ang tool. Naglalabas ang Python ng `InvalidSignature`.
  Kaya `src/mcpParams.ts` ini-scan mismo ang mga annotation, at ginagamit ng gateway ang
  pag-scan na iyon.
- Pinananatili ng SDK bilang internal ang mga pagsusuri nito sa routing header, kaya `src/gateway.ts` sinusuri ang mga
  `Mcp-Method`, `Mcp-Name`, pati ang bersyon ng protocol mismo.
- Saklaw lamang ng mga Python test ang `resources/read` pagsusuri sa URI, ang `Origin`
  at mga pagtanggi sa GET, at ang demonstrasyon ng dobleng booking gamit ang bagong key. Ang
  Tinatanggihan din ng TypeScript gateway ang mga `Origin` header at mga request na hindi POST, ngunit
  walang TypeScript test na sumusubok sa mga landas na iyon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->