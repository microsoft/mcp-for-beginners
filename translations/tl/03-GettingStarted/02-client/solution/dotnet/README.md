# .NET calculator client

Tinutukan ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) gamit ang opisyal na C# SDK 2.4.1.

Magpatakbo ng client na nagsisimula ng lokal na .NET calculator server.

## Mga matututuhan mo

Tuklasin ang server at tawagin ang tool nito para sa pagdaragdag sa pamamagitan ng stdio.

## Mga kinakailangan

Gamitin ang [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Gumamit ng buong clone ng repository at patakbuhin ang mga command mula sa direktoryong ito.
Suriin ang [unang aralin sa client](../../README.md).

Nakapirmi ang client sa `McpClientOptions.ProtocolVersion` sa `2026-07-28`, na pumipigil sa paggamit ng legacy handshake bilang fallback. Tinutuklas ng SDK ang server at nagpapadala ito ng metadata ng bersyon at mga kakayahan kasama ng bawat kahilingan.

## -1- Buuin ang server

Sinisimulan ng client ang na-compile na server mula sa katabing
[server](../server/README.md) na proyekto, kaya buuin muna ito:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- I-install ang mga dependency

```bash
dotnet restore
```

## -3- Patakbuhin ang sample

```bash
dotnet run
```

Inililista ng client ang `add` tool at iniuulat ang `Result: Sum 4`. Maaari ring lumabas sa stderr ang mga mensahe ng log ng server.
Maaari ring lumabas sa stderr ang mga mensahe ng log.

## Automated test

Mula sa buong clone ng repository, sundin ang [mga tagubilin sa .NET test](../../../tests/dotnet/README.md). Pinapatakbo ng suite ang client na ito at sinusuri ang `Result: Sum 4` bukod pa sa mga tugon ng server sa protocol.

## Pag-troubleshoot

Kung hindi masimulan ng client ang server, buuin ang katabing `server` proyekto gaya ng
ipinakita sa itaas at tingnan ang bersyon ng SDK. Pagkatapos, patakbuhin ang client mula sa direktoryong ito.

## Suriin ang iyong pagkaunawa

Bakit kailangang buuin muna ang server? Sinisimulan ng client na ito ang na-compile na server assembly.

## Buod

Inilulunsad ng client ang server, tinutuklas ang tool nito, at tinatawag ito.

## Ano ang susunod

Magpatuloy sa [aralin tungkol sa LLM client](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->