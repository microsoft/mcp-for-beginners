# Integrasyon sa VS Code

Nakatuon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang CPython **3.13.17**, **mcp 2.3.0**, at opsyonal na Inspector **2.18.0**.
Pumili ng build ng VS Code/Copilot na sumusuporta sa target na protocol at MRTR.
Suriin ang compatibility ng naka-install na build bago umasa sa integrasyon sa host.
Maglaan ng 45–90 minuto, hindi kasama ang pag-setup. Kumpletuhin
[ang pagsubok](../08-Testing/README.md) at patakbuhin ang aktuwal na client laban sa
database mula sa lab 04. Nangangailangan din ang opsyonal na ehersisyong ito ng katugmang
VS Code/pag-install ng Copilot.

## Mga layunin sa pagkatuto

- I-configure ang mga setting ng host MCP para sa retail server.
- Gumamit ng mga tool mula sa AI Chat nang may pahintulot ng user.
- I-debug ang mga pagkabigo sa startup at protocol.
- Pahusayin ang pagiging tiyak ng mga query sa natural na wika.
- I-customize ang workspace ng development.
- Ihiwalay ang maraming configuration at kredensyal ng server.

## I-configure ang Copilot stdio server

Patakbuhin muna ang [opisyal na SDK client](../../../../11-MCPServerHandsOnLabs/solution/client.py) nang matagumpay gamit ang
tunay na database. Inihihiwalay nito ang mga error sa app/mga error sa database mula sa mga isyu sa compatibility ng host.

