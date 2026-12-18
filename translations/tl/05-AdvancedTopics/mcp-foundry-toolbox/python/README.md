# Halimbawang Python: naka-host na agent gamit ang Foundry Toolbox

**Opsyonal – kailangan ng cloud.** Bahagi ang halimbawang ito ng
[aralin 5.18](../README.md), na wala sa libreng track para sa mga baguhan.

> [!WARNING]
> **Nangangailangan ng Azure (mga bayad na resource).** Kailangan mo ng subscription sa Azure, isang
> proyekto sa Microsoft Foundry na may toolbox, at isang naka-deploy na modelo. Maaaring
> magkahalaga ang mga resource na ito habang umiiral ang mga ito. Sundin ang
> [Paglilinis](#clean-up) kapag tapos ka na.

<!-- Separate callouts. -->

> Nakatuon ang araling ito sa [detalye ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Paalala tungkol sa naka-host na endpoint:** Para sa lokal na code ng kursong ito ang target na iyon
at mga tool nito, hindi para sa naka-host na endpoint ng Foundry Toolbox. Hindi pinatutunayan ng halimbawang ito
kung aling rebisyon ng MCP ang ginagamit ng endpoint na iyon. Basahin ang paalala sa
[aralin 5.18](../README.md) bago umasa sa anumang `2026-07-28` gawi, at
subaybayan ang progreso sa [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Nilalaman

| File | Layunin |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Naka-host na agent sa `http://localhost:8088`. Kinukuha nito ang mga tool mula sa isang toolbox na may `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Nagpapadala ng tanong sa agent at tinatanong ka muna bago patakbuhin ang anumang tool na nangangailangan ng pag-apruba. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Pagsusuri ng pag-apruba: karaniwang library lang ang kailangan, kaya madaling subukan. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Mga offline na pagsubok ng pagsusuri sa pag-apruba. Hindi kailangan ang Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Template para sa iyong mga setting. Kopyahin ito sa `.env`; huwag itong i-commit kailanman `.env`. |

## Mga kinakailangan

- Python 3.13 o mas bago.
- Isang subscription sa Azure, isang proyekto sa Foundry, isang naka-deploy na modelo ng chat, at isang
  toolbox. Para sa demo ng pag-apruba, markahan ang isang tool ng toolbox bilang
  `require_approval=always`. Tingnan ang
  [Kunin ang endpoint ng toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Dapat ay [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  naka-sign in gamit ang `az login`, at may access sa proyekto.

## Pag-setup

Patakbuhin ang mga command na ito mula sa `python` folder na ito:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

I-edit ang `.env` at itakda ang:

- `FOUNDRY_PROJECT_ENDPOINT`: ang endpoint ng iyong proyekto,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: ang pangalan ng deployment ng iyong modelo.
- `TOOLBOX_NAME`: ang pangalan ng iyong toolbox. Sinusunod ng agent ang default na
  bersyon ng toolbox.
- Opsyonal `TOOLBOX_ENDPOINT`: itakda ito sa isang may-bersyong endpoint
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) upang i-pin ang isang
  bersyon. Mas inuuna ito kaysa sa `TOOLBOX_NAME`.

## Patakbuhin ang mga offline na pagsubok

Sinusuri ng mga pagsubok na ito ang mga panuntunan sa pag-apruba nang hindi gumagamit ng Azure:

```bash
python -m pytest -q
```

## Patakbuhin ang agent at ang tumatawag

1. Simulan ang naka-host na agent sa isang terminal:

   ```bash
   python main.py
   ```

2. Sa pangalawang terminal (habang aktibo ang parehong virtual environment), magtanong ng
   tanong na nangangailangan ng iyong tool sa pag-apruba:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Kapag gustong gumamit ng tool na nangangailangan ng pag-apruba ang agent, ipinapakita ng tumatawag ang pangalan ng tool
   at mga argumento, at nagtatanong `Approve this MCP tool call? (y/N):`. I-type ang `n`
   (o pindutin ang Enter) at kumpirmahing hindi tatakbo ang tool. Patakbuhin muli ang tumatawag
   at i-type ang `y` para payagan itong tumakbo.

Kung ipinasa mo ang input sa tumatawag sa pamamagitan ng pipe o pinatakbo mo ito nang walang terminal, tinatanggihan nito ang bawat
kahilingan para sa pag-apruba nang hindi nagtatanong. Hindi kailanman nagpapadala ang tumatawag ng `"store": false`,
dahil kailangang mag-imbak ng estado ang host para maitugma ang sagot mo sa kahilingan nito. Tingnan ang
[Trabaho ng iyong code ang pag-apruba](../README.md#approval-is-your-codes-job).

## Paglilinis

1. Ihinto ang agent gamit ang Ctrl+C, tanggalin ang `.env`, at
   i-deactivate at tanggalin ang `.venv` kung hindi mo na ito kailangan.
2. Tanggalin ang toolbox at anumang iba pang resource na ginawa mo. Sundin ang
   [Paglilinis kapag tapos ka na](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->