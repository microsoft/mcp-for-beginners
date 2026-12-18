# Paghahanap sa dokumentasyon at mga plano sa pag-aaral gamit ang MCP

Gamitin ang opisyal na MCP Python SDK upang maghanap sa dokumentasyon at bumuo ng isang
plano ng pag-aaral kada linggo. Parehong tumatakbo ang mga sitwasyon sa command-line sa isang tunay na lokal na
MCP server bilang default, nang walang mga kredensyal o access sa network pagkatapos ng pag-install.
Sinusuportahan din ng parehong client ang mga remote na endpoint ng Streamable HTTP.

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sinusuportahan ng solusyong ito ang [kaso ng dokumentasyon](../../README.md), isang
panggitnang pagsasanay na tinatayang aabot ng 45–90 minuto, hindi kasama ang pagse-set up. Kumpletuhin
ang [pagpapakilala sa kliyente](../../../../03-GettingStarted/02-client/README.md)
muna. Humihiling ang kliyente ng paghahanap; nagbibigay ang lokal na server ng maliit,
piniling koleksiyon ng mga sanggunian. Ikinokonekta ng walkthrough sa ibaba ang lokal na server
sa pamamagitan ng Streamable HTTP gamit ang `--server`. Kung wala `--server` (o gamit ang
`--server demo`), sinisimulan ng kliyente ang lokal na server at nakikipag-ugnayan sa pamamagitan ng
standard input at output (stdio) sa halip.

## Mga kinakailangan at pag-install

Gumamit ng Python 3.10 o mas bago. Sinubukan ang halimbawang ito gamit ang Python 3.13.17 at
`mcp==2.3.0`. Mula sa direktoryong ito:

```shell
python -m venv .venv
```

I-activate ang environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Hindi kailangan ng Azure OpenAI model, mga kredensyal sa Azure, o bayad na deployment.

## Simulan ang offline na server

Mula sa direktoryong ito, simulan ang demo sa loopback sa isang naka-activate na terminal:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Panatilihing tumatakbo ito habang ginagawa ang mga pagsasanay, at patakbuhin ang mga client command sa ibaba sa isang
ikalawang naka-activate na terminal sa parehong direktoryo. Ihinto ang server gamit ang Ctrl+C kapag tapos na.
Tumatanggap lang ang Loopback ng mga koneksyon mula sa iyong computer; walang authentication ang demo na ito
at hindi ito isang deployment para sa produksyon.

## Senaryo 1: Maghanap sa dokumentasyon

Magpatakbo ng interaktibong paghahanap:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Ilagay `Azure Functions`, `Key Vault`, o `MCP`; ilagay `exit` o `quit` upang huminto.
Para sa isang query na maaaring ulitin:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Ang `demo_server.py` server ay naglalantad ng `microsoft_docs_search` tool gamit ang
`MCPServer`. Naghahanap ito sa isang maliit na piniling hanay ng mga sanggunian at nilalagyan ng label ang
bawat tugon `OFFLINE DEMO`; hindi ito nagpapanggap na kumukuha ng live na content mula sa Learn.
Ang paksang walang katugma ay maglalabas ng tahasang mensaheng "Walang tumutugmang lokal na sanggunian".
Para sa command na iisang query lang, asahan ang `MCP 2026-07-28: server discovery verified.`
at isang `OFFLINE DEMO` result na naglalaman ng URL ng pangkalahatang-ideya ng Azure Functions.

## Senaryo 2: Bumuo ng plano sa pag-aaral

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Huwag isama ang mga argumento upang ilagay ang paksa at tagal nang interactive. Ang tagal ay
nililimitahan sa 1-12 linggo upang limitahan ang mga remote na kahilingan. Naghahanap ang client ng
mga pangunahing kaalaman sa unang linggo, mga tutorial sa mga intermediate na linggo, at pagsusuri ng proyekto/sa
huling linggo. Nagsisimula ang isang planong isang linggo sa mga pangunahing kaalaman.

