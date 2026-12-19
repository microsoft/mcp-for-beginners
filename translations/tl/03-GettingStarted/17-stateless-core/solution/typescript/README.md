# Walang-state na core sa TypeScript

Nakabatay ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Alamin ang makabagong negosasyon, metadata sa bawat tawag, mga tahasang handle, at round-robin
na pagruruta. Basahin ang [aralin at babala tungkol sa pagkakakilanlang lokal lamang](../../README.md)
bago patakbuhin ang HTTP mode.

## Mga kinakailangan at setup

Gamitin ang Node.js 26.14.0 at Python 3.13.17 para sa test runner na gumagamit ng standard library.
Sa direktoryong ito:

```powershell
npm ci
npm run build
```

mga modular na client/server/na core package ay nakapirmi sa 2.4.0, ang Node adapter sa
2.1.2, ang Zod sa 4.6.7, at ang TypeScript sa 6.0.3. Ang pinakamababang bersyon na sinusuportahan ng modular SDK
ay 2.0.0; ginagamit ng sample ang mas bagong target ng repository.

Ang `cross-spawn` override ay nagpi-pin sa release commit na 7.1.1 ng upstream
`f408280b07671b1c24d22c7282259016da80403a`, alinsunod sa kumbensyon ng repository
para sa na-patch na dependency sa paglikha ng proseso sa Windows. Tinitiyak ng npm ang integridad ng archive sa
lockfile; hindi kailangan ng pag-bypass sa TLS.

## Patakbuhin

```powershell
npm run client
```

Sinusubukan ng client ang isang tunay na STDIO server gamit ang awtomatikong negosasyong para lamang sa makabagong protocol.
Asahan ang discovery, ang dalawang pangalan ng tool, at resultang naglalaman ng `guide`.

Para sa HTTP, panatilihing tumatakbo ang server na ito:

```powershell
npm start -- --http
```

Sa ibang terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Asahan ang `guide` sa resulta. Tinitiyak ng mga test na naiiba ang ibinalik na replica
sa replica noong ginawa ito. Ihinto ang server gamit ang Ctrl+C.

## Beripikahin

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Asahan ang limang pumapasang test mula sa `test_protocol.py`, saka ang isang pumapasang test mula sa
shared na `test_transcript.py`, at dalawang nakalistang tool. Sila mismo ang nagpapasimula at naghihinto sa
kanilang mga server. Nasa [aralin ang pinagmulan ng API at mga limitasyon ng ebidensiya](../../README.md#inspector-and-source-provenance).

## Bakit binabalot ng server ang STDIO transport

Sinasabi ng specification na dapat ang isang server **AY** sumagot sa kahilingang may bersyon ng protocol na hindi nito
ipinatutupad, gamit ang `UnsupportedProtocolVersionError` (`-32022`), at na
hiwalay nitong tinatanggap o tinatanggihan ang bawat kahilingan
([Negosasyon sa bersyon ng protocol](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
Sa SDK 2.4.0, ang `serveStdio` bersyon ay sinusuri lamang kapag binubuksan ang koneksyon.
Pagkatapos ng unang makabagong kahilingan, ipinapasa nito ang mga susunod na kahilingan nang walang pagsusuri.

`server.ts` kaya nagpapasa ito ng isang maliit na `VersionCheckedStdio` transport papunta sa
`serveStdio`. Ibinabalik nito ang `-32022` para sa anumang kahilingang nagsasaad ng hindi sinusuportahang
bersyon at ipinapasa ang lahat ng iba pa. Hindi pumapasa ang hakbang sa shared transcript na
`unsupported-version` kung wala ito. Sinusuri na ng HTTP handler ang bawat
kahilingan, kaya hindi nito kailangan ng wrapper. Nasa
[card ng TypeScript migration](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
ang mga detalye.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->