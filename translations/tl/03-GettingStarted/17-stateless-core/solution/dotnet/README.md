# Stateless na core gamit ang .NET

Nakatuon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Alamin ang aktuwal na pagtuklas, metadata sa bawat kahilingan, mga tahasang handle, at cross-replica
na awtorisasyon. Basahin ang [aralin at babala tungkol sa pagkakakilanlang lokal lamang](../../README.md)
bago patakbuhin sa HTTP mode.

## Mga kinakailangan at pag-setup

Gamitin ang .NET SDK 10.0.404 at Python 3.13.17 para sa test runner na gumagamit ng karaniwang library.
Sa direktoryong ito:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` at `ModelContextProtocol.AspNetCore` ay naka-pin sa
2.4.1, na nagta-target sa `net10.0`. Ang pinakamababang suportadong bersyon ng SDK ay 2.0.0; ginagamit ng halimbawang ito ang
mas bagong target ng repository. Itinuturing ng compilation na mga error ang mga babala.

## Patakbuhin

```powershell
dotnet run --no-build -- --client
```

Asahan ang `Discovered 2026-07-28`, ang dalawang pangalan ng tool, at resultang naglalaman ng `guide`.
Naka-pin ang rebisyong ginagamit ng client, at nagsasagawa ito ng aktuwal na pagtuklas nang walang fallback sa legacy.

Para sa HTTP, panatilihing tumatakbo ang server na ito:

```powershell
dotnet run --no-build -- --http
```

Sa ibang terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Asahan ang JSON result na naglalaman ng `guide`. Tinitiyak ng mga test na ang paggawa at
pagpapatuloy ay gumagamit ng magkaibang replica. Ihinto ang server gamit ang Ctrl+C.

## Beripikahin

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Asahan ang limang test na pumasa at dalawang nakalistang tool. Inilulunsad at ihihinto ng mga test ang sarili nilang
server. Nasa [aralin ang pinagmulan ng API at mga limitasyon ng ebidensiya.](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->