Kasama sa output ang isang seksyon para sa bawat linggo at ang nilalaman ng dokumentasyon ng tool,
kabilang ang anumang URL ng pinagmulan. Isa itong deterministikong planong batay sa paghahanap, **hindi**
isang sagot na ginawa ng LLM o isang beripikadong syllabus ng sertipikasyon. Maaaring mag-overlap ang mga resulta
sa pagitan ng mga linggo; sadyang iilan lamang ang mga sanggunian sa offline na demo. Suriin ang
mga pinagmulan at iangkop ang mga pagsasanay sa iyong mga layunin sa pagkatuto.
Para sa command sa itaas, tingnan kung may `# Study plan: Azure Functions` at mga seksyon
`## Week 1` hanggang `## Week 4`. Tinatanggihan ang halagang zero-week bago kumonekta.

## Pag-troubleshoot

- **`No module named mcp`:** I-activate ang virtual environment at muling patakbuhin ang
  mga command sa pag-install sa itaas gamit ang parehong `python` executable.
- **Naka-block ang pag-activate sa PowerShell:** Direktang patakbuhin ang
  interpreter ng virtual environment gamit ang `-m pip` para sa pag-install at para sa mga command ng server
  at client sa itaas, at palitan ang `python` ng `.\.venv\Scripts\python.exe`.
- **Walang tumutugmang lokal na sanggunian:** Subukan ang `Azure Functions`, `Key Vault`, o `MCP`.
  Hindi naghahanap ang offline na demo ng mga arbitraryong paksa.
- **Nabigo ang pagtuklas sa remote:** Suriin ang URL at ang sinusuportahang rebisyon ng provider.
  Gamitin lang ang `--legacy-server` nang sadya para sa mas lumang endpoint; hindi nito
  pinatutunayan ang suporta sa kasalukuyang protocol.
- **Wala ang tool sa paghahanap:** Tiyaking inilalantad ng napiling server ang
  `microsoft_docs_search`; hindi lahat ng MCP server ay nagbibigay ng tool na iyon.
