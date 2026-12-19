# .NET sample: naka-host na agent gamit ang Foundry Toolbox

**Opsyonal – kailangan ng cloud.** Bahagi ang sample na ito ng
[aralin 5.18](../README.md), na wala sa libreng track para sa mga baguhan.

> [!WARNING]
> **Nangangailangan ng Azure (mga bayad na resource).** Kailangan mo ng Azure subscription, isang
> proyekto sa Microsoft Foundry na may toolbox, at isang naka-deploy na modelo. Maaaring
> magkagastos ang mga resource na ito habang umiiral ang mga ito. Sundin ang
> [Paglilinis](#clean-up) kapag tapos ka na.

<!-- Separate callouts. -->

> Tinutukoy ng araling ito ang [espesipikasyon ng MCP na 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Babala tungkol sa hosted endpoint:** Nalalapat ang target na iyon sa lokal na code ng kursong ito
at mga tool nito, hindi sa hosted Foundry Toolbox endpoint. Hindi
pinatutunayan ng sample na ito kung aling rebisyon ng MCP ang ginagamit ng endpoint na iyon. Basahin ang babala sa
[aralin 5.18](../README.md) bago ka umasa sa anumang `2026-07-28` gawi, at
subaybayan ang progreso sa [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Nilalaman

| Proyekto | Layunin |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Hosted agent sa `http://localhost:8088`. Kinukuha nito ang mga tool mula sa isang toolbox na may `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Nagpapadala ng tanong sa agent at nagtatanong sa iyo bago patakbuhin ang anumang tool na nangangailangan ng pag-apruba. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Ang pagsusuri sa pag-apruba. Walang dependency sa package, kaya madaling subukan. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Mga offline smoke test para sa pagsusuri ng pag-apruba. Hindi kailangan ng Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Template para sa iyong mga setting. Kopyahin ito sa `.env`; huwag kailanman i-commit ang `.env`. |

`HostedAgent` gumagamit ng `Microsoft.Agents.AI.Foundry` at
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, na mga
paunang-release na package.

## Mga kinakailangan

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Isang Azure subscription, proyekto sa Foundry, naka-deploy na chat model, at isang
  toolbox. Para sa demo ng pag-apruba, markahan ang isang tool ng toolbox bilang
  `require_approval=always`. Tingnan ang
  [Kunin ang endpoint ng toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Ang [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  na naka-sign in gamit ang `az login`, na may access sa proyekto.

## Pag-setup

Patakbuhin ang mga command na ito mula sa `dotnet` folder na ito:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

I-edit ang `.env` at itakda ang:

- `FOUNDRY_PROJECT_ENDPOINT`: endpoint ng iyong proyekto,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: pangalan ng deployment ng iyong modelo.
- `TOOLBOX_NAME`: pangalan ng iyong toolbox.

Hihinto ang agent at magbibigay ng error kung may kulang sa mga ito. `AddFoundryToolboxes`
kumokonekta sa consumer endpoint ng toolbox, kaya palaging ginagamit ng sample na ito ang
default na bersyon ng toolbox. Para gumamit ng bagong bersyon, i-promote ito; tingnan ang
[I-pin ang bersyon ng toolbox](../README.md#pin-a-toolbox-version).

## Patakbuhin ang mga offline na test

```bash
dotnet run --project tests
```

Ipinapakita ng pagtakbo ang `PASS` para sa bawat pagsusuri at nagtatapos sa non-zero na code kung may
pagsusuring mabigo.

## Patakbuhin ang agent at ang caller

1. Simulan ang hosted agent sa isang terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Sa pangalawang terminal, magtanong ng isang bagay na nangangailangan ng pag-apruba mo sa tool:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Kapag gustong gumamit ng tool na nangangailangan ng pag-apruba ang agent, ipinapakita ng caller ang pangalan ng tool
   at mga argumento, at nagtatanong `Approve this MCP tool call? (y/N):`. I-type ang `n`
   ((o pindutin ang Enter)) at tiyaking hindi tatakbo ang tool. Patakbuhin muli ang caller
   at i-type ang `y` para patakbuhin ito.

Kung magre-redirect ka ng input papunta sa caller, tatanggihan nito ang bawat kahilingan para sa pag-apruba
nang hindi nagtatanong. Hindi kailanman nagpapadala ang caller ng `"store": false`, dahil kailangan ng host ng
nakaimbak na estado para maitugma ang sagot mo sa kahilingan nito. Tingnan ang
[Responsibilidad ng code mo ang pag-apruba](../README.md#approval-is-your-codes-job).

## Paglilinis

1. Ihinto ang agent gamit ang Ctrl+C at tanggalin ang `.env`.
2. Tanggalin ang toolbox at anumang iba pang resource na ginawa mo. Sundin ang
   [Paglilinis kapag tapos ka na](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->