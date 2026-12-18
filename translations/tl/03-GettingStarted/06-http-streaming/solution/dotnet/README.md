# .NET Streamable HTTP server

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) kasama ang opisyal na C# SDK 2.4.1.

Magpatakbo ng lokal na calculator server gamit ang Streamable HTTP.

## Ang matututunan mo

Tumuklas at tumawag sa tool na addition ng isang HTTP server.

## Mga kinakailangan

Gamitin ang [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) at [Node.js 26.14.0 LTS](https://nodejs.org/) (para sa Inspector 2.18.0).
Patakbuhin ang mga command sa ibaba mula sa direktoryong ito.
Suriin ang [aralin tungkol sa Streamable HTTP](../../README.md).

Naghahatid ang SDK ng mga stateless na request gamit ang `server/discover`, metadata ng bersyon at kakayahan para sa bawat request, at `resultType` mga field. Nagpapadala ang mga kasalukuyang HTTP client ng `Mcp-Method` at, para sa mga tawag sa tool, `Mcp-Name`; walang initialization handshake o protocol session.

## -1- I-install ang mga dependency

```bash
dotnet restore
```

## -2- Patakbuhin ang sample

```bash
dotnet run
```

Naka-bind ang server sa `127.0.0.1:3001` bilang default at naghahatid ng MCP sa Streamable
HTTP sa `/mcp`. Mga loopback name lang ang pinapahintulutan ng default na Host allowlist at
mga address. Tinatanggap ang mga request na walang `Origin` header; dapat eksaktong tumugma sa scheme at authority ng request ang anumang ibinigay na
`Origin` . Walang authentication ang lokal na
demo. Magdagdag ng HTTPS at authorization, at i-configure ang
`AllowedHosts` para sa hostname ng deployment mo bago ito ilantad sa malayuan.

## -3- Subukan ang sample

Magsimula ng hiwalay na terminal bago mo patakbuhin ang sumusunod (at tiyaking tumatakbo pa rin ang server).

Habang tumatakbo ang server sa isang terminal, magbukas ng isa pang terminal at patakbuhin ang sumusunod na command:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Dapat nitong simulan ang isang web server na may visual na interface para masubukan mo ang sample.

> Piliin ang **Streamable HTTP** bilang uri ng transport at itakda ang URL sa `http://127.0.0.1:3001/mcp`.

Kapag nakakonekta na ang server: 

- subukang ilista ang mga tool at patakbuhin ang `add_numbers`, gamit ang mga argumentong 2 at 4; dapat lumabas ang 6 sa resulta.

> [!NOTE]
> Tinatawag ang C# method na `AddNumbers`; inilalathala ito ng MCP C# SDK sa snake_case bilang `add_numbers`.

### Pagsubok sa CLI mode

Maaari mo itong direktang ilunsad sa CLI mode sa pamamagitan ng pagpapatakbo ng sumusunod na command:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Dapat kasama sa listahan ang `add_numbers` na may mga integer na input na `a` at `b`. Kasama rin sa buong
mga tugon ang `resultType`, `ttlMs`, at `cacheScope`.

Para tumawag ng tool, i-type ang:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Dapat maglaman ang resulta ng tool ng `3`.

> [!TIP]
> Magbasa pa tungkol sa [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automated na protocol test

Mula sa buong clone ng repository, sundin ang [mga tagubilin sa pagsubok ng .NET](../../../tests/dotnet/README.md). Sinusuri ng test suite ang pagtuklas, paglilista, `add_numbers`, mga error sa hindi sinusuportahang bersyon, mga HTTP metadata header, kawalan ng mga protocol session, at pagtanggi sa mga hindi pinagkakatiwalaang origin, hindi nakalistang host, at standalone na GET stream.

Kung wala sa npm registry mo ang naka-pin na release ng Inspector, ipinapaliwanag ng naka-link na
mga tagubilin sa pagsubok kung paano ito buuin mula sa source. Panatilihin ang
`--protocol-era modern` upang maiwasan ang lumang default ng CLI.

## Pag-troubleshoot

Kung hindi makakonekta ang Inspector, tiyaking tumatakbo ang server sa port 3001 at
pinili mo ang Streamable HTTP kasama ang endpoint na ipinakita sa itaas.

## Suriin ang iyong pagkaunawa

Nagpapatotoo ba sa mga tumatawag ang loopback demo na ito? Hindi. Magdagdag ng naaangkop na authorization
at mga kontrol sa deployment bago ito gawing available sa malayuan.

## Buod

Pinangangasiwaan ng lokal na server ang mga tawag sa calculator tool sa Streamable HTTP.

## Ano ang susunod

Magpatuloy sa [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->