- **Nag-timeout ang pagtuklas sa lokal na stdio:** Sa Windows gamit ang Python 3.13.14 at
  `mcp==2.3.0`, nag-timeout ang default na demo habang isinasagawa ang `server/discover` sa isang
  kapaligiran. Ang pagtatakda ng `$env:PYTHONUNBUFFERED = "1"` sa PowerShell ay nagbigay-daan
  para magtagumpay ang ilang tawag sa stdio sa kapaligirang iyon, pero hindi nito naalis ang lahat ng
  timeout. Gamitin na lang ang [loopback HTTP server](#start-the-offline-server) sa halip
  kung pumalya pa rin ang isang tawag. Maaaring mag-iba ang mga resulta sa ibang configuration.

## Mga modernong remote server

Pumili ng sarili mong modernong endpoint gamit ang `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Ang [offline na server](#start-the-offline-server) sa itaas ay isang halimbawa. Panatilihin itong
nakakabit sa loopback; wala itong pagpapatotoo.

Gumagamit ang client ng **MCP 2026-07-28** nang tahasan. Ipinapadala nito `server/discover`,
bineberipika nito ang `supportedVersions`, ginagamit ang resultang iyon, inililista ang mga tool, at
saka tinatawag `microsoft_docs_search`. Ang SDK date mode lamang ay maaaring magpasimula ng pagtuklas
nang lokal, kaya mahalaga ang tahasang `send_discover` kapag sinusuri ang server.
Walang modernong `initialize` handshake. Nagbibigay ang SDK ng metadata para sa bawat request
at mga HTTP routing header, kabilang ang `Mcp-Method` at `Mcp-Name` para sa mga tawag sa tool.

Nabibigo ang isang tinanggihang discovery at nagtatapos ang proseso sa non-zero na exit code. Hindi kailanman
awtomatikong nagda-downgrade ang client. Hindi ipinapalagay na JSON ang nilalamang teksto; isinaserialize ang mga resultang structured-only
na resulta, at tahasang nagkakaroon ng error ang mga error ng tool, walang-lamang resulta, at hindi sinusuportahang nilalamang hindi teksto
sa halip na maging matagumpay na plano ng pag-aaral.

## Microsoft Learn: Tahasang interoperability sa legacy

Noong **3 Disyembre 2026**, isang totoong kahilingan ng SDK sa
`https://learn.microsoft.com/api/mcp` ibinalik
`Method 'server/discover' is not available.` Ang live na paghahanap at isang dalawang-linggong plano
nagtagumpay lamang sa tahasang interoperability sa legacy, habang nakikipagnegosasyon **2025-06-18**.
Hindi iyon patunay na sinusuportahan ng panlabas na serbisyo ang MCP 2026-07-28.

Ang [mga obserbasyon sa wire noong Disyembre 5](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
pinananatili ang modernong error sa pagtuklas at isang hiwalay na legacy na handshake/katalogo
listahan. Muli nilang naobserbahan ang 2025-06-18, nang hindi tumatawag ng anumang tool. Ang mga may-petsang
kuhang ito ay pandagdag, hindi pamalit, sa obserbasyon noong Disyembre 3.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Mga read-only na network call ang mga ito. `--legacy-server` ini-print ang aktuwal na napagkasunduang
rebisyon sa stderr at nangangailangan ng endpoint na tahasang pinili. Gamitin lamang ito kapag
nilalayon mong subukan ang isang mas lumang panlabas na server, hindi para patunayan ang suporta sa mga modernong server.
Kapag nag-upgrade ang provider, alisin ang flag at muling patakbuhin ang mahigpit na pagsusuri sa discovery.
Hindi kailangan ng API key o Azure account para sa mga query na ito sa Learn.

## Offline na pagpapatunay na maaaring ulitin

Mula sa ugat ng repository, pagkatapos i-install ang mga kinakailangan ng sample na ito:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Sinisimulan ng mga test ang aktuwal na `MCPServer` mga instance, ginagamit ang naka-install na `Client`, at
Sinusuri ng mga HTTP test ang mga kahilingang aktuwal na
ipinadala sa pamamagitan ng loopback: pagtuklas, paglilista ng tool/pagtawag, metadata ng bersyon,
`Mcp-Method`, `Mcp-Name`, at kawalan ng initialization handshake o header ng session
Sinusubukan din nila ang mga CLI subprocess, ang default na stdio, lingguhang
nilalaman, mga limitasyon sa input, at pagpapasa ng error. Hindi sila kumokonekta sa mga cloud service.

Hindi pinatutunayan ng mga offline test na sinusuportahan ng VS Code, mga provider na may authentication, o
mga third-party na cloud deployment ang target na rebisyon.

## Senaryo 3: Dokumentasyon sa loob ng editor

Para sa native na pag-setup ng Copilot, tingnan ang `mcpServers` halimbawa sa
[gabay sa loob ng editor](../scenario3/README.md). Ang kasamang
[file ng configuration](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) ay gumagamit ng format na pinamamahalaan ng editor para sa `servers`
format para lamang sa pagiging tugma sa umiiral na Local harness; huwag itong gamitin bilang native na
workspace-root `.mcp.json`.
hindi kinukumpirma ng configuration lamang ang suporta para sa target na rebisyon.

## Mga Pinagmulan

- [Opisyal na Python SDK sa v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementasyon ng client](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementasyon ng pagtuklas ng session](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Pagbeberyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [MCP server ng Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Ano ang susunod

Bumalik sa [pag-aaral ng kaso](../../README.md#check-your-understanding) upang ihambing ang
mga lokal at remote na paghahanap, o subukan ang opsyonal na [branch ng VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->