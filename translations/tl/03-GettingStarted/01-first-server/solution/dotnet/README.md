# Unang .NET server

Tinatarget ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) gamit ang opisyal na C# SDK 2.4.1.

Magpatakbo ng lokal na .NET server na nagbibigay ng tool sa pagdaragdag.

## Mga matututunan mo

Simulan ang server sa pamamagitan ng stdio at suriin ang tool nito.

## Mga kinakailangan

Gamitin ang [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Para sa Inspector 2.18.0, i-install ang [Node.js 26.14.0 LTS](https://nodejs.org/).
Patakbuhin ang mga command sa ibaba mula sa direktoryong ito.
Suriin ang [aralin tungkol sa unang server](../../README.md).

Hinahawakan ng SDK ang `server/discover`, metadata ng bersyon at capability sa bawat kahilingan, at `resultType` mga field. Itinatakda ng automated test ang bersyon ng protocol para hindi ito tahimik na bumalik sa mas lumang handshake.

## -1- I-install ang mga dependency

```bash
dotnet restore
```

## -2- Patakbuhin ang sample

```bash
dotnet run
```

Gumagamit ang server ng stdio transport: naghihintay ito ng client sa stdin at isinusulat ang mga log message nito sa stderr. Pindutin ang `Ctrl+C` upang ihinto ito.

## -3- Subukan ang sample

Inilulunsad ng Inspector ang sarili nitong kopya ng server, kaya hindi mo kailangang panatilihing tumatakbo ang server mula sa hakbang 2. Patakbuhin ang sumusunod na command:

Mag-build muna, pagkatapos ay ilunsad ang na-compile na server upang hindi makagambala sa protocol ang pag-restore ng package o output ng build:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Dapat nitong simulan ang web server na may biswal na interface para subukan ang sample.

Kapag nakakonekta na ang server, subukang ilista ang mga tool at patakbuhin ang `add`, gamit ang mga argumentong 2 at 4, dapat mong makita ang `Sum 6` sa resulta.

### Pagsubok sa CLI mode

Maaari mo itong ilunsad nang direkta sa CLI mode sa pamamagitan ng pagpapatakbo ng sumusunod na command:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Dapat kasama sa listahan ang `add` at ang mga integer argument nito `a` at `b`. Kasama sa buong
mga tugon ang mga field ng protocol gaya ng `resultType`, `ttlMs`, at
`cacheScope`. Maaari ring lumabas sa stderr ang mga log ng server.

> [!NOTE]
> Ang C# na method ay tinatawag `Add`, ngunit inilalathala ng MCP C# SDK ang mga pangalan ng tool sa snake_case, kaya tinatawag ang tool na `add`.

Para tumawag ng tool, i-type ang:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Dapat maglaman ang resulta ng tool ng `Sum 3`.

> [!TIP]
> Magbasa pa tungkol sa [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Awtomatikong pagsubok sa protocol

Mula sa buong clone ng repository, sundin ang [mga tagubilin sa pagsubok ng .NET](../../../tests/dotnet/README.md). Binubuo ng mga ito ang server na ito at sinusuri ang pagtuklas, paglilista ng mga tool, `add`, at pagtanggi sa hindi sinusuportahang bersyon ng protocol.

Kung wala sa npm registry mo ang naka-pin na release ng Inspector, ipinapaliwanag ng naka-link na
mga tagubilin sa pagsubok kung paano ito buuin mula sa source. Panatilihin ang
`--protocol-era modern` upang maiwasan ang lumang default ng CLI.

## Pag-troubleshoot

Kung hindi masimulan ng Inspector ang server, tiyaking `dotnet build` ay nakumpleto at
umiiral ang na-compile na DLL sa path na ipinakita sa itaas.

## Suriin ang iyong pagkaunawa

Bakit mag-build bago simulan ang Inspector? Iniiwasan ng paglulunsad ng na-compile na server ang
paglalagay ng output ng build sa stream ng stdio protocol.

## Buod

Sinisimulan ng Inspector ang server at tinatawag ang tool nitong pagdaragdag sa pamamagitan ng stdio.

## Ano ang susunod

Magpatuloy sa [iyong unang client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->