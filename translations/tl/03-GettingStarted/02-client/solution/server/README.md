# Calculator server para sa .NET client

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) gamit ang opisyal na C# SDK 2.4.1.

Buuin ang calculator server na ginagamit ng .NET client.

## Ang matututunan mo

Magsimula ng stdio server at ikonekta ito sa kasamang client.

## Mga kinakailangan

Gamitin ang [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) at isang kumpletong clone ng repository.
Suriin ang [unang aralin tungkol sa client](../../README.md).

## Buuin at patakbuhin

Mula sa direktoryong ito:

```shell
dotnet build
dotnet run --no-build
```

Naghihintay ang server ng mga stdio request at nagla-log sa stderr. Pinangangasiwaan ng SDK ang discovery, protocol metadata sa bawat request, at mga result envelope. Ang `add` tool nito ay tumatanggap ng mga integer na argumento `a` at `b`; `a=2, b=4` nagbabalik `Sum 6`.

Awtomatikong sinisimulan ng [pangunahing client](../dotnet/README.md) ang binuong server. Huwag mag-iwan ng hiwalay na proseso ng server na tumatakbo para rito.

## Subukan

Mula sa ugat ng repository, sundin ang [mga tagubilin sa pagsubok ng .NET](../../../tests/dotnet/README.md). Gumagamit ang suite ng mahigpit na `2026-07-28` client para tuklasin ang server, ilista at tawagin ang `add`, at tiyakin na may mga error para sa mga hindi sinusuportahang bersyon nang walang initialization handshake.

## Pag-troubleshoot

Kung hindi masimulan ng client ang server, patakbuhin ang `dotnet build` sa direktoryong ito
at tiyaking napili ang .NET 10 SDK.

## Suriin ang iyong pagkaunawa

Kailangan mo ba ng hiwalay na proseso ng server para sa .NET client? Hindi. Awtomatikong
sinisimulan ng client ang na-compile na server.

## Buod

Inilulunsad ng kasamang client ang na-compile na server na ito bilang subprocess.

## Ano ang susunod

Patakbuhin ang [pangunahing .NET client](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->