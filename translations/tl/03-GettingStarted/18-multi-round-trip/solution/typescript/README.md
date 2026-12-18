# Multi-round-trip na input sa TypeScript

Itinatampok sa araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Matutuhan ang mga typed elicitation helper, nilagdaang estado, tahasang input ng user, at muling pagsubok
gamit ang bagong ID. Basahin ang [mga hangganan ng pagkakakilanlan at replay](../../README.md#protect-continuation-state).

## Mga kailangan bago magsimula at pagse-set up

Gamitin ang Node.js 26.14.0 at Python 3.13.17 para sa test runner na gumagamit ng standard library.
Sa direktoryong ito:

```powershell
npm ci
npm run build
```

mga package ng modular na client/server/core ay naka-pin sa bersyong 2.4.0, ang Node adapter sa
2.1.2, ang Zod sa 4.6.7, at ang TypeScript sa 6.0.3. Ang pinakamababang bersyon ng suporta ng modular SDK
ay 2.0.0; ginagamit ng halimbawang ito ang mas bagong target ng repository.

Ang `cross-spawn` override ay nagpi-pin sa upstream release commit na 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, alinsunod sa kumbensiyon ng repository
para sa patched na dependency sa pag-spawn ng proseso sa Windows. Tinitiyak ng npm ang integridad ng archive ng
lockfile; hindi kailangan ang pag-bypass sa TLS.

## Patakbuhin

```powershell
npm run client
```

Asahan ang `input_required: original request has ended`. I-type ang `brief` kapag
na-prompt. Ang `complete:` array ng content ay naglalaman ng `brief note about MCP`.
Ulitin gamit ang `decline` o `cancel`; asahan ang resulta ng error na walang note.

Para sa HTTP, panatilihing tumatakbo ang server na ito:

```powershell
npm start -- --http
```

Sa ibang terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Pareho ang interaksiyon. Ihinto ang server gamit ang Ctrl+C.

## Beripikahin

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Asahan ang limang pumapasang test at ang `preview_note` tool. Naglulunsad at humihinto ang mga test sa
sarili nilang server. Sinusuri ng Inspector ang discovery; sinusubok ng mga SDK client test ang
buong round trip. Tingnan ang [mga API source at ebidensiya](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->