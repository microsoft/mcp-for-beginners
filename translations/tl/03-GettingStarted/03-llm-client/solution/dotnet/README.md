# Patakbuhin ang halimbawang ito

Tinutukan ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) gamit ang opisyal na C# SDK 2.4.1.

Magpatakbo ng .NET client na nagkokonekta ng modelo sa isang lokal na calculator server.

## Ano ang matututunan mo

I-convert ang mga MCP tool bilang mga kahulugan ng tool para sa modelo at patakbuhin ang napiling tool.

## Mga kinakailangan

> [!NOTE]
> Mag-deploy ng aktibong modelo gaya ng `gpt-5.1` sa Microsoft Foundry at i-configure
> ang endpoint, API key, at pangalan ng deployment nito.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Gamitin ang [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Gumamit ng buong clone ng repository at patakbuhin ang mga command mula sa direktoryong ito. Maaaring
magkaroon ng mga singil ang mga kahilingan sa provider. Ipinapadala sa provider ng modelo ang nakapirming arithmetic prompt at mga kahulugan ng tool;
gumamit ng mga halimbawang walang sensitibong impormasyon kung babaguhin mo ang mga ito.
Ini-print ang mga argumento ng pagtawag sa tool, kaya suriin ang output bago ito ibahagi.

Itinatakda ng MCP client ang bersyon ng protocol sa `2026-07-28` upang hindi tahimik na bumalik sa legacy handshake ang pagtuklas at metadata ng bawat kahilingan. Direktang tinatawagan ng OpenAI client ang modelo; hindi ginagamit ng halimbawang ito ang MCP sampling na sinisimulan ng server.

## Buuin ang server

Sinisimulan ng client ang na-compile na .NET server mula sa `02-client/solution/server`, kaya buuin muna ito:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Mag-install ng mga library

```sh
dotnet restore
```

Ini-install nito ang OpenAI .NET client at ang Model Context Protocol SDK.

## Patakbuhin

```sh
dotnet run
```

Gamit ang modelong pumipili sa `add` tool, suriin ang pangalan at mga argumento nito at
ilagay ang `y` upang aprubahan. Kapag tinanggihan ito o hindi interactive ang input, ligtas na ititigil ang proseso. Maaaring
ganito ang hitsura ng output; maaaring mag-iba ang pinili at tugon ng modelo.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Inililista ng client ang mga tool ng server, ibinibigay sa modelo ang mga kahulugan ng mga ito,
at ini-print ang resulta kapag pumili ng tool ang modelo. Hindi ipinapadala ng halimbawang ito
ang resulta ng tool pabalik sa modelo upang makakuha ng panibagong tugon.

## Subukan nang walang mga kredensyal sa cloud

Mula sa buong clone ng repository, sundin ang [mga tagubilin sa .NET testing](../../../tests/dotnet/README.md). Sinisimulan ng suite ang lokal na endpoint ng mock model, sinusuri ang nabuong kahulugan ng tool, at tinitiyak na tinatanggihan ang pagtawag sa tool kapag hindi interactive ang input. Wala itong ginagawang tawag sa cloud at hindi nito kailangan ng mga kredensyal.

Nangangailangan ng mga kredensyal at aktibong deployment ang live na pagpapatakbo sa Microsoft Foundry.
Hindi sinusuri ng mock ang pahintulot sa cloud o kung available ang modelo.

## Pag-troubleshoot

Kung hindi masimulan ng client ang server nito, tingnan kung `dotnet build` nakumpleto sa
direktoryo ng server. Para sa mga error ng provider, tingnan ang endpoint, pangalan ng deployment,
at API key sa parehong terminal; huwag ibahagi ang key.

## Suriin ang iyong pagkaunawa

Sinusuri ba ng offline mock ang access sa iyong cloud deployment? Hindi. Sinusubukan nito ang
client at MCP server nang hindi gumagawa ng kahilingan sa cloud.

## Buod

Ipinapasa ng client sa modelo ang mga kahulugan ng MCP tool at tinatawagan ang server.

## Ano ang susunod

Magpatuloy sa [gamit ang server sa VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->