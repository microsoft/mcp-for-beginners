# Input na may maraming round-trip gamit ang .NET

Tinutukan ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Alamin ang `InputRequiredException`, protektadong state na may limitasyon sa oras, at isang SDK
na humihingi ng aktuwal na pasya mula sa user sa pamamagitan ng elicitation handler. Basahin ang
[mga hangganan ng pagkakakilanlan at replay](../../README.md#protect-continuation-state).

## Mga kinakailangan at setup

Gamitin ang .NET SDK 10.0.404 at Python 3.13.17 para sa test runner na gumagamit ng standard library.
Sa direktoryong ito:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` at `ModelContextProtocol.AspNetCore` ay naka-pin sa
2.4.1, na tina-target ang `net10.0`. Ang pinakamababang bersyong sinusuportahan ng SDK ay 2.0.0; ginagamit ng sample na ito ang
mas bagong target ng repository. Itinuturing ng compilation na mga error ang mga babala.

## Patakbuhin

```powershell
dotnet run --no-build -- --client
```

Asahan `input_required: original request has ended`. I-type `brief` kapag
na-prompt, pagkatapos ay asahan `complete: brief note about MCP`Ulitin gamit ang `decline`
o `cancel`; asahang walang tala. Ibinabalik ng SDK ang state at sumusubok muli pagkatapos lamang na ang
ibalik ng handler ang pasya ng user.

Para sa HTTP, panatilihing tumatakbo ang server na ito:

```powershell
dotnet run --no-build -- --http
```

Sa isa pang terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Pareho ang interaksiyon. Ihinto ang server gamit ang Ctrl+C.

## Beripikahin

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Asahan ang limang pumapasang test at ang `preview_note` tool. Sinisimulan at ihinihinto ng mga test ang
sarili nilang mga server. Sinusuri ng Inspector ang discovery; sinusubok naman ng mga SDK client test ang
buong round-trip. Tingnan ang [mga source ng API at ebidensiya](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->