# Subukan nang lokal ang mga .NET sample

Para sa araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Ginagamit nito ang opisyal na C# SDK 2.4.1.

## Ano ang matututunan mo

Gamitin ang opsyonal at pang-intermediate na sangguniang ito kasabay ng
[Pagsubok at pag-debug](../../08-testing/README.md).
Bahagi ito ng tinatayang 45–90 minuto para sa araling iyon, hindi kasama ang pag-setup.
Bubuuin mo ang mga sample, magpapatakbo ng isang lokal na pagsusuri sa limang server, at matutukoy ang
resulta ng tool mula sa pagsubok ng isang live na modelo.

## Mga kinakailangan

Kumpletuhin ang [unang server sa .NET](../../01-first-server/solution/dotnet/README.md).
Para sa pagbabalik-aral sa mga client, tool at transport, tingnan ang
[Mga pangunahing konsepto](../../../01-CoreConcepts/README.md).
Gumamit ng buong clone ng repository, PowerShell 7, at ng
[SDK 10.0.404 para sa .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Hindi kayang buuin ng runtime lamang ang mga sample.

Kung wala sa `PATH`ang SDK, itakda ang `DOTNET_HOST_PATH` sa `dotnet`
maipapatupad na file nito at ang `DOTNET_ROOT` sa direktoryo kung saan ito naka-install.

## Paano gumagana ang pagsusuri

Sinusuri ng isang *mabilisang pagsubok* ang ilang mahahalagang operasyon mula simula hanggang dulo. Sinisimulan nito ang
mga pinagsama-samang Debug assembly (DLL), tinutuklas ang mga feature ng bawat server, at
tinatawag ang mga tool nito. Isang lokal na panghalili ang sumasagot sa kahilingan ng modelo; hindi kailangan ng
mga kredensyal sa cloud.

## Bumuo at magpatakbo

### Hakbang 1: Buuin ang mga sample

Mula sa ugat ng repository, patakbuhin ang PowerShell block na ito:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Hakbang 2: Patakbuhin ang mabilisang pagsubok

Sa parehong terminal, patakbuhin ang:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Ito ang huling dalawang linya kapag matagumpay ang pagpapatakbo:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Kung hindi mahanap ng PowerShell ang SDK, patakbuhin ang `& $dotnet --list-sdks` at hanapin ang
`10.0.404`. Kung nawawala ang isang DLL, ulitin ang hakbang 1 mula sa ugat ng repository:
hinahanap ng runner ang `bin/Debug/net10.0`, hindi isang Release build.

## Ano ang saklaw ng mga pagsubok

Hinihiling ng client ang `2026-07-28` nang hindi bumabalik sa mas lumang bersyon.
Ginagamit nito ang `server/discover` upang malaman kung ano ang sinusuportahan ng bawat server, `tools/list`
upang ilista ang mga tool nito, at `tools/call` upang tawagin ang bawat isa. Sinusuri rin ng mga pagsubok ang
mga uri ng resulta, impormasyon ng cache, paulit-ulit na pagkakasunod-sunod at ang hindi sinusuportahang
error sa bersyon (`-32022`). May sariling impormasyon sa pagruruta ang mga HTTP request;
hindi nila kailangan ng lumang initialization handshake o header ng session.

Direktang sinusuri ng mga arithmetic unit test ang calculator, kabilang ang mga prime number
at paghahati sa sero. Kailangang ilimbag ng batayang client ang `Result: Sum 4`. Para sa
model client, hinihiling ng panghalili na tawagin ang `add`; kung walang interaktibong pag-apruba,
tinatanggihan ng client ang tawag bago ito ipadala sa MCP server.

Binubuo rin ng runner ang mismong `02-client/client_example_csharp.cs`
sa isang pansamantalang proyekto at pinapatakbo ito laban sa totoong stdio server.

Itinatakda ng tatlong pagsusuri ng kontrata ang asal ng SDK na maaaring magbago sa pag-update ng bersyon.
Pinapatakbo ng bawat isa ang isang server at client sa iisang proseso at binabasa ang JSON sa wire:

- **Pagpirmi sa protocol.** Isang client na may `McpClientOptions.ProtocolVersion` itinakda sa
  `2026-07-28` ang nagpapadala ng bersyong iyon sa bawat request na `_meta`. Kapag server ang kaharap na
  sumusuporta lang sa `2025-11-25`, bumibigo ito sa halip na bumalik sa
  `initialize`.
- **Nababagong structured output.** Ang isang `null` member na hinihingi ng output
  schema ng tool ay isinusulat bilang `null`, at ang scalar `null` resulta ay
  tinatanggap. Tinatanggihan ito ng schema na hindi nagpapahintulot sa `null` .
- **Nilalagyan ng anotasyon ang nilalaman.** Nagpapaikot sa parehong paraan ang nilalamang `annotations` (audience at priority) at
  resource-link `icons` . Tinatanggihan ang hindi kilalang papel ng audience.

Bumabagsak ang mga pagsusuri para sa nullable at may anotasyong nilalaman sa C# SDK 2.4.0, na nagtanggal sa
kinakailangang `null` mga member at nagbalik ng `-32603` para sa nilalamang may anotasyon. Inayos ng bersyon
2.4.1 ang dalawang ito.

Mga tool, hindi resource o prompt, ang inaanunsyo ng mga server na ito. Hindi
sinusuri ng suite ang mga live na tawag sa cloud, Docker, deployment, mga interaktibong editor o
paglalathala nang maaga sa native na anyo (pagbuo ng standalone na executable).
Hindi kailangan ng mga kredensyal o serbisyong may bayad.

## Mga pagsusuri gamit ang Inspector CLI

Upang siyasatin mismo ang isang indibidwal na resulta, gamitin ang Node.js 26.14.0 LTS at ang
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Hiwalay sa mga pagsubok sa SDK ang opsyonal na hakbang na ito.

Ipasa ang `--protocol-era modern` upang subukan ang protocol ng araling ito. Maglunsad ng
pinagsama-samang DLL sa halip na `dotnet run` upang hindi lumabas sa koneksyon ang output ng build.
Kung walang nakapirming bersyon ng Inspector sa registry mo, gamitin ang katugmang source release sa halip na mas lumang bersyon.
Kung walang nakapirming bersyon ng Inspector sa registry mo, gamitin ang katugmang source release sa halip na mas lumang bersyon.

Sundin ang [gabay sa pagbuo mula sa source ng Inspector](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
hanggang sa pagsusuri ng bersyon. Sa PowerShell session na iyon, naglalaman ang `$inspector` ng
ganap na path ng binuong CLI file. Bumalik sa ugat ng repository na ito,
pagkatapos ay ilista ang mga tool ng unang server at tawagin ang `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Naglalaman ang listahan ng `add`; nagbabalik ng tekstong `Sum 6`tawag. Para sa HTTP, simulan muna ang
HTTP sample at palitan ang mga argumento para sa executable at DLL ng
`http://127.0.0.1:3001/mcp --transport http`. Gamitin ang pangalan ng tool na `add_numbers`;
ang teksto ng resulta nito ay `6`. Binabalot ng JSON output ng CLI ang datos ng tool sa `result`.
Hindi sinusuri ng mga command na ito ang interaktibong UI ng Inspector.

## Pag-scan sa mga native na dependency

Upang suriin ang mga proyekto at ang mga package na pinagdedependehan ng mga ito, gamitin ang parehong
PowerShell session na ginamit sa hakbang 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Basahin ang output ng scanner pati na rin ang exit code nito. Maaari pa ring
mag-ulat ng mga package na may kahinaan ang isang matagumpay na command; hindi nangangahulugang malinis ang scan kung hindi available ang pinagmumulan ng mga advisory.
hindi nangangahulugang malinis ang scan kung hindi available ang pinagmumulan ng mga advisory.

## Suriin ang iyong pagkaunawa

Bakit hindi pinapatakbo ng ginayang tawag ng modelo ang tool? Tumatakbo ang pagsubok nang walang
interaktibong pag-apruba, kaya tinatanggihan ng client ang iminungkahing tawag.

## Buod at susunod na hakbang

Ikinokonekta ng mga lokal na pagsusuri ang isang totoong client sa mga sample nang hindi tumatawag sa isang live na
modelo. Bumalik sa [Pagsubok at pag-debug](../../08-testing/README.md) upang
pumili ng pagsusuri para sa sarili mong server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->