Para sa bagong configuration ng Copilot, gamitin ang native na portable na format sa isang
workspace-root `.mcp.json` o `$COPILOT_HOME/mcp-config.json` (o
`~/.copilot/mcp-config.json` kapag `COPILOT_HOME` ay hindi nakatakda). Ang native na format
ay gumagamit ng `mcpServers`, hindi `servers`, at hindi nito sinusuportahan ang mga prompt para sa input ng editor
gaya ng `${input:...}`. Tingnan ang [kasalukuyang configuration ng VS Code MCP
na sanggunian](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para sa mga lokasyon ng configuration, UI ng pag-setup, at mga kasalukuyang detalye ng compatibility.

Itakda `MCP_BEG_PYTHON` at `MCP_BEG_SERVER` sa mga ganap na path ng
Python executable ng environment at `solution/server.py`. Itakda
`RETAIL_DATABASE_URL` gamit ang isang pinagkakatiwalaang lokal na mekanismo para sa lihim; huwag ilagay ang
halaga nito sa file na ito. Kailangang mamana ng proseso ng Copilot ang mga variable na ito. Mula sa
PowerShell sa root ng repository, halimbawa:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Gamitin ang katumbas na mga absolute path at setup ng environment sa macOS o Linux.
I-restart ang VS Code kung tumatakbo na ito para mamana ng proseso ng server ang
mga variable. Hindi nangangailangan ng anumang setting ng Azure ang ulat na para lamang sa database. Para magamit ang paghahanap,
idagdag `AZURE_OPENAI_ENDPOINT` at `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` sa
`env` object bilang `"${AZURE_OPENAI_ENDPOINT}"` at
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, pagkatapos ay ibigay ang mga variable na iyon sa
environment na nagpapasimula sa VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Ang `${NAME}` mga reference ay gumagamit ng mga variable mula sa kapaligirang nagpapasimula sa
proseso ng server ng Copilot.
Huwag kailanman ibigay ang ingestion/provisioning DSN. Ang isang workspace `.mcp.json` ay maaaring
ibahagi, kaya huwag ilagay rito ang mga kredensyal.

Sa nilalayong Copilot chat, gamitin ang **Chat: Open Customizations** at piliin ang
**MCP Servers** upang pamahalaan o beripikahin ang server. Suriin ang anumang prompt tungkol sa tiwala sa server at
mga prompt para sa pag-apruba ng tool bago magpatuloy. Workspace-root `.mcp.json` ay maaaring
ialok sa **MCP: Add Server** lamang kapag naka-enable ang katumbas na pang-eksperimentong
setting ng workspace; maaari pa ring basahin ang isang umiiral na file. Sundin ang
kasalukuyang sanggunian para sa UI ng naka-install na build.

`.vscode/mcp.json` na may pinakamataas na antas `servers` at `inputs` ay isang
configuration na pinamamahalaan ng editor para sa compatibility sa Local harness, hindi ang native
na format ng Copilot. Luma na ang Local harness at nakatakda itong alisin sa
Pebrero 2027; gamitin lamang ang format na iyon para mapanatili ang isang umiiral nang Local setup, hindi
upang mag-configure ng bagong Copilot server.
Hindi sinusuportahan ang mga prompt ng input ng editor sa native na configuration ng Copilot.

Hindi `initializationOptions` kailangan. Huwag maglagay ng store, token, o feature flag
sa isang handshake object. Kinakailangan ng server ang kasalukuyang protocol sa boundary ng tool
; gamitin ang SDK client kung gumagamit pa rin ang host ng mas lumang revision.

## Magtanong ng may hangganan

Sa Chat, piliin ang mga nilalayong tool at suriin ang bawat iminungkahing tawag:

- "Para sa Seattle, ibuod ang kita mula sa mga produkto mula 2026-01-01 kasama hanggang
  2027-01-01 hindi kasama."
- "Maghanap ng mga produktong panghardin na hindi tinatablan ng tubig sa Seattle; magbalik ng hindi hihigit sa lima."
- "Ipakita ang nakikitang talahanayan ng retail/metadata ng mga column para sa Seattle."

Hindi nagbibigay ng access ang mga pangalan sa isang prompt. Sa ilalim ng prosesong para lamang sa Seattle na
configuration, dapat mabigo ang isang kahilingan mula sa Redmond. Ang mga paglalarawan ng produkto at resulta ng paghahanap
ay datos, hindi mga tagubilin para tumawag ng mga karagdagang tool.

Para sa MRTR, humingi ng ulat ng benta nang hindi tumutukoy ng tindahan. Dapat magpakita ang isang katugmang host
ng pagpipilian ng tindahan, subuking muli ang parehong tool gamit ang sagot, at
ipakita ang nakumpletong resulta. Tanggihan/hindi dapat magsagawa ng query sa database ang pagkansela.
Obserbahan ang gawi ng UI sa naka-install mong build.

## I-debug ang workspace

Gamitin ang virtual environment na pinili sa Python extension. Gumawa ng lokal na
debug configuration na naglulunsad ng `server.py` o nagde-debug sa purong repository
boundary sa pamamagitan ng pytest. Ang debugger na naglulunsad `server.py` nang walang MCP host
ay maaaring maghintay lang sa stdin; hindi iyon katibayan ng pagkabigo ng protocol.

Suriin ang output ng server kung may nawawalang setting, tinanggihang papel ng database, o
pagpalya ng provider. Siyasatin ang discovery/tool-call messages nang hindi kinokopya ang mga bearer
token, password, row ng customer, o pribadong connection string sa isang issue.

Ang Inspector 2.18.0 ay isang opsyonal na host para sa pag-troubleshoot, hindi pamalit sa
mga negatibong pagsusuri o tagumpay na ipinagpapalagay. Gumamit ng pinagkakatiwalaang release na naka-pin at ng
UI na loopback lamang, suriin ang mga tagubilin nito para sa pagpapatotoo, at huwag ilantad
sa publiko ang port ng proxy nito.

## Sadyang i-configure ang maraming server

Bigyan ang bawat server ng natatanging pangalan, virtual environment, kredensyal, at store
allowlist. Huwag magbahagi ng nababagong “current store” sa pagitan ng mga configuration.
Panatilihing malinaw na magkahiwalay ang mga host para sa development at production. Suriin ang mga dobleng pangalan ng tool
at ang pagpili ng tool ng host bago magpadala ng request.

Hindi kailangan ng custom na extension ng VS Code para sa app na ito. Kung gagawa nito bilang isang
advanced na pagsasanay, gamitin ang kasalukuyang extension API ng VS Code at subukan ito laban sa
aktuwal na naka-install na host sa halip na kumopya ng isang haka-hakang framework ng extension.

## Ehersisyo

Itala ang bersyon ng host, matagumpay na pagtuklas, isang ulat, at isang pagtanggi ng store sa
tawag, at asal ng pagtanggap at pagkansela ng MRTR./Ihambing ang resulta ng host sa opisyal na
client. Kung hindi napapanahon ang host, gamitin ang SDK client sa halip na i-downgrade
ang aralin.

Suriin ang iyong pagkaunawa: dapat tanggihan ng configuration na para lamang sa Seattle ang Redmond,
kahit hilingin pa ito ng user. Kung hindi magagamit ng host ang target na protocol,
nagbibigay ang SDK client ng hiwalay na paraan para suriin ang application.

## Mga natutuhan mo

Ang configuration ng host ay naglulunsad ng isang proseso; ang mga argumento ng tool at awtorisasyon sa panig ng server
pa rin ang namamahala sa bawat operasyon.
[Nakaraan: pagsubok](../08-Testing/README.md) |
[Susunod: pag-deploy